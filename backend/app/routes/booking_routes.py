# JANCO FILE DOCUMENTATION
# Purpose: Booking Routes — Thin HTTP Handlers.
# Why: It exposes server capabilities through the HTTP API.
# Uses or links to: backend/app/db/pool.py, backend/app/middleware/auth.py, backend/app/repositories/__init__.py, backend/app/repositories/job_repo.py, backend/app/schema/job_schema.py, backend/app/security/input.py, backend/app/services/__init__.py, backend/app/services/booking_service.py; 1 more in docs/file-inventory.md.
# Imported or linked from: backend/app/main.py.
# API clients: frontend/api/bookingApi.js, web/lib/api.ts.

"""
Booking Routes — Thin HTTP Handlers.

All business logic is delegated to ``booking_service``.  Routes only
parse requests, call the service, and return formatted responses.
Every endpoint requires JWT authentication.
"""

from __future__ import annotations

import json
import uuid

from fastapi import APIRouter, Depends, Header, HTTPException, Query

from app.db.pool import get_pool
from app.middleware.auth import get_current_user
from app.schema.job_schema import JobCreate, JobLocationUpdate, JobStatus, JobStatusUpdate
from app.security.input import validate_idempotency_key
from app.services import booking_service
from app.services import recurring_service

router = APIRouter(prefix="/bookings", tags=["Bookings"])


@router.post("")
async def create_booking(
    payload: JobCreate,
    idempotency_key: str | None = Header(None, alias="Idempotency-Key"),
    user_id: str = Depends(get_current_user),
):
    """Create a new booking. Price is calculated server-side."""
    if idempotency_key:
        try:
            idempotency_key = validate_idempotency_key(idempotency_key)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail="Invalid idempotency key.") from exc
        pool = get_pool()
        async with pool.acquire() as conn:
            existing = await conn.fetchrow(
                """SELECT user_id, response_json FROM booking_idempotency
                   WHERE idempotency_key = $1""",
                idempotency_key,
            )
            if existing:
                if str(existing["user_id"]) != str(user_id):
                    raise HTTPException(status_code=409, detail="Idempotency key already belongs to another account.")
                if existing["response_json"] is None:
                    raise HTTPException(status_code=409, detail="A booking with this request is already being created.")
                cached = existing["response_json"]
                return json.loads(cached) if isinstance(cached, str) else cached
            try:
                await conn.execute(
                    """INSERT INTO booking_idempotency (idempotency_key, user_id)
                       VALUES ($1, $2)""",
                    idempotency_key,
                    uuid.UUID(user_id),
                )
            except Exception as exc:
                raise HTTPException(status_code=409, detail="A booking with this request is already being created.") from exc

    series = None
    try:
        job = await booking_service.create_booking(user_id, payload)
        if payload.frequency != "once":
            series = await recurring_service.create_series_for_booking(user_id, payload, job)
            job = await booking_service.get_booking(user_id, str(job["id"]))
    except Exception:
        if idempotency_key:
            pool = get_pool()
            async with pool.acquire() as conn:
                await conn.execute(
                    "DELETE FROM booking_idempotency WHERE idempotency_key = $1 AND user_id = $2 AND response_json IS NULL",
                    idempotency_key,
                    uuid.UUID(user_id),
                )
        raise
    response = {"message": "Booking created.", "job": job}
    if series:
        response["series"] = recurring_service.public_series(series)
    if idempotency_key:
        pool = get_pool()
        async with pool.acquire() as conn:
            await conn.execute(
                """UPDATE booking_idempotency
                   SET job_id = $1, response_json = $2::jsonb
                   WHERE idempotency_key = $3 AND user_id = $4""",
                uuid.UUID(str(job["id"])),
                json.dumps(response, default=str),
                idempotency_key,
                uuid.UUID(user_id),
            )
    return response


@router.get("")
async def get_my_bookings(
    status: JobStatus | None = Query(None),
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100),
    user_id: str = Depends(get_current_user),
):
    """List the current user's bookings with pagination."""
    return await booking_service.get_user_bookings(user_id, status.value if status else None, page, limit)


@router.get("/assigned")
async def get_assigned_bookings(
    status: JobStatus | None = Query(None),
    page: int = Query(1, ge=1),
    limit: int = Query(50, ge=1, le=100),
    user_id: str = Depends(get_current_user),
):
    """List jobs assigned to the current janitor (filtered by janitor_id)."""
    return await booking_service.get_janitor_bookings(user_id, status.value if status else None, page, limit)


@router.get("/{job_id}/rebook")
async def get_rebooking_draft(job_id: uuid.UUID, user_id: str = Depends(get_current_user)):
    return await booking_service.get_rebooking_draft(user_id, str(job_id))


@router.get("/{job_id}")
async def get_booking(
    job_id: uuid.UUID,
    user_id: str = Depends(get_current_user),
):
    """Get a single booking by ID (must be owner or assigned janitor)."""
    return await booking_service.get_booking(user_id, str(job_id))


@router.patch("/{job_id}/status")
async def update_status(
    job_id: uuid.UUID,
    payload: JobStatusUpdate,
    user_id: str = Depends(get_current_user),
):
    """Update a booking's status (validates transition rules)."""
    job = await booking_service.update_booking_status(
        user_id, str(job_id), payload.new_status.value
    )
    return {"message": "Status updated.", "job": job}


@router.post("/{job_id}/cancel")
async def cancel_booking(
    job_id: uuid.UUID,
    user_id: str = Depends(get_current_user),
):
    """Cancel a pending or confirmed booking."""
    job = await booking_service.cancel_booking(user_id, str(job_id))
    return {"message": "Booking cancelled.", "job": job}


@router.patch("/{job_id}/location")
async def update_job_location(job_id: uuid.UUID, payload: JobLocationUpdate, user_id: str = Depends(get_current_user)):
    """Update live location for the assigned janitor only."""
    from app.repositories import job_repo
    return await job_repo.update_job_location(str(job_id), user_id, payload.latitude, payload.longitude)


@router.get("/{job_id}/location")
async def get_job_location(job_id: uuid.UUID, user_id: str = Depends(get_current_user)):
    """Return coarse live location to the customer and exact location to the janitor."""
    job = await booking_service.get_booking(user_id, str(job_id))
    if job.get("status") in {JobStatus.COMPLETED.value, JobStatus.CANCELLED.value}:
        return {"available": False}
    latitude = job.get("janitor_latitude")
    longitude = job.get("janitor_longitude")
    if latitude is None or longitude is None:
        return {"available": False, "updated_at": None}
    is_assigned_janitor = str(job.get("janitor_id") or "") == str(user_id)
    return {
        "available": True,
        "latitude": latitude if is_assigned_janitor else round(float(latitude), 3),
        "longitude": longitude if is_assigned_janitor else round(float(longitude), 3),
        "updated_at": job.get("janitor_location_updated_at"),
        "approximate": not is_assigned_janitor,
    }


@router.post("/{job_id}/accept")
async def accept_job(
    job_id: uuid.UUID,
    user_id: str = Depends(get_current_user),
):
    """Janitor accepts a pending job assigned to them (→ confirmed)."""
    job = await booking_service.accept_job(user_id, str(job_id))
    return {"message": "Job accepted.", "job": job}


@router.post("/{job_id}/reject")
async def reject_job(
    job_id: uuid.UUID,
    user_id: str = Depends(get_current_user),
):
    """Janitor rejects a pending job; it is unassigned for re-matching."""
    job = await booking_service.reject_job(user_id, str(job_id))
    return {"message": "Job rejected.", "job": job}
