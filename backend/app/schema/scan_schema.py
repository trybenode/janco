# JANCO FILE DOCUMENTATION
# Purpose: Pydantic schemas for room-scan endpoints.
# Why: It defines validated data shared at API boundaries.
# Uses or links to: backend/app/engines/pricing_engine.py, backend/app/security/input.py.
# Imported or linked from: backend/app/routes/room_scan_routes.py, backend/app/services/room_scan_service.py, backend/app/services/scan_session_service.py.

"""
Pydantic schemas for room-scan endpoints.

Separates the scan domain from job schemas to keep each module focused.
"""

from __future__ import annotations

from datetime import datetime
from typing import Dict, List, Optional

from pydantic import Field, field_validator

from app.security.input import StrictModel, normalize_optional_text, validate_base64_image
from app.engines.pricing_engine import ServiceType


# ---------------------------------------------------------------------------
# Request schemas
# ---------------------------------------------------------------------------

class RoomScanRequest(StrictModel):
    """Accept a base64-encoded room image for analysis.

    The image is processed by the room-scan engine, which returns
    size/clutter estimates and a price modifier.
    """
    image_base64: str = Field(
        ...,
        min_length=100,
        max_length=14_000_000,
        description="Base64-encoded JPEG or PNG image data.",
    )
    width_hint: Optional[int] = Field(
        None,
        ge=1,
        le=12000,
        description="Camera resolution width in pixels (optional).",
    )
    height_hint: Optional[int] = Field(
        None,
        ge=1,
        le=12000,
        description="Camera resolution height in pixels (optional).",
    )

    @field_validator("image_base64")
    @classmethod
    def strip_data_uri(cls, v: str) -> str:
        """Remove optional data-URI prefix (e.g. 'data:image/jpeg;base64,')."""
        return validate_base64_image(v)


class RoomDimensionsRequest(StrictModel):
    """Accept manual room dimensions (from user input or LiDAR/AR)."""
    width_m: float = Field(..., gt=0, le=100, description="Width in metres.")
    length_m: float = Field(..., gt=0, le=100, description="Length in metres.")
    clutter_score: float = Field(
        0.3,
        ge=0.0,
        le=1.0,
        description="Estimated clutter (0.0 = empty, 1.0 = extreme).",
    )


# ---------------------------------------------------------------------------
# Response schemas
# ---------------------------------------------------------------------------

class RoomScanResponse(StrictModel):
    """Result of a room-scan analysis."""
    estimated_area: float
    room_size: str
    clutter_level: str
    clutter_score: float
    price_modifier: float
    confidence: float
    analysis_mode: str
    details: List[str]
    scan_id: Optional[str] = None
    session_id: Optional[str] = None
    warnings: List[str] = Field(default_factory=list)


class ScanPriceResponse(StrictModel):
    """Combined scan result + price estimate."""
    scan: RoomScanResponse
    price_estimate: Optional[Dict] = None


class ScanSessionCreate(StrictModel):
    service_type: ServiceType = ServiceType.HOUSE_CLEANING
    room_label: Optional[str] = Field(None, max_length=80)
    capture_mode: str = Field("live", pattern=r"^(live|photo|manual)$")
    client: str = Field("web", pattern=r"^(web|expo)$")

    @field_validator("room_label")
    @classmethod
    def valid_room_label(cls, value: str | None) -> str | None:
        return normalize_optional_text(value, max_length=80)


class ScanFrame(StrictModel):
    image_base64: str = Field(..., min_length=100, max_length=14_000_000)
    width: int = Field(..., ge=1, le=12000)
    height: int = Field(..., ge=1, le=12000)
    orientation: str = Field("portrait", pattern=r"^(portrait|landscape|square)$")
    captured_at: Optional[datetime] = None

    @field_validator("image_base64")
    @classmethod
    def valid_frame(cls, value: str) -> str:
        return validate_base64_image(value)


class ScanSessionFinalize(StrictModel):
    consent: bool
    frames: List[ScanFrame] = Field(..., min_length=1, max_length=3)
    manual_area_m2: Optional[float] = Field(None, gt=0, le=2000)
    manual_clutter_level: Optional[str] = Field(None, pattern=r"^(minimal|moderate|heavy|extreme)$")

    @field_validator("consent")
    @classmethod
    def must_consent(cls, value: bool) -> bool:
        if not value:
            raise ValueError("Scan consent is required before uploading frames.")
        return value
