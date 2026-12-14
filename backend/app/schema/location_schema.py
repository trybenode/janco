# JANCO FILE DOCUMENTATION
# Purpose: Strict location request/response contracts.
# Why: It defines validated data shared at API boundaries.
# Uses or links to: backend/app/security/input.py.
# Imported or linked from: backend/app/routes/location_routes.py.

"""Strict location request/response contracts."""

from __future__ import annotations

from pydantic import Field, field_validator

from app.security.input import StrictModel, normalize_optional_text, normalize_plain_text


class LocationResolveRequest(StrictModel):
    address: str = Field(..., min_length=3, max_length=300)
    landmark: str | None = Field(None, max_length=200)

    @field_validator("address")
    @classmethod
    def normalize_address(cls, value: str) -> str:
        return normalize_plain_text(value, max_length=300)

    @field_validator("landmark")
    @classmethod
    def normalize_landmark(cls, value: str | None) -> str | None:
        return normalize_optional_text(value, max_length=200)


class LocationResolveResponse(StrictModel):
    address: str
    landmark: str | None = None
    latitude: float | None = None
    longitude: float | None = None
    distance_km: float | None = None
    status: str
