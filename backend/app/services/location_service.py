# JANCO FILE DOCUMENTATION
# Purpose: Server-authoritative address resolution and transport distance helpers.
# Why: It keeps business workflows separate from HTTP handlers.
# Uses or links to: backend/app/config.py, backend/app/security/input.py.
# Imported or linked from: backend/app/routes/location_routes.py, backend/app/services/booking_service.py, backend/app/services/pricing_service.py, backend/tests/test_booking_transport.py.

"""Server-authoritative address resolution and transport distance helpers."""

from __future__ import annotations

import math
from dataclasses import dataclass

import httpx

from app.config import settings
from app.security.input import normalize_plain_text, normalize_optional_text


@dataclass(frozen=True)
class ResolvedLocation:
    address: str
    landmark: str | None
    latitude: float | None
    longitude: float | None
    distance_km: float | None
    status: str


def _distance_km(lat1: float, lng1: float, lat2: float, lng2: float) -> float:
    """Return great-circle distance without exposing raw address data."""
    radius = 6371.0088
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    d_phi = math.radians(lat2 - lat1)
    d_lambda = math.radians(lng2 - lng1)
    value = math.sin(d_phi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(d_lambda / 2) ** 2
    return round(radius * 2 * math.atan2(math.sqrt(value), math.sqrt(1 - value)), 2)


async def resolve_address(address: str, landmark: str | None = None) -> ResolvedLocation:
    """Resolve an address using the configured provider.

    A missing provider key intentionally produces an unresolved result. The
    API never treats a browser-supplied distance as authoritative.
    """
    normalized_address = normalize_plain_text(address, max_length=300)
    normalized_landmark = normalize_optional_text(landmark, max_length=200)
    if not settings.GEOCODING_API_KEY or settings.GEOCODING_PROVIDER != "google":
        return ResolvedLocation(normalized_address, normalized_landmark, None, None, None, "unresolved")

    try:
        async with httpx.AsyncClient(timeout=settings.GEOCODING_TIMEOUT_SECONDS) as client:
            response = await client.get(
                "https://maps.googleapis.com/maps/api/geocode/json",
                params={
                    "address": normalized_address,
                    "components": f"country:{settings.GEOCODING_COUNTRY}",
                    "key": settings.GEOCODING_API_KEY,
                },
            )
            response.raise_for_status()
            payload = response.json()
        result = (payload.get("results") or [None])[0]
        geometry = (result or {}).get("geometry") or {}
        location = geometry.get("location") or {}
        latitude = float(location["lat"])
        longitude = float(location["lng"])
        formatted = str((result or {}).get("formatted_address") or normalized_address)[:300]
    except (httpx.HTTPError, KeyError, TypeError, ValueError, IndexError):
        return ResolvedLocation(normalized_address, normalized_landmark, None, None, None, "unresolved")

    distance = None
    if settings.SERVICE_ORIGIN_LAT is not None and settings.SERVICE_ORIGIN_LNG is not None:
        distance = _distance_km(settings.SERVICE_ORIGIN_LAT, settings.SERVICE_ORIGIN_LNG, latitude, longitude)
    return ResolvedLocation(formatted, normalized_landmark, latitude, longitude, distance, "resolved")
