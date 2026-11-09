# JANCO FILE DOCUMENTATION
# Purpose: Public landing-page waitlist submissions and admin review.
# Why: It exposes server capabilities through the HTTP API.
# Uses or links to: backend/app/db/pool.py, backend/app/middleware/auth.py, backend/app/schema/waitlist_schema.py, backend/app/security/input.py.
# Imported or linked from: backend/app/main.py.

"""Public landing-page waitlist submissions and admin review."""

from __future__ import annotations

import uuid

from fastapi import APIRouter, Depends, Header, HTTPException, Query, Request

from app.db.pool import get_pool
from app.middleware.auth import get_current_user_with_role
from app.schema.waitlist_schema import WaitlistSubmission
from app.security.input import validate_idempotency_key

router = APIRouter(prefix="/waitlist", tags=["Waitlist"])


def _response(entry_id: str, request: Request, message: str = "Thanks. We will contact you when JANCO opens in your area.") -> dict:
    return {
        "entry_id": entry_id,
        "status": "received",
        "message": message,
        "request_id": getattr(request.state, "request_id", None),
    }


async def _save_submission(payload: WaitlistSubmission, entry_type: str, idempotency_key: str | None, request: Request) -> dict:
    try:
        idempotency_key = validate_idempotency_key(idempotency_key)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail="Invalid idempotency key.") from exc
    pool = get_pool()
    data = payload.model_dump()
    async with pool.acquire() as conn:
        async with conn.transaction():
            if idempotency_key:
                replay = await conn.fetchrow(
                    "SELECT entry_id::text FROM waitlist_entries WHERE idempotency_key = $1",
                    idempotency_key,
                )
                if replay:
                    return _response(replay["entry_id"], request)

            existing = await conn.fetchrow(
                """SELECT entry_id::text FROM waitlist_entries
                   WHERE entry_type = $1 AND (lower(email) = lower($2) OR phone = $3)
                   ORDER BY created_at DESC LIMIT 1""",
                entry_type,
                data["email"],
                data["phone"],
            )
            if existing:
                return _response(existing["entry_id"], request)

            entry_id = uuid.uuid4()
            row = await conn.fetchrow(
                """INSERT INTO waitlist_entries
                   (entry_id, entry_type, first_name, last_name, email, phone,
                    state_of_origin, lga, residential_address, service_types,
                    experience_range, bio, has_own_equipment, consent,
                    consent_version, source, idempotency_key)
                   VALUES ($1,$2,$3,$4,$5,$6,$7,$8,$9,$10,$11,$12,$13,$14,$15,$16,$17)
                   RETURNING entry_id::text""",
                entry_id,
                entry_type,
                data["first_name"],
                data["last_name"],
                data["email"],
                data["phone"],
                data["state_of_origin"],
                data["lga"],
                data["residential_address"],
                data["service_types"],
                data["experience_range"],
                data["bio"],
                data["has_own_equipment"],
                data["consent"],
                data["consent_version"],
                data["source"],
                idempotency_key,
            )
    return _response(row["entry_id"], request)


@router.post("/customer", status_code=201)
async def submit_customer_waitlist(
    payload: WaitlistSubmission,
    request: Request,
    idempotency_key: str | None = Header(default=None, alias="Idempotency-Key"),
):
    return await _save_submission(payload, "customer", idempotency_key, request)


@router.post("/janitor", status_code=201)
async def submit_janitor_waitlist(
    payload: WaitlistSubmission,
    request: Request,
    idempotency_key: str | None = Header(default=None, alias="Idempotency-Key"),
):
    if not payload.service_types or not payload.experience_range or not payload.bio or payload.has_own_equipment is None:
        raise HTTPException(status_code=422, detail="Service, experience, bio, and equipment preference are required.")
    return await _save_submission(payload, "janitor", idempotency_key, request)


