# JANCO FILE DOCUMENTATION
# Purpose: Provides room scan HTTP endpoints for the JANCO backend.
# Why: It exposes server capabilities through the HTTP API.
# Uses or links to: backend/app/engines/pricing_engine.py, backend/app/middleware/auth.py, backend/app/repositories/__init__.py, backend/app/repositories/scan_repo.py, backend/app/schema/scan_schema.py, backend/app/security/input.py, backend/app/services/__init__.py, backend/app/services/room_scan_service.py; 1 more in docs/file-inventory.md.
# Imported or linked from: backend/app/main.py.
# API clients: frontend/api/roomScanApi.js, web/lib/api.ts.

"""
Room Scan Routes.

Endpoints for AI-powered room analysis:
  - POST /v1/scan/image     — analyse a room photo
  - POST /v1/scan/dimensions — analyse from manual measurements
  - POST /v1/scan/estimate   — scan + price estimate combo
"""

from __future__ import annotations

from typing import Dict, Optional

from fastapi import APIRouter, Depends
from pydantic import Field, field_validator, model_validator

from app.middleware.auth import get_current_user
from app.schema.scan_schema import (
    RoomDimensionsRequest,
    RoomScanRequest,
    RoomScanResponse,
    ScanPriceResponse,
    ScanSessionCreate,
    ScanSessionFinalize,
)
from app.services import room_scan_service
from app.security.input import StrictModel, validate_base64_image, validate_extras, validate_extras_for_service
from app.engines.pricing_engine import ServiceType, SurgePeriod
from app.services import scan_session_service
import uuid

router = APIRouter(prefix="/scan", tags=["Room Scan"])


@router.post("/sessions")
async def create_scan_session(payload: ScanSessionCreate, user_id: str = Depends(get_current_user)):
    return await scan_session_service.create_session(user_id, payload)


@router.post("/sessions/{session_id}/finalize", response_model=RoomScanResponse)
async def finalize_scan_session(session_id: uuid.UUID, payload: ScanSessionFinalize, user_id: str = Depends(get_current_user)):
    return await scan_session_service.finalize_session(user_id, str(session_id), payload)


@router.post("/sessions/{session_id}/cancel")
async def cancel_scan_session(session_id: uuid.UUID, user_id: str = Depends(get_current_user)):
    return await scan_session_service.cancel_session(user_id, str(session_id))


@router.get("/sessions/{session_id}")
async def get_scan_session(session_id: uuid.UUID, user_id: str = Depends(get_current_user)):
    from fastapi import HTTPException
    from app.repositories import scan_repo
    session = await scan_repo.get_owned_session(str(session_id), user_id)
    if not session:
        raise HTTPException(status_code=404, detail="Scan session not found.")
    return session


@router.post("/image", response_model=RoomScanResponse)
async def scan_image(
    payload: RoomScanRequest,
    user_id: str = Depends(get_current_user),
):
    """Analyse a room image and return size/clutter estimates.

    Accepts a base64-encoded JPEG or PNG. Returns estimated area,
    room classification, clutter level, and price modifier.
    """
    return await room_scan_service.scan_room_image(payload, user_id)


@router.post("/dimensions", response_model=RoomScanResponse)
async def scan_dimensions(
    payload: RoomDimensionsRequest,
    user_id: str = Depends(get_current_user),
):
    """Analyse a room from manual width/length measurements.

    Used when the customer provides dimensions directly or when
    a future LiDAR/AR module supplies precise measurements.
    """
    return await room_scan_service.scan_room_dimensions(payload, user_id)


class ScanEstimateRequest(StrictModel):
    """Combined request: image scan + pricing parameters."""
    image_base64: str = Field(..., min_length=100, max_length=14_000_000)
    width_hint: Optional[int] = Field(None, ge=1, le=12000)
    height_hint: Optional[int] = Field(None, ge=1, le=12000)
    service_type: ServiceType = ServiceType.HOUSE_CLEANING
    rooms: int = Field(1, ge=0, le=50)
    toilets: int = Field(0, ge=0, le=30)
    extras: Optional[Dict[str, bool]] = None
    use_fixed: bool = True
    surge: SurgePeriod = SurgePeriod.NORMAL

    @field_validator("image_base64")
    @classmethod
    def valid_image(cls, value: str) -> str:
        return validate_base64_image(value)

    @field_validator("extras")
    @classmethod
    def valid_extra_keys(cls, value: Dict[str, bool] | None) -> Dict[str, bool] | None:
        return validate_extras(value)

    @model_validator(mode="after")
    def validate_service_extras(self):
        validate_extras_for_service(self.service_type.value, self.extras)
        return self


@router.post("/estimate", response_model=ScanPriceResponse)
async def scan_and_estimate(
    payload: ScanEstimateRequest,
    user_id: str = Depends(get_current_user),
):
    """Scan a room image and return both analysis and adjusted price.

    Combines the scan engine's price modifier with the pricing engine
    so the customer gets a single call for scan + quote.
    """
    scan_req = RoomScanRequest(
        image_base64=payload.image_base64,
        width_hint=payload.width_hint,
        height_hint=payload.height_hint,
    )
    return await room_scan_service.scan_and_estimate_price(
        req=scan_req,
        user_id=user_id,
        service_type=payload.service_type.value,
        rooms=payload.rooms,
        toilets=payload.toilets,
        extras=payload.extras,
        use_fixed=payload.use_fixed,
        surge=payload.surge.value,
    )
