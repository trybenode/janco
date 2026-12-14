# JANCO FILE DOCUMENTATION
# Purpose: Persistence helpers for short-lived live room-scan sessions.
# Why: It centralizes persistence access for backend workflows.
# Uses or links to: backend/app/db/pool.py.
# Imported or linked from: backend/app/routes/room_scan_routes.py, backend/app/services/booking_service.py, backend/app/services/pricing_service.py, backend/app/services/scan_session_service.py.

"""Persistence helpers for short-lived live room-scan sessions."""

from __future__ import annotations

import json
import uuid
from datetime import datetime
from typing import Any

from app.db.pool import get_pool


async def create_session(user_id: str, data: dict[str, Any]) -> dict:
    values = {
        "user_id": uuid.UUID(str(user_id)),
        "service_type": data["service_type"],
        "room_label": data.get("room_label"),
        "capture_mode": data.get("capture_mode", "live"),
        "client": data.get("client", "web"),
        "expires_at": data["expires_at"],
    }
    async with get_pool().acquire() as conn:
        row = await conn.fetchrow(
            """INSERT INTO scan_sessions
               (user_id, service_type, room_label, capture_mode, client, expires_at)
               VALUES ($1, $2, $3, $4, $5, $6) RETURNING *""",
            *values.values(),
        )
    return dict(row)


async def get_owned_session(session_id: str, user_id: str) -> dict | None:
    async with get_pool().acquire() as conn:
        row = await conn.fetchrow(
            "SELECT * FROM scan_sessions WHERE id = $1 AND user_id = $2",
            uuid.UUID(str(session_id)), uuid.UUID(str(user_id)),
        )
    return dict(row) if row else None


async def finalize_session(session_id: str, user_id: str) -> dict | None:
    async with get_pool().acquire() as conn:
        row = await conn.fetchrow(
            """UPDATE scan_sessions
               SET status = 'finalized', finalized_at = NOW()
               WHERE id = $1 AND user_id = $2 AND status = 'active' AND expires_at > NOW()
               RETURNING *""",
            uuid.UUID(str(session_id)), uuid.UUID(str(user_id)),
        )
    return dict(row) if row else None


async def cancel_session(session_id: str, user_id: str) -> dict | None:
    async with get_pool().acquire() as conn:
        row = await conn.fetchrow(
            """UPDATE scan_sessions SET status = 'cancelled'
               WHERE id = $1 AND user_id = $2 AND status = 'active' RETURNING *""",
            uuid.UUID(str(session_id)), uuid.UUID(str(user_id)),
        )
    return dict(row) if row else None


async def save_verified_scan(user_id: str, session_id: str, result: dict[str, Any], expires_at: datetime) -> str:
    scan_id = uuid.uuid4()
    warnings = result.get("warnings") or []
    async with get_pool().acquire() as conn:
        await conn.execute(
            """INSERT INTO room_scans
               (id, user_id, session_id, estimated_area, room_size, clutter_level,
                clutter_score, price_modifier, confidence, analysis_mode,
                model_version, warnings, expires_at)
               VALUES ($1, $2, $3, $4, $5, $6, $7, $8, $9, $10, $11, $12::jsonb, $13)""",
            scan_id,
            uuid.UUID(str(user_id)),
            uuid.UUID(str(session_id)),
            result["estimated_area"], result["room_size"], result["clutter_level"],
            result["clutter_score"], result["price_modifier"], result["confidence"],
            "live_sampled_verified", result.get("model_version", "room-scan-heuristic-v2"),
            json.dumps(warnings), expires_at,
        )
    return str(scan_id)


async def get_verified_scan(scan_id: str, user_id: str) -> dict | None:
    async with get_pool().acquire() as conn:
        row = await conn.fetchrow(
            """SELECT * FROM room_scans
               WHERE id = $1 AND user_id = $2 AND (expires_at IS NULL OR expires_at > NOW())
               ORDER BY created_at DESC LIMIT 1""",
            uuid.UUID(str(scan_id)), uuid.UUID(str(user_id)),
        )
    return dict(row) if row else None
