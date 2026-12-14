# JANCO FILE DOCUMENTATION
# Purpose: Address resolution used by quote and booking flows.
# Why: It exposes server capabilities through the HTTP API.
# Uses or links to: backend/app/middleware/auth.py, backend/app/schema/location_schema.py, backend/app/services/location_service.py.
# Imported or linked from: backend/app/main.py.
# API clients: web/lib/api.ts.

"""Address resolution used by quote and booking flows."""

from fastapi import APIRouter, Depends

from app.middleware.auth import get_current_user
from app.schema.location_schema import LocationResolveRequest, LocationResolveResponse
from app.services.location_service import resolve_address

router = APIRouter(prefix="/locations", tags=["Locations"])


@router.post("/resolve", response_model=LocationResolveResponse)
async def resolve_location(payload: LocationResolveRequest, _user_id: str = Depends(get_current_user)):
    resolved = await resolve_address(payload.address, payload.landmark)
    return {
        "address": resolved.address,
        "landmark": resolved.landmark,
        "latitude": resolved.latitude,
        "longitude": resolved.longitude,
        "distance_km": resolved.distance_km,
        "status": resolved.status,
    }
