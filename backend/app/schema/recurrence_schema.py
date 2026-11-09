# JANCO FILE DOCUMENTATION
# Purpose: Request/response contracts for recurring booking series.
# Why: It defines validated data shared at API boundaries.
# Uses or links to: backend/app/security/input.py.
# Imported or linked from: backend/app/routes/recurring_routes.py.

"""Request/response contracts for recurring booking series."""

from __future__ import annotations

from datetime import date, datetime
from enum import Enum
from typing import Optional

from pydantic import Field

from app.security.input import StrictModel


class RecurringSeriesStatus(str, Enum):
    ACTIVE = "active"
    PAUSED = "paused"
    CANCELLED = "cancelled"
    COMPLETED = "completed"


class SeriesAction(StrictModel):
    status: RecurringSeriesStatus


class RecurringSeriesResponse(StrictModel):
    id: str
    status: RecurringSeriesStatus
    frequency: str
    start_date: date
    end_date: Optional[date] = None
    occurrence_limit: int
    generated_count: int = 0
    next_scheduled_date: Optional[date] = None
    created_at: Optional[datetime] = None
