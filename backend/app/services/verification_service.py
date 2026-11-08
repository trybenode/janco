# JANCO FILE DOCUMENTATION
# Purpose: Coordinates Dojah identity and liveness checks and stores verification outcomes without ID numbers.
# Why: It keeps business workflows separate from HTTP handlers.
# Uses or links to: backend/app/config.py, backend/app/db/pool.py, backend/app/engines/trust_engine.py, backend/app/repositories/__init__.py, backend/app/repositories/janitor_repo.py.
# Imported or linked from: backend/app/routes/verification_routes.py, backend/tests/test_verification_provider.py.

"""
Verification Service.

Manages janitor identity verification via Dojah API integration.
Three-step flow:
  1. NIN/BVN lookup — validate the ID number
  2. Liveness detection — compare selfie to NIN/BVN photo
  3. Result storage — save ``dojah_ref``, ``status``, ``verified_at``

**Security:** Raw NIN/BVN numbers are NEVER stored in the database.
Only the Dojah reference ID and verification status are persisted.

For beta/development, a mock mode is available that simulates
the Dojah API responses.
"""

from __future__ import annotations

import os
import logging
from urllib.parse import urlparse
from datetime import datetime, timezone
from typing import Any

from fastapi import HTTPException

from app.db.pool import get_pool
from app.engines.trust_engine import calculate_trust_score
from app.repositories import janitor_repo
from app.config import settings

log = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------
DOJAH_APP_ID = os.getenv("DOJAH_APP_ID", "")
DOJAH_SECRET = os.getenv("DOJAH_SECRET", "")
DOJAH_BASE_URL = os.getenv("DOJAH_BASE_URL", "https://sandbox.dojah.io")
USE_MOCK = os.getenv("DOJAH_MOCK", "true").lower() == "true"

MAX_RETRIES = 3


def _mock_allowed() -> bool:
    if settings.APP_ENV.lower() in {"production", "staging"}:
        if USE_MOCK or not DOJAH_APP_ID or not DOJAH_SECRET:
            raise HTTPException(status_code=503, detail="Identity verification is not configured. Please contact support.")
    if not USE_MOCK and (not DOJAH_APP_ID or not DOJAH_SECRET):
        raise HTTPException(status_code=503, detail="Identity verification is not configured. Please contact support.")
    provider_url = urlparse(DOJAH_BASE_URL)
    if not USE_MOCK and (provider_url.scheme != "https" or not provider_url.hostname or (settings.APP_ENV.lower() == "production" and "sandbox" in provider_url.hostname.lower())):
        raise HTTPException(status_code=503, detail="Identity verification is not configured. Please contact support.")
    return USE_MOCK


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

async def initiate_verification(
    janitor_id: str,
    id_type: str,
    id_number: str,
) -> dict[str, Any]:
    """Step 1: Submit NIN or BVN for lookup.

    Args:
        janitor_id: The janitor's user ID.
        id_type: Either ``"nin"`` or ``"bvn"``.
        id_number: The government-issued ID number.

    Returns:
        Dict with ``dojah_ref``, ``status``, and ``message``.

    Raises:
        HTTPException 400: If id_type is invalid or max retries exceeded.
        HTTPException 502: If Dojah API call fails.
    """
    if id_type not in ("nin", "bvn"):
        raise HTTPException(status_code=400, detail="id_type must be 'nin' or 'bvn'.")

    # Check retry count
    existing = await _get_verification_record(janitor_id)
    if existing and existing.get("retry_count", 0) >= MAX_RETRIES:
        raise HTTPException(
            status_code=400,
            detail="Maximum verification attempts exceeded. Please contact support.",
        )

    # Call Dojah (or mock)
    mock = _mock_allowed()
    if not mock:
        raise HTTPException(status_code=409, detail="Use the current identity and selfie verification flow.")
    if mock:
        dojah_ref = f"mock_{id_type}_{janitor_id[:8]}"
        lookup_result = {"match": True, "ref": dojah_ref}
    else:
        lookup_result = await _dojah_id_lookup(id_type, id_number)

    if not lookup_result.get("match"):
        # Increment retry count
        retry_count = (existing.get("retry_count", 0) if existing else 0) + 1
        await _upsert_verification_record(janitor_id, {
            "status": "id_failed",
            "retry_count": retry_count,
        })
        raise HTTPException(status_code=400, detail="ID verification failed. Please check your details.")

    # Store pending verification with dojah ref
    await _upsert_verification_record(janitor_id, {
        "dojah_ref": lookup_result["ref"],
        "id_type": id_type,
        "status": "id_verified",
        "retry_count": existing.get("retry_count", 0) if existing else 0,
    })

    return {
        "dojah_ref": lookup_result["ref"],
        "status": "id_verified",
        "message": "ID verified. Proceed to liveness check.",
    }


async def submit_liveness(
    janitor_id: str,
    image_base64: str,
) -> dict[str, Any]:
    """Step 2: Submit selfie for liveness detection.

    Args:
        janitor_id: The janitor's user ID.
        image_base64: Base64-encoded selfie image.

    Returns:
        Dict with ``status`` and ``message``.

    Raises:
        HTTPException 400: If Step 1 not completed or liveness fails.
        HTTPException 502: If Dojah API call fails.
    """
    record = await _get_verification_record(janitor_id)
    if not record or record.get("status") != "id_verified":
        raise HTTPException(
            status_code=400,
            detail="Complete ID verification (Step 1) first.",
        )

    # Call Dojah liveness (or mock)
    mock = _mock_allowed()
    if not mock:
        raise HTTPException(status_code=409, detail="Use the current identity and selfie verification flow.")
    if mock:
        liveness_pass = True
    else:
        liveness_pass = await _dojah_liveness_check(
            record["dojah_ref"], image_base64
        )

    if not liveness_pass:
        retry_count = record.get("retry_count", 0) + 1
        await _upsert_verification_record(janitor_id, {
            "status": "liveness_failed",
            "retry_count": retry_count,
        })
        raise HTTPException(status_code=400, detail="Liveness check failed. Please try again.")

    return await _mark_verified(janitor_id)


async def _mark_verified(janitor_id: str) -> dict[str, Any]:
    # Mark fully verified only after the required checks have passed.
    now = datetime.now(timezone.utc)
    import uuid as _uuid
    pool = get_pool()
    async with pool.acquire() as conn:
        async with conn.transaction():
            await conn.execute("UPDATE verifications SET status = 'verified', verified_at = $1 WHERE janitor_id = $2", now, _uuid.UUID(janitor_id))
            await conn.execute("UPDATE janitors SET is_verified = TRUE, verified_at = $1 WHERE id = $2", now, _uuid.UUID(janitor_id))

    # Recalculate trust score
    janitor = await janitor_repo.get_by_id(janitor_id)
    if janitor:
        trust = calculate_trust_score(
            is_verified=True,
            punctuality_rate=janitor.get("punctuality_rate", 0.0),
            avg_rating=janitor.get("avg_rating", 0.0),
        )
        await janitor_repo.update_trust_score(janitor_id, trust.score, trust.tier.value)

    return {
        "status": "verified",
        "message": "Verification complete! Your profile now shows a verified badge.",
    }


async def verify_identity_and_selfie(janitor_id: str, id_type: str, id_number: str, image_base64: str) -> dict[str, Any]:
    """Verify the same live image for liveness and against the government ID photo."""
    if id_type not in ("nin", "bvn"):
        raise HTTPException(status_code=422, detail="Choose NIN or BVN.")
    record = await _get_verification_record(janitor_id)
    if record and record.get("status") == "verified":
        return {"status": "verified", "message": "Your identity is already verified."}
    if record and record.get("retry_count", 0) >= MAX_RETRIES:
        raise HTTPException(status_code=409, detail="Maximum verification attempts exceeded. Please contact support.")
    if _mock_allowed():
        raise HTTPException(status_code=503, detail="Live identity verification is not configured. Please contact support.")
    live_response = await _dojah_request("POST", "/api/v1/ml/liveness", json={"image": image_base64})
    entity = live_response.get("entity") if isinstance(live_response, dict) else None
    live = isinstance(entity, dict) and isinstance(entity.get("liveness"), dict) and entity["liveness"].get("liveness_check") is True
    if live:
        match_response = await _dojah_request("POST", f"/api/v1/kyc/{id_type}/verify", json={id_type: id_number, "selfie_image": image_base64})
        match_entity = match_response.get("entity") if isinstance(match_response, dict) else None
        match = isinstance(match_entity, dict) and isinstance(match_entity.get("selfie_verification"), dict) and match_entity["selfie_verification"].get("match") is True
    else:
        match = False
    if not live or not match:
        retries = (record.get("retry_count", 0) if record else 0) + 1
        await _upsert_verification_record(janitor_id, {"status": "liveness_failed", "retry_count": retries})
        raise HTTPException(status_code=400, detail="Identity or selfie verification did not pass. Please try again or contact support.")
    await _upsert_verification_record(janitor_id, {"id_type": id_type, "dojah_ref": None, "status": "id_verified", "retry_count": record.get("retry_count", 0) if record else 0})
    return await _mark_verified(janitor_id)


async def get_verification_status(janitor_id: str) -> dict[str, Any]:
    """Step 3: Check current verification status.

    Args:
        janitor_id: The janitor's user ID.

    Returns:
        Dict with ``status``, ``dojah_ref``, ``verified_at``, ``retries_left``.
    """
    record = await _get_verification_record(janitor_id)
    if not record:
        return {
            "status": "not_started",
            "dojah_ref": None,
            "verified_at": None,
            "retries_left": MAX_RETRIES,
        }

    return {
        "status": record.get("status", "not_started"),
        "dojah_ref": record.get("dojah_ref"),
        "verified_at": record.get("verified_at"),
        "retries_left": MAX_RETRIES - record.get("retry_count", 0),
    }


# ---------------------------------------------------------------------------
# Internal helpers
# ---------------------------------------------------------------------------

async def _get_verification_record(janitor_id: str) -> dict | None:
    """Fetch the verification record for a janitor."""
    import uuid as _uuid
    pool = get_pool()
    async with pool.acquire() as conn:
        row = await conn.fetchrow(
            "SELECT * FROM verifications WHERE janitor_id = $1",
            _uuid.UUID(janitor_id),
        )
    return dict(row) if row else None


async def _upsert_verification_record(janitor_id: str, data: dict) -> None:
    """Create or update the verification record (upsert on janitor_id)."""
    import uuid as _uuid
    pool = get_pool()
    upsert_data = {"janitor_id": janitor_id, **data}
    cols = list(upsert_data.keys())
    vals: list = []
    for k, v in upsert_data.items():
        vals.append(_uuid.UUID(v) if k == "janitor_id" and isinstance(v, str) else v)
    placeholders = ", ".join(f"${i + 1}" for i in range(len(vals)))
    update_set = ", ".join(
        f"{k} = EXCLUDED.{k}" for k in cols if k != "janitor_id"
    )
    async with pool.acquire() as conn:
        await conn.execute(
            f"""
            INSERT INTO verifications ({', '.join(cols)}) VALUES ({placeholders})
            ON CONFLICT (janitor_id) DO UPDATE SET {update_set}
            """,
            *vals,
        )


async def _dojah_id_lookup(id_type: str, id_number: str) -> dict:
    """Call Dojah NIN/BVN lookup API.

    Returns:
        Dict with ``match`` (bool) and ``ref`` (string).
    """
    # Prefer POST JSON requests per Dojah docs, but fall back to GET if necessary.
    from httpx import AsyncClient

    path = f"/api/v1/kyc/{id_type}"
    json_payload = {id_type: id_number}

    try:
        body = await _dojah_request("POST", path, json=json_payload)
    except HTTPException:
        # Try the older GET-style call as a fallback
        body = await _dojah_request("GET", path, params=json_payload)

    entity = body.get("entity", {}) if isinstance(body, dict) else {}
    return {
        "match": entity.get(id_type) is not None,
        "ref": entity.get("reference_id", ""),
    }


async def _dojah_liveness_check(dojah_ref: str, image_base64: str) -> bool:
    """Call Dojah liveness/face-match API.

    Returns:
        True if the liveness check passes.
    """
    path = "/api/v1/kyc/liveness"
    payload = {"reference_id": dojah_ref, "image": image_base64}

    try:
        body = await _dojah_request("POST", path, json=payload)
        entity = body.get("entity", {}) if isinstance(body, dict) else {}
        # Support multiple possible response shapes
        liveness = entity.get("liveness") or entity.get("face") or {}
        return bool(liveness.get("match") or liveness.get("confidence", 0) >= 0.8)
    except HTTPException:
        return False


async def _dojah_request(method: str, path: str, json: dict | None = None, params: dict | None = None) -> dict:
    """Generic Dojah request helper.

    Tries the configured Dojah base URL with the provided method and
    returns parsed JSON. Raises HTTPException(502) on network/error.
    """
    import httpx

    if path.startswith("http"):
        url = path
    else:
        url = DOJAH_BASE_URL.rstrip("/") + (path if path.startswith("/") else f"/{path}")

    headers = {
        "AppId": DOJAH_APP_ID,
        "Authorization": DOJAH_SECRET,
        "Content-Type": "application/json",
    }

    try:
        async with httpx.AsyncClient(timeout=30) as client:
            if method.upper() == "POST":
                resp = await client.post(url, headers=headers, json=json)
            else:
                resp = await client.get(url, headers=headers, params=params)
            resp.raise_for_status()
            return resp.json()
    except Exception as exc:
        log.warning("Dojah request failed: %s", type(exc).__name__)
        raise HTTPException(status_code=502, detail="Identity verification provider is unavailable.") from exc


async def _get_verification_record_by_ref(dojah_ref: str) -> dict | None:
    """Fetch verification record by Dojah reference ID."""
    pool = get_pool()
    async with pool.acquire() as conn:
        row = await conn.fetchrow(
            "SELECT * FROM verifications WHERE dojah_ref = $1",
            dojah_ref,
        )
    return dict(row) if row else None


async def handle_dojah_webhook(payload: dict) -> None:
    """Legacy callbacks cannot confirm both identity and liveness checks."""
    # No verification state may be changed from an uncorrelated callback.
    return None
