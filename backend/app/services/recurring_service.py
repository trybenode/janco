# JANCO FILE DOCUMENTATION
# Purpose: Recurring booking series and generated occurrence jobs.
# Why: It keeps business workflows separate from HTTP handlers.
# Uses or links to: backend/app/repositories/__init__.py, backend/app/repositories/job_repo.py, backend/app/repositories/recurring_repo.py, backend/app/schema/job_schema.py, backend/app/services/__init__.py, backend/app/services/booking_service.py.
# Imported or linked from: backend/app/routes/booking_routes.py, backend/app/routes/recurring_routes.py.

"""Recurring booking series and generated occurrence jobs."""

from __future__ import annotations

import calendar
from datetime import date, datetime, timedelta, timezone

from fastapi import HTTPException

from app.repositories import job_repo, recurring_repo
from app.schema.job_schema import JobCreate
from app.services import booking_service


def next_occurrence(start: date, frequency: str, index: int) -> date:
    if frequency == "weekly":
        return start + timedelta(days=7 * index)
    if frequency == "biweekly":
        return start + timedelta(days=14 * index)
    if frequency == "monthly":
        month = start.month - 1 + index
        year = start.year + month // 12
        month = month % 12 + 1
        return date(year, month, min(start.day, calendar.monthrange(year, month)[1]))
    raise HTTPException(status_code=422, detail="Unsupported recurring frequency.")


def _date(value: str | date | None) -> date:
    if isinstance(value, date):
        return value
    if value:
        return date.fromisoformat(str(value))
    return date.today()


def public_series(series: dict) -> dict:
    """Strip private series fields before the strict response model sees them."""
    generated = int(series.get("generated_count") or 0)
    limit = int(series.get("occurrence_limit") or 0)
    next_date = None
    if series.get("status") == "active" and generated < limit:
        next_date = next_occurrence(_date(series.get("start_date")), str(series["frequency"]), generated)
        if series.get("end_date") and next_date > _date(series["end_date"]):
            next_date = None
    return {
        "id": str(series["id"]),
        "status": series["status"],
        "frequency": series["frequency"],
        "start_date": _date(series.get("start_date")),
        "end_date": _date(series["end_date"]) if series.get("end_date") else None,
        "occurrence_limit": limit,
        "generated_count": generated,
        "next_scheduled_date": next_date,
        "created_at": series.get("created_at"),
    }


async def create_series_for_booking(user_id: str, data: JobCreate, initial_job: dict) -> dict:
    if data.frequency == "once":
        return initial_job
    if not data.address:
        raise HTTPException(status_code=422, detail="An address is required for recurring bookings.")
    if not data.scheduled_date:
        raise HTTPException(status_code=422, detail="A first date is required for recurring bookings.")
    recurrence = data.recurrence
    limit = recurrence.occurrence_limit if recurrence else 4
    end_date = _date(recurrence.end_date) if recurrence and recurrence.end_date else None
    start_date = _date(data.scheduled_date)
    if end_date and end_date < start_date:
        raise HTTPException(status_code=422, detail="The recurring end date must be after the first booking.")
    series = await recurring_repo.create_series({
        "user_id": user_id,
        "service_type": data.service_type.value if hasattr(data.service_type, "value") else data.service_type,
        "frequency": data.frequency,
        "start_date": start_date,
        "end_date": end_date,
        "occurrence_limit": limit,
        "address": data.address,
        "landmark": data.landmark,
        "notes": data.notes,
        "rooms": data.rooms,
        "toilets": data.toilets,
        "clothes_count": data.clothes_count,
        "extras": data.extras or {},
        "janitor_id": data.janitor_id,
        "generated_count": 1,
    })
    series_id = str(series["id"])
    await job_repo.update_job_fields(initial_job["id"], {"series_id": series_id, "occurrence_index": 0})
    await generate_occurrences_for_series(series, data, initial_job)
    return await recurring_repo.get_series(series_id, user_id) or series


async def generate_occurrences_for_series(series: dict, template: JobCreate, initial_job: dict | None = None) -> int:
    generated = int(series.get("generated_count") or 0)
    limit = int(series.get("occurrence_limit") or 4)
    start_date = _date(series.get("start_date"))
    end_date = _date(series["end_date"]) if series.get("end_date") else None
    while generated < limit:
        scheduled_date = next_occurrence(start_date, str(series["frequency"]), generated)
        if end_date and scheduled_date > end_date:
            break
        occurrence = template.model_copy(update={
            "scheduled_date": scheduled_date.isoformat(),
            "frequency": "once",
            "recurrence": None,
            "address": series["address"],
            "landmark": series.get("landmark"),
            "notes": series.get("notes"),
            "janitor_id": series.get("janitor_id"),
        })
        job = await booking_service.create_booking(
            str(series["user_id"]), occurrence,
            series_id=str(series["id"]), occurrence_index=generated,
        )
        payment_due = datetime.combine(scheduled_date, datetime.min.time(), tzinfo=timezone.utc) - timedelta(hours=72)
        await job_repo.update_job_fields(job["id"], {"payment_due_at": payment_due})
        generated += 1
    status = "completed" if generated >= limit or (end_date and next_occurrence(start_date, str(series["frequency"]), generated) > end_date) else None
    await recurring_repo.increment_generated(str(series["id"]), generated, status)
    return generated


async def list_for_user(user_id: str) -> list[dict]:
    return [public_series(series) for series in await recurring_repo.list_series(user_id)]


async def update_for_user(user_id: str, series_id: str, status: str) -> dict:
    return public_series(await recurring_repo.update_status(series_id, user_id, status))
