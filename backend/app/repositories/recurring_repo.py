# JANCO FILE DOCUMENTATION
# Purpose: Persistence for customer recurring booking series.
# Why: It centralizes persistence access for backend workflows.
# Uses or links to: backend/app/db/pool.py.
# Imported or linked from: backend/app/routes/recurring_routes.py, backend/app/services/recurring_service.py.

"""Persistence for customer recurring booking series."""

from __future__ import annotations

import uuid
from datetime import date, datetime, timezone
from typing import Any

from fastapi import HTTPException

from app.db.pool import get_pool


async def create_series(data: dict[str, Any]) -> dict:
    values = dict(data)
    values.setdefault("created_at", datetime.now(timezone.utc))
    values.setdefault("updated_at", datetime.now(timezone.utc))
    values.setdefault("extras", {})
    values.setdefault("generated_count", 0)
    values["user_id"] = uuid.UUID(str(values["user_id"]))
    if values.get("janitor_id"):
        values["janitor_id"] = uuid.UUID(str(values["janitor_id"]))
    columns = list(values)
    placeholders = ", ".join(f"${index + 1}" for index in range(len(columns)))
    async with get_pool().acquire() as conn:
        row = await conn.fetchrow(
            f"INSERT INTO recurring_booking_series ({', '.join(columns)}) VALUES ({placeholders}) RETURNING *",
            *[values[column] for column in columns],
        )
    if not row:
        raise HTTPException(status_code=400, detail="Could not create recurring booking series.")
    return dict(row)


async def get_series(series_id: str, user_id: str) -> dict | None:
    async with get_pool().acquire() as conn:
        row = await conn.fetchrow(
            "SELECT * FROM recurring_booking_series WHERE id = $1 AND user_id = $2",
            uuid.UUID(str(series_id)), uuid.UUID(str(user_id)),
        )
    return dict(row) if row else None


async def list_series(user_id: str) -> list[dict]:
    async with get_pool().acquire() as conn:
        rows = await conn.fetch(
            "SELECT * FROM recurring_booking_series WHERE user_id = $1 ORDER BY created_at DESC",
            uuid.UUID(str(user_id)),
        )
    return [dict(row) for row in rows]


async def update_status(series_id: str, user_id: str, status: str) -> dict:
    async with get_pool().acquire() as conn:
        row = await conn.fetchrow(
            """UPDATE recurring_booking_series
               SET status = $3, updated_at = NOW()
               WHERE id = $1 AND user_id = $2
               RETURNING *""",
            uuid.UUID(str(series_id)), uuid.UUID(str(user_id)), status,
        )
    if not row:
        raise HTTPException(status_code=404, detail="Recurring series not found.")
    return dict(row)


async def increment_generated(series_id: str, generated_count: int, status: str | None = None) -> None:
    if status:
        query = "UPDATE recurring_booking_series SET generated_count = $2, status = $3, updated_at = NOW() WHERE id = $1"
        args = (uuid.UUID(str(series_id)), generated_count, status)
    else:
        query = "UPDATE recurring_booking_series SET generated_count = $2, updated_at = NOW() WHERE id = $1"
        args = (uuid.UUID(str(series_id)), generated_count)
    async with get_pool().acquire() as conn:
        await conn.execute(query, *args)
