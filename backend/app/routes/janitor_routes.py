# JANCO FILE DOCUMENTATION
# Purpose: Provides janitor HTTP endpoints for the JANCO backend.
# Why: It exposes server capabilities through the HTTP API.
# Uses or links to: backend/app/engines/pricing_engine.py, backend/app/middleware/auth.py, backend/app/security/input.py, backend/app/services/__init__.py, backend/app/services/janitor_service.py.
# Imported or linked from: backend/app/main.py.
# API clients: frontend/api/janitorApi.js, web/lib/api.ts.

"""
Janitor Routes.

Nearby janitor search (using the dispatch engine), profile lookup,
and availability toggle.
"""

from __future__ import annotations

import uuid

from fastapi import APIRouter, Depends, Query
from pydantic import Field, field_validator

from app.middleware.auth import get_current_user
from app.services import janitor_service
from app.engines.pricing_engine import ServiceType
from app.security.input import StrictModel, normalize_optional_text, validate_phone

router = APIRouter(prefix="/janitors", tags=["Janitors"])


class JanitorRegistrationRequest(StrictModel):
    phone: str = Field(..., min_length=7, max_length=20)
    address: str = Field(..., min_length=1, max_length=300)
    service_types: list[str] = Field(..., min_length=1, max_length=10)
    experience: str | None = Field(None, max_length=1000)
    bio: str | None = Field(None, max_length=1000)

    @field_validator("phone")
    @classmethod
    def valid_phone(cls, value: str) -> str:
        return validate_phone(value)

    @field_validator("address")
    @classmethod
    def valid_address(cls, value: str) -> str:
        return normalize_optional_text(value, max_length=300) or ""

    @field_validator("experience", "bio")
    @classmethod
    def valid_text(cls, value: str | None) -> str | None:
        return normalize_optional_text(value, max_length=1000, multiline=True)

    @field_validator("service_types")
    @classmethod
    def valid_services(cls, values: list[str]) -> list[str]:
        allowed = {item.value for item in ServiceType}
        normalized = [str(value).strip().lower() for value in values]
        if not normalized or any(value not in allowed for value in normalized):
            raise ValueError("One or more service types are not available.")
        return list(dict.fromkeys(normalized))


@router.get("/nearby")
async def get_nearby(
    lat: float = Query(..., ge=-90, le=90, description="Job latitude"),
    lng: float = Query(..., ge=-180, le=180, description="Job longitude"),
    service_type: ServiceType = Query(..., description="Requested service type"),
    _user_id: str = Depends(get_current_user),
):
    """Return ranked list of available janitors near the job location."""
    return await janitor_service.get_nearby_janitors(lat, lng, service_type.value)


@router.get("/me/earnings")
async def get_my_earnings(user_id: str = Depends(get_current_user)):
    """Return earnings belonging only to the authenticated janitor."""
    return await janitor_service.get_earnings(user_id)


@router.get("/{janitor_id}")
async def get_profile(
    janitor_id: uuid.UUID,
    _user_id: str = Depends(get_current_user),
):
    """Get a janitor's public profile."""
    return await janitor_service.get_janitor_profile(str(janitor_id))


@router.post("/register")
async def register_janitor(
    payload: JanitorRegistrationRequest,
    user_id: str = Depends(get_current_user),
):
    """Register the current user as a janitor (pending approval).

    Payload fields:
        phone, address, service_types (list of strings),
        experience (string), bio (string).
    """
    return await janitor_service.register_janitor(user_id, payload.model_dump())


@router.patch("/me/availability")
async def toggle_availability(
    available: bool = Query(...),
    lat: float = Query(None, ge=-90, le=90, description="Janitor's current latitude"),
    lng: float = Query(None, ge=-180, le=180, description="Janitor's current longitude"),
    user_id: str = Depends(get_current_user),
):
    """Toggle the current janitor's availability status.

    When going online, optionally update the janitor's GPS location
    so the dispatch engine uses their current position.
    """
    return await janitor_service.update_availability(user_id, available, lat=lat, lng=lng)
