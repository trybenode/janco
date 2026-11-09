# JANCO FILE DOCUMENTATION
# Purpose: Customer controls for recurring booking series.
# Why: It exposes server capabilities through the HTTP API.
# Uses or links to: backend/app/middleware/auth.py, backend/app/repositories/__init__.py, backend/app/repositories/recurring_repo.py, backend/app/schema/recurrence_schema.py, backend/app/services/__init__.py, backend/app/services/recurring_service.py.
# Imported or linked from: backend/app/main.py.
# API clients: web/lib/api.ts.

"""Customer controls for recurring booking series."""

import uuid

from fastapi import APIRouter, Depends

from app.middleware.auth import get_current_user
from app.repositories import recurring_repo
from app.schema.recurrence_schema import RecurringSeriesResponse, SeriesAction
from app.services import recurring_service

router = APIRouter(prefix="/recurring-series", tags=["Recurring bookings"])


@router.get("", response_model=list[RecurringSeriesResponse])
async def list_recurring_series(user_id: str = Depends(get_current_user)):
    return await recurring_service.list_for_user(user_id)


@router.get("/{series_id}", response_model=RecurringSeriesResponse)
async def get_recurring_series(series_id: uuid.UUID, user_id: str = Depends(get_current_user)):
    series = await recurring_repo.get_series(str(series_id), user_id)
    if not series:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Recurring series not found.")
    return recurring_service.public_series(series)


@router.patch("/{series_id}", response_model=RecurringSeriesResponse)
async def update_recurring_series(series_id: uuid.UUID, payload: SeriesAction, user_id: str = Depends(get_current_user)):
    return await recurring_service.update_for_user(user_id, str(series_id), payload.status)
