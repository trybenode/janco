# JANCO FILE DOCUMENTATION
# Purpose: Pydantic schemas for job-related endpoints.
# Why: It defines validated data shared at API boundaries.
# Uses or links to: backend/app/engines/pricing_engine.py, backend/app/security/input.py.
# Imported or linked from: backend/app/repositories/job_repo.py, backend/app/routes/booking_routes.py, backend/app/routes/pricing_routes.py, backend/app/services/booking_service.py, backend/app/services/pricing_service.py, backend/app/services/recurring_service.py, backend/tests/test_booking_transport.py, backend/tests/test_concurrency.py; 2 more in docs/file-inventory.md.

"""
Pydantic schemas for job-related endpoints.

Includes the JobStatus enum that enforces valid state transitions
and prevents arbitrary status strings from entering the system.
"""

from __future__ import annotations

from datetime import datetime
from enum import Enum
from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field, field_validator, model_validator

from app.security.input import (
    StrictModel,
    normalize_optional_text,
    validate_extras,
    validate_extras_for_service,
    validate_iso_date,
    validate_time,
)
from app.engines.pricing_engine import ServiceType, SurgePeriod


# ---------------------------------------------------------------------------
# Enums
# ---------------------------------------------------------------------------

class JobStatus(str, Enum):
    """Finite state machine states for a job.

    Valid transitions:
        pending → confirmed → in_progress → completed
        pending → cancelled
        confirmed → cancelled
    """
    PENDING = "pending"
    CONFIRMED = "confirmed"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class PaymentStatus(str, Enum):
    UNPAID = "unpaid"
    PENDING = "pending"
    PAID = "paid"
    REFUNDED = "refunded"


class RecurrenceRequest(StrictModel):
    """Recurring booking policy for a booking series."""
    occurrence_limit: int = Field(4, ge=2, le=52)
    end_date: Optional[str] = None

    @field_validator("end_date")
    @classmethod
    def valid_end_date(cls, value: str | None) -> str | None:
        return validate_iso_date(value)


# Allowed transitions map — prevents invalid state changes
VALID_TRANSITIONS: dict[JobStatus, list[JobStatus]] = {
    JobStatus.PENDING: [JobStatus.CONFIRMED, JobStatus.CANCELLED],
    JobStatus.CONFIRMED: [JobStatus.IN_PROGRESS, JobStatus.CANCELLED],
    JobStatus.IN_PROGRESS: [JobStatus.COMPLETED],
    JobStatus.COMPLETED: [],
    JobStatus.CANCELLED: [],
}


# ---------------------------------------------------------------------------
# Request schemas
# ---------------------------------------------------------------------------

class JobCreate(StrictModel):
    """Create a new job (customer-initiated).

    Note: user_id is NOT in the payload — it comes from the JWT
    token via the auth middleware dependency injection.
    """
    janitor_id: Optional[str] = Field(None, max_length=64)
    is_gift: bool = False
    gift_recipient_name: Optional[str] = Field(None, max_length=80)
    gift_recipient_phone: Optional[str] = Field(None, max_length=20)
    service_type: ServiceType
    scheduled_date: Optional[str] = None
    scheduled_time: Optional[str] = None
    frequency: str = "once"
    recurrence: Optional[RecurrenceRequest] = None
    scan_id: Optional[str] = Field(None, max_length=64)
    address: Optional[str] = Field(None, max_length=300)
    landmark: Optional[str] = Field(None, max_length=200)
    latitude: Optional[float] = Field(None, ge=-90, le=90)
    longitude: Optional[float] = Field(None, ge=-180, le=180)
    rooms: int = Field(1, ge=0, le=50)
    toilets: int = Field(0, ge=0, le=30)
    clothes_count: int = Field(0, ge=0, le=500)
    extras: Optional[Dict[str, bool]] = None
    notes: Optional[str] = Field(None, max_length=1000)
    distance_km: Optional[float] = Field(None, ge=0, le=500)
    use_scan: bool = False
    area_m2: Optional[float] = Field(None, ge=0, le=2000)

    @field_validator("rooms", "toilets", "clothes_count")
    @classmethod
    def non_negative_counts(cls, value: int) -> int:
        if value < 0:
            raise ValueError("Room, toilet, and laundry counts cannot be negative.")
        return value

    @field_validator("address", "landmark", "notes", "gift_recipient_name")
    @classmethod
    def trim_text(cls, value: Optional[str]) -> Optional[str]:
        return normalize_optional_text(value, max_length=1000)

    @field_validator("gift_recipient_phone")
    @classmethod
    def valid_gift_phone(cls, value: Optional[str]) -> Optional[str]:
        from app.security.input import validate_phone
        return validate_phone(value) if value is not None else None

    @field_validator("scheduled_date")
    @classmethod
    def valid_date(cls, value: str | None) -> str | None:
        return validate_iso_date(value)

    @field_validator("scheduled_time")
    @classmethod
    def valid_time(cls, value: str | None) -> str | None:
        return validate_time(value)

    @field_validator("extras")
    @classmethod
    def valid_extras(cls, value: dict[str, bool] | None) -> dict[str, bool] | None:
        return validate_extras(value)

    @field_validator("service_type", mode="before")
    @classmethod
    def valid_service(cls, value: str) -> str:
        return ServiceType(value).value

    @model_validator(mode="after")
    def validate_service_extras(self):
        validate_extras_for_service(self.service_type.value, self.extras)
        if self.is_gift and (not self.gift_recipient_name or not self.gift_recipient_phone):
            raise ValueError("Gift bookings require the recipient's name and phone number.")
        if not self.is_gift and (self.gift_recipient_name or self.gift_recipient_phone):
            raise ValueError("Recipient details are only allowed for gift bookings.")
        return self

    @field_validator("frequency")
    @classmethod
    def valid_frequency(cls, value: str) -> str:
        allowed = {"once", "weekly", "biweekly", "monthly"}
        if value not in allowed:
            raise ValueError("Frequency must be once, weekly, biweekly, or monthly.")
        return value

    @field_validator("scan_id")
    @classmethod
    def valid_scan_id(cls, value: str | None) -> str | None:
        if value is None:
            return None
        import uuid
        return str(uuid.UUID(value))


class BookJobPayload(StrictModel):
    """Book a job with a specific janitor (includes location + pricing).

    Note: user_id comes from JWT, not the payload.
    """
    janitor_id: str
    service_type: str
    scheduled_time: str
    location: Dict[str, Any]
    metadata: Optional[Dict[str, Any]] = None


class JobStatusUpdate(StrictModel):
    """Update a job's status. Validates against the transition map."""
    new_status: JobStatus

    @field_validator("new_status", mode="before")
    @classmethod
    def lowercase_status(cls, v):
        return v.lower() if isinstance(v, str) else v


class JobLocationUpdate(StrictModel):
    latitude: float = Field(..., ge=-90, le=90)
    longitude: float = Field(..., ge=-180, le=180)


class PriceEstimateRequest(StrictModel):
    """Request a price estimate from the pricing engine."""
    service_type: ServiceType
    rooms: int = Field(1, ge=0, le=50)
    toilets: int = Field(0, ge=0, le=30)
    clothes_count: int = Field(0, ge=0, le=500)
    extras: Optional[Dict[str, bool]] = None
    use_fixed: bool = True
    surge: SurgePeriod = SurgePeriod.NORMAL
    # Scan-mode fields
    use_scan: bool = False
    area_m2: Optional[float] = Field(None, ge=0, le=2000)
    scan_id: Optional[str] = Field(None, max_length=64)
    address: Optional[str] = Field(None, max_length=300)
    landmark: Optional[str] = Field(None, max_length=200)
    # Transport fee
    distance_km: Optional[float] = Field(None, ge=0, le=500)

    @field_validator("extras")
    @classmethod
    def valid_extras(cls, value: dict[str, bool] | None) -> dict[str, bool] | None:
        return validate_extras(value)

    @model_validator(mode="after")
    def validate_service_extras(self):
        validate_extras_for_service(self.service_type.value, self.extras)
        return self

    @field_validator("scan_id")
    @classmethod
    def valid_scan_id(cls, value: str | None) -> str | None:
        if value is None:
            return None
        import uuid
        return str(uuid.UUID(value))

    @field_validator("address", "landmark")
    @classmethod
    def valid_location_text(cls, value: str | None) -> str | None:
        return normalize_optional_text(value, max_length=300)


# ---------------------------------------------------------------------------
# Response schemas
# ---------------------------------------------------------------------------

class PriceEstimateResponse(BaseModel):
    """Pricing engine result returned to the client."""
    total: int
    breakdown: List[str]
    mode: str
    surge_multiplier: float = 1.0
    transport_fee: int = 0
    base_amount: int = 0
    extras_total: int = 0
    discount: int = 0
    price_adjustment: int = 0
    duration_hours: float = 0
    workers: int = 1
    pricing_version: str = "db-config-v1"
    expires_at: datetime | None = None
    distance_km: float | None = None
    location_status: str = "not_provided"
    location_address: str | None = None


class JobResponse(BaseModel):
    """Standard job object returned by the API."""
    id: str
    user_id: str
    janitor_id: Optional[str] = None
    service_type: str
    status: str
    payment_status: str
    scheduled_date: Optional[str] = None
    scheduled_time: Optional[str] = None
    address: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    rooms: Optional[int] = None
    toilets: Optional[int] = None
    price: Optional[int] = None
    transport_fee: Optional[int] = None
    frequency: Optional[str] = None
    series_id: Optional[str] = None
    occurrence_index: Optional[int] = None
    is_gift: bool = False
    gift_recipient_name: Optional[str] = None
    gift_recipient_phone: Optional[str] = None
    scan_id: Optional[str] = None
    janitor_latitude: Optional[float] = None
    janitor_longitude: Optional[float] = None
    janitor_location_updated_at: Optional[datetime] = None
    area_m2: Optional[float] = None
    duration_hours: Optional[float] = None
    worker_count: Optional[int] = None
    notes: Optional[str] = None
    created_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None

    class Config:
        from_attributes = True
