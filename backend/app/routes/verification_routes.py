# JANCO FILE DOCUMENTATION
# Purpose: Exposes authenticated janitor identity verification and provider callback endpoints.
# Why: It exposes server capabilities through the HTTP API.
# Uses or links to: backend/app/config.py, backend/app/middleware/auth.py, backend/app/repositories/__init__.py, backend/app/repositories/janitor_repo.py, backend/app/security/input.py, backend/app/services/__init__.py, backend/app/services/verification_service.py.
# Imported or linked from: backend/app/main.py.
# API clients: frontend/api/verificationApi.js, web/lib/api.ts.

"""
Verification Routes.

Handles janitor identity verification via a three-step Dojah flow:
  1. POST /v1/verification/initiate — submit NIN/BVN for lookup
  2. POST /v1/verification/liveness — submit selfie for liveness check
  3. GET  /v1/verification/status  — check current verification state

All endpoints are protected and restricted to janitor-role users.
"""

from __future__ import annotations

import hashlib
import hmac
import json
from typing import Literal

from fastapi import APIRouter, Depends, Header, HTTPException, Request, Response
from pydantic import Field, field_validator

from app.config import settings
from app.middleware.auth import get_current_user
from app.security.input import StrictModel, validate_base64_image, normalize_plain_text
from app.services import verification_service
from app.repositories import janitor_repo

router = APIRouter(prefix="/verification", tags=["Verification"])


# ---------------------------------------------------------------------------
# Request schemas (local — only used by these routes)
# ---------------------------------------------------------------------------

class InitiateRequest(StrictModel):
    """Payload for starting identity verification."""
    id_type: Literal["nin", "bvn"]
    id_number: str = Field(..., min_length=11, max_length=11)

    @field_validator("id_number")
    @classmethod
    def valid_id_number(cls, value: str) -> str:
        value = normalize_plain_text(value, max_length=11)
        if not value.isdigit():
            raise ValueError("Identity number must contain digits only.")
        return value


class LivenessRequest(StrictModel):
    """Payload for liveness selfie submission."""
    image_base64: str = Field(..., min_length=100, max_length=14_000_000)

    @field_validator("image_base64")
    @classmethod
    def valid_image(cls, value: str) -> str:
        return validate_base64_image(value)


class CompleteRequest(InitiateRequest, LivenessRequest):
    """Identity and selfie are used only for the provider request."""


async def require_janitor(user_id: str = Depends(get_current_user)) -> str:
    if not await janitor_repo.get_by_id(user_id):
        raise HTTPException(status_code=403, detail="Janitor access is required.")
    return user_id


@router.post("/complete")
async def complete(payload: CompleteRequest, user_id: str = Depends(require_janitor)):
    return await verification_service.verify_identity_and_selfie(
        user_id, payload.id_type, payload.id_number, payload.image_base64
    )


# ---------------------------------------------------------------------------
# Endpoints
# ---------------------------------------------------------------------------

@router.post("/initiate")
async def initiate(
    payload: InitiateRequest,
    user_id: str = Depends(require_janitor),
):
    """Step 1: Submit NIN or BVN for identity lookup.

    Args:
        payload: ID type and number.
        user_id: Injected by auth middleware (must be janitor).

    Returns:
        Dojah reference ID and status.
    """
    return await verification_service.initiate_verification(
        janitor_id=user_id,
        id_type=payload.id_type,
        id_number=payload.id_number,
    )


@router.post("/liveness")
async def liveness(
    payload: LivenessRequest,
    user_id: str = Depends(require_janitor),
):
    """Step 2: Submit selfie for liveness/face-match check.

    Args:
        payload: Base64-encoded selfie image.
        user_id: Injected by auth middleware (must be janitor).

    Returns:
        Verification result and status.
    """
    return await verification_service.submit_liveness(
        janitor_id=user_id,
        image_base64=payload.image_base64,
    )


@router.get("/status")
async def status(user_id: str = Depends(require_janitor)):
    """Step 3: Check current verification status.

    Args:
        user_id: Injected by auth middleware (must be janitor).

    Returns:
        Current status, dojah ref, verified_at, retries remaining.
    """
    return await verification_service.get_verification_status(janitor_id=user_id)



@router.post("/webhook")
async def webhook(
    request: Request,
    x_dojah_signature: str | None = Header(None),
):
    """Endpoint for Dojah webhooks/callbacks.

    This endpoint is intentionally unauthenticated and should be
    secured via Dojah's webhook signing or network controls in
    production. It accepts a JSON payload and delegates handling
    to the verification service.
    """
    raw_body = await request.body()
    if len(raw_body) > 1_000_000:
        raise HTTPException(status_code=413, detail="Webhook payload is too large.")
    secret = settings.DOJAH_WEBHOOK_SECRET
    expected = hmac.new(secret.encode(), raw_body, hashlib.sha256).hexdigest() if secret else ""
    if not secret and settings.APP_ENV in {"staging", "production"}:
        raise HTTPException(status_code=503, detail="Verification webhook is not configured.")
    if secret and (not x_dojah_signature or not hmac.compare_digest(expected, x_dojah_signature)):
        raise HTTPException(status_code=400, detail="Invalid verification webhook signature.")
    try:
        payload = json.loads(raw_body)
    except json.JSONDecodeError as exc:
        raise HTTPException(status_code=400, detail="Invalid JSON payload.") from exc
    if not isinstance(payload, dict):
        raise HTTPException(status_code=400, detail="Invalid webhook payload.")
    await verification_service.handle_dojah_webhook(payload)
    return Response(status_code=204)
