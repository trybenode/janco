# JANCO FILE DOCUMENTATION
# Purpose: Creates and manages bookings, calculates server-side prices, and coordinates assignment and rebooking.
# Why: It keeps business workflows separate from HTTP handlers.
# Uses or links to: backend/app/db/pool.py, backend/app/engines/pricing_engine.py, backend/app/repositories/__init__.py, backend/app/repositories/janitor_repo.py, backend/app/repositories/job_repo.py, backend/app/repositories/pricing_config.py, backend/app/repositories/scan_repo.py, backend/app/schema/job_schema.py; 3 more in docs/file-inventory.md.
# Imported or linked from: backend/app/routes/booking_routes.py, backend/app/services/recurring_service.py, backend/tests/test_booking_transport.py.

"""
Booking Service.

Business logic for creating, retrieving, updating, and cancelling
bookings.  Orchestrates repositories, the pricing engine, and
(eventually) the notification service.
"""

from __future__ import annotations

from typing import Any

from fastapi import HTTPException

from app.db.pool import get_pool
from app.engines.pricing_engine import (
    calculate_scan_price,
    calculate_standard_price,
    calculate_transport_fee,
)
from app.repositories import janitor_repo, job_repo
from app.repositories.pricing_config import load_config
from app.schema.job_schema import JobCreate, JobStatus, PriceEstimateRequest
from app.services import notification_service
from app.services.location_service import resolve_address
from app.repositories import scan_repo


async def create_booking(
    user_id: str,
    data: JobCreate,
    *,
    series_id: str | None = None,
    occurrence_index: int | None = None,
) -> dict:
    """Create a new booking with an auto-calculated price.

    Price is calculated server-side using DB config rates.
    Transport fee is included when distance_km is provided.

    Args:
        user_id: Authenticated customer ID.
        data: Booking details from the request body.

    Returns:
        The created job dict including calculated price.
    """
    config = await load_config(get_pool())
    resolved = await resolve_address(data.address, data.landmark) if data.address else None
    authoritative_distance = resolved.distance_km if resolved else None
    transport_fee = calculate_transport_fee(authoritative_distance or 0.0, config)
    #   transport_fee = calculate_transport_fee(resolved.distance_km if resolved else 0.0, config)

    scan_area = data.area_m2
    scan_modifier = 1.0
    if data.scan_id:
        scan = await scan_repo.get_verified_scan(data.scan_id, user_id)
        if not scan:
            raise HTTPException(status_code=422, detail="The room scan is missing, expired, or does not belong to this account.")
        scan_area = float(scan["estimated_area"])
        scan_modifier = float(scan["price_modifier"])

    if getattr(data, "use_scan", False) and scan_area:
        price_result = calculate_scan_price(
            area_m2=scan_area,
            clutter_modifier=scan_modifier,
            config=config,
            transport_fee=transport_fee,
        )
    else:
        price_result = calculate_standard_price(
            service_type=data.service_type.value if hasattr(data.service_type, "value") else data.service_type,
            rooms=data.rooms,
            toilets=data.toilets,
            clothes_count=data.clothes_count,
            extras=data.extras or {},
            config=config,
            transport_fee=transport_fee,
        )

    job_data: dict[str, Any] = {
        "user_id": user_id,
        "is_gift": data.is_gift,
        "gift_recipient_name": data.gift_recipient_name,
        "gift_recipient_phone": data.gift_recipient_phone,
        "service_type": data.service_type.value if hasattr(data.service_type, "value") else data.service_type,
        "scheduled_date": data.scheduled_date,
        "scheduled_time": data.scheduled_time,
        "frequency": data.frequency,
        "address": resolved.address if resolved else data.address,
        "landmark": resolved.landmark if resolved else data.landmark,
        "latitude": resolved.latitude if resolved else None,
        "longitude": resolved.longitude if resolved else None,
        "rooms": data.rooms,
        "toilets": data.toilets,
        "extras": data.extras or {},
        "area_m2": scan_area,
        "duration_hours": price_result.duration_hours,
        "worker_count": price_result.workers,
        "notes": data.notes,
        "price": price_result.total,
        "transport_fee": price_result.transport_fee,
    }
    if series_id:
        job_data["series_id"] = series_id
        job_data["occurrence_index"] = occurrence_index
    if data.scan_id:
        job_data["scan_id"] = data.scan_id

    if data.janitor_id:
        janitor = await janitor_repo.get_by_id(data.janitor_id)
        if not janitor or not janitor.get("is_verified"):
            raise HTTPException(status_code=409, detail="Selected janitor is not currently verified.")
        if not janitor.get("availability"):
            raise HTTPException(status_code=409, detail="Selected janitor is no longer available.")
        service_types = janitor.get("service_types") or []
        service_value = data.service_type.value if hasattr(data.service_type, "value") else data.service_type
        if service_value not in service_types and service_value != "move_in_cleaning":
            raise HTTPException(status_code=409, detail="Selected janitor is not eligible for this service.")
        job_data["janitor_id"] = data.janitor_id

    created_job = await job_repo.create_job(job_data)

    # Notify janitor if directly assigned
    if data.janitor_id:
        await notification_service.notify_new_booking_assigned(
            janitor_id=data.janitor_id,
            job_id=created_job.get("id", ""),
            service_type=data.service_type.value if hasattr(data.service_type, "value") else data.service_type,
        )

    return created_job


async def get_booking(user_id: str, job_id: str) -> dict:
    """Fetch a single booking, ensuring the user owns it.

    Args:
        user_id: Authenticated user ID.
        job_id: The job to retrieve.

    Returns:
        Job dict.

    Raises:
        HTTPException 404: If not found.
        HTTPException 403: If user doesn't own the job.
    """
    job = await job_repo.get_job(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Booking not found.")

    if str(job["user_id"]) != str(user_id) and str(job.get("janitor_id") or "") != str(user_id):
        raise HTTPException(status_code=403, detail="Not authorised.")

    return job


async def get_user_bookings(
    user_id: str,
    status_filter: str | None = None,
    page: int = 1,
    limit: int = 20,
) -> dict:
    """Fetch paginated bookings for the current user.

    Args:
        user_id: Authenticated user ID.
        status_filter: Optional status filter.
        page: Page number.
        limit: Page size.

    Returns:
        Paginated result dict.
    """
    return await job_repo.get_user_jobs(user_id, status_filter, page, limit)


async def get_janitor_bookings(
    janitor_id: str,
    status_filter: str | None = None,
    page: int = 1,
    limit: int = 50,
) -> dict:
    """Fetch jobs assigned to the authenticated janitor."""
    return await job_repo.get_janitor_jobs(janitor_id, status_filter, page, limit)


async def update_booking_status(user_id: str, job_id: str, new_status: str) -> dict:
    """Update a booking's status with ownership check.

    Args:
        user_id: Authenticated user ID.
        job_id: Target job.
        new_status: Target status.

    Returns:
        Updated job dict.
    """
    # Verify ownership
    await get_booking(user_id, job_id)

    # Delegate transition validation to the repo
    updated_job = await job_repo.update_status(job_id, new_status)

    # Fire push notifications for status change
    await notification_service.notify_job_status_change(updated_job, new_status)

    return updated_job


async def accept_job(janitor_id: str, job_id: str) -> dict:
    """Janitor accepts a pending job assigned to them (→ confirmed).

    Args:
        janitor_id: Authenticated janitor's user ID.
        job_id: Target job.

    Returns:
        Updated job dict.

    Raises:
        HTTPException 404: Job not found.
        HTTPException 403: Job not assigned to this janitor.
        HTTPException 400: Job is not in a pending state.
    """
    job = await job_repo.get_job(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found.")
    if str(job.get("janitor_id") or "") != str(janitor_id):
        raise HTTPException(status_code=403, detail="This job is not assigned to you.")
    if job["status"] != JobStatus.PENDING.value:
        raise HTTPException(status_code=400, detail="Only pending jobs can be accepted.")

    # pending → confirmed (the DB one-active-job index guards double-booking)
    updated_job = await job_repo.update_status(job_id, JobStatus.CONFIRMED.value)

    # Notify the customer their booking is confirmed
    await notification_service.notify_job_status_change(updated_job, JobStatus.CONFIRMED.value)

    return updated_job


async def reject_job(janitor_id: str, job_id: str) -> dict:
    """Janitor rejects a pending job assigned to them.

    The job is unassigned (janitor_id → NULL) and left pending so it can be
    re-matched; the customer is notified that we're finding another janitor.

    Args:
        janitor_id: Authenticated janitor's user ID.
        job_id: Target job.

    Returns:
        Updated (unassigned) job dict.

    Raises:
        HTTPException 404: Job not found.
        HTTPException 403: Job not assigned to this janitor.
        HTTPException 400: Job is not in a pending state.
    """
    job = await job_repo.get_job(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found.")
    if str(job.get("janitor_id") or "") != str(janitor_id):
        raise HTTPException(status_code=403, detail="This job is not assigned to you.")
    if job["status"] != JobStatus.PENDING.value:
        raise HTTPException(status_code=400, detail="Only pending jobs can be rejected.")

    updated_job = await job_repo.unassign_janitor(job_id)

    # Notify the customer we're re-matching them
    await notification_service.notify_job_rejected(updated_job)

    return updated_job


async def cancel_booking(user_id: str, job_id: str) -> dict:
    """Cancel a booking (shorthand for setting status to cancelled).

    Args:
        user_id: Authenticated user ID.
        job_id: Target job.

    Returns:
        Updated job dict.
    """
    return await update_booking_status(user_id, job_id, JobStatus.CANCELLED.value)


async def get_rebooking_draft(user_id: str, job_id: str) -> dict:
    job = await get_booking(user_id, job_id)
    if job.get("status") != JobStatus.COMPLETED.value:
        raise HTTPException(status_code=409, detail="Only completed jobs can be booked again.")
    return {
        "service_type": job.get("service_type"),
        "rooms": job.get("rooms") or 1,
        "toilets": job.get("toilets") or 0,
        "extras": job.get("extras") or {},
        "area_m2": job.get("area_m2"),
        "address": job.get("address"),
        "landmark": job.get("landmark"),
        "notes": job.get("notes"),
        "frequency": "once",
        "is_gift": bool(job.get("is_gift")),
        "gift_recipient_name": job.get("gift_recipient_name"),
        "gift_recipient_phone": job.get("gift_recipient_phone"),
    }
