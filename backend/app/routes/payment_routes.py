# JANCO FILE DOCUMENTATION
# Purpose: Payment Routes — Paystack integration.
# Why: It exposes server capabilities through the HTTP API.
# Uses or links to: backend/app/config.py, backend/app/db/pool.py, backend/app/middleware/auth.py, backend/app/repositories/__init__.py, backend/app/repositories/job_repo.py, backend/app/security/input.py, backend/app/services/__init__.py, backend/app/services/payment_service.py.
# Imported or linked from: backend/app/main.py.
# API clients: frontend/api/paymentApi.js, web/lib/api.ts.

"""
Payment Routes — Paystack integration.

Endpoints:
  POST /v1/payments/initialize       — Create a Paystack transaction
  POST /v1/payments/webhook          — Receive Paystack webhook events
  GET  /v1/payments/{reference}/verify — Manual verification fallback

Authentication:
  - initialize and verify require a valid JWT
  - webhook is public (authenticated by HMAC-SHA512 signature)

Webhook security: Paystack signs the request body with HMAC-SHA512 using
your PAYSTACK_WEBHOOK_SECRET.  validate_webhook_signature() verifies this.
Never skip signature verification in production.
"""

from __future__ import annotations

import json
import logging

from fastapi import APIRouter, Depends, Header, HTTPException, Request
from pydantic import Field, field_validator

from app.middleware.auth import get_current_user
from app.repositories import job_repo
from app.security.input import StrictModel, validate_callback_url, validate_idempotency_key
from app.config import settings
from app.services import payment_service

log = logging.getLogger(__name__)

router = APIRouter(prefix="/payments", tags=["Payments"])


# ─────────────────────────────────────────────────────────────────────────────
# Schemas
# ─────────────────────────────────────────────────────────────────────────────

class InitializeRequest(StrictModel):
    job_id: str = Field(..., min_length=36, max_length=64)
    callback_url: str | None = Field(None, max_length=2048)

    @field_validator("job_id")
    @classmethod
    def valid_job_id(cls, value: str) -> str:
        import uuid
        return str(uuid.UUID(value))

    @field_validator("callback_url")
    @classmethod
    def valid_callback(cls, value: str | None) -> str | None:
        return validate_callback_url(value, allowed_origins=set(settings.CORS_ORIGINS))


# ─────────────────────────────────────────────────────────────────────────────
# Endpoints
# ─────────────────────────────────────────────────────────────────────────────

@router.post("/initialize")
async def initialize_payment(
    payload: InitializeRequest,
    idempotency_key: str | None = Header(None, alias="Idempotency-Key"),
    user_id: str = Depends(get_current_user),
):
    """Create a Paystack transaction for a job.

    Returns ``authorization_url`` — redirect the customer there to pay.
    On success, Paystack fires a webhook to ``POST /v1/payments/webhook``.

    The job must exist and belong to the requesting user.
    Payment is only allowed on jobs with ``payment_status == "unpaid"``.
    """
    from app.db.pool import get_pool
    import uuid

    if idempotency_key and len(idempotency_key) > 128:
        raise HTTPException(status_code=400, detail="Idempotency key is too long.")
    try:
        idempotency_key = validate_idempotency_key(idempotency_key)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail="Invalid idempotency key.") from exc

    pool = get_pool()
    async with pool.acquire() as conn:
        async with conn.transaction():
            row = await conn.fetchrow(
                """
                SELECT j.id, j.price, j.payment_status, j.payment_reference,
                       j.payment_authorization_url, p.email
                  FROM jobs j
                  JOIN profiles p ON p.id = j.user_id
                 WHERE j.id = $1 AND j.user_id = $2
                 FOR UPDATE OF j
                """,
                uuid.UUID(payload.job_id),
                uuid.UUID(user_id),
            )

            if not row:
                raise HTTPException(status_code=404, detail="Job not found.")
            if row["payment_status"] == "paid":
                raise HTTPException(status_code=409, detail="Job is already paid.")
            if row["payment_status"] == "pending" and row["payment_reference"]:
                return {
                    "authorization_url": row["payment_authorization_url"],
                    "reference": row["payment_reference"],
                    "replayed": True,
                }
            if not row["price"]:
                raise HTTPException(status_code=400, detail="Job has no price — cannot initialize payment.")

            result = await payment_service.initialize_transaction(
                email=row["email"],
                amount_naira=float(row["price"]),
                job_id=payload.job_id,
                callback_url=payload.callback_url,
            )
            await conn.execute(
                """UPDATE jobs SET payment_status = 'pending', payment_reference = $2,
                   payment_authorization_url = $3 WHERE id = $1""",
                uuid.UUID(payload.job_id),
                result.get("reference"),
                result.get("authorization_url"),
            )
            return result


@router.post("/webhook")
async def paystack_webhook(
    request: Request,
    x_paystack_signature: str | None = Header(None),
):
    """Receive Paystack webhook events.

    Paystack sends ``charge.success`` when a transaction succeeds.
    The handler updates the job's payment_status and fires a push notification.

    This endpoint must remain publicly accessible (no JWT auth).
    Security comes from HMAC-SHA512 signature verification.
    """
    raw_body = await request.body()
    if len(raw_body) > 1_000_000:
        raise HTTPException(status_code=413, detail="Webhook payload is too large.")

    if not payment_service.validate_webhook_signature(raw_body, x_paystack_signature or ""):
        log.warning("Paystack webhook signature mismatch — rejecting")
        raise HTTPException(status_code=400, detail="Invalid webhook signature.")

    try:
        payload = json.loads(raw_body)
    except json.JSONDecodeError:
        raise HTTPException(status_code=400, detail="Invalid JSON payload.")

    event = payload.get("event")
    data = payload.get("data", {})
    if not isinstance(event, str) or not isinstance(data, dict):
        raise HTTPException(status_code=400, detail="Invalid webhook payload.")

    log.info("Paystack webhook received: event=%s", event)

    if event == "charge.success":
        await payment_service.handle_charge_success(data)

    # Always return 200 — Paystack retries on non-2xx
    return {"received": True}


@router.get("/{reference}/verify")
async def verify_payment(
    reference: str,
    user_id: str = Depends(get_current_user),
):
    """Manually verify a Paystack transaction.

    Use this as a fallback if the webhook hasn't fired yet
    (e.g. the customer returns from checkout and the webhook is delayed).

    If the transaction is successful, this also updates the job's payment_status.
    """
    import re
    if not re.fullmatch(r"[A-Za-z0-9._-]{6,128}", reference):
        raise HTTPException(status_code=400, detail="Invalid payment reference.")
    result = await payment_service.verify_transaction(reference)

    if result["status"] == "success" and result.get("job_id"):
        # Trigger the same handler the webhook uses
        await payment_service.handle_charge_success({
            "reference": reference,
            "metadata": {"job_id": result["job_id"]},
        })

    return result
