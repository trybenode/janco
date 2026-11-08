# JANCO FILE DOCUMENTATION
# Purpose: Provides pricing business operations for the JANCO backend.
# Why: It keeps business workflows separate from HTTP handlers.
# Uses or links to: backend/app/db/pool.py, backend/app/engines/pricing_engine.py, backend/app/repositories/__init__.py, backend/app/repositories/pricing_config.py, backend/app/repositories/scan_repo.py, backend/app/schema/job_schema.py, backend/app/services/location_service.py.
# Imported or linked from: backend/app/routes/pricing_routes.py.

"""
Pricing Service.

Orchestrates the pricing engine to produce price estimates.
Loads rates from the pricing_config DB table (cached) and injects them
into the engine so rates are dynamic without a redeploy.
"""

from __future__ import annotations

from datetime import datetime, timedelta, timezone
from typing import Optional

from app.db.pool import get_pool
from app.engines.pricing_engine import (
    PriceResult,
    calculate_scan_price,
    calculate_standard_price,
    calculate_transport_fee,
)
from app.repositories.pricing_config import load_config
from app.schema.job_schema import PriceEstimateRequest, PriceEstimateResponse
from app.services.location_service import resolve_address
from app.repositories import scan_repo
from fastapi import HTTPException


async def estimate_price(
    req: PriceEstimateRequest,
    scan_modifier: Optional[float] = None,
    distance_km: Optional[float] = None,
    user_id: str | None = None,
) -> PriceEstimateResponse:
    """Compute a price estimate from the request parameters.

    Args:
        req: Validated request with service_type, rooms, toilets, extras,
             use_scan flag, area_m2, and surge period.
        scan_modifier: Clutter modifier from the scan engine (default 1.0).
        distance_km: Janitor distance for transport surcharge calculation.

    Returns:
        PriceEstimateResponse with total, breakdown, transport_fee, and mode.
    """
    config = await load_config(get_pool())

    resolved = None
    if req.address:
        resolved = await resolve_address(req.address, req.landmark)
    # Never use a browser-provided distance for an authoritative quote. The
    # optional argument remains for backwards-compatible callers but is
    # intentionally ignored.
    authoritative_distance = resolved.distance_km if resolved else None
    transport_fee = calculate_transport_fee(authoritative_distance or 0.0, config)

    scan_area = req.area_m2
    effective_scan_modifier = scan_modifier or 1.0
    if req.scan_id:
        if not user_id:
            raise HTTPException(status_code=401, detail="A user session is required for a verified scan.")
        scan = await scan_repo.get_verified_scan(req.scan_id, user_id)
        if not scan:
            raise HTTPException(status_code=422, detail="The room scan is missing, expired, or does not belong to this account.")
        scan_area = float(scan["estimated_area"])
        effective_scan_modifier = float(scan["price_modifier"])

    if req.use_scan and scan_area and scan_area > 0:
        result: PriceResult = calculate_scan_price(
            area_m2=scan_area,
            clutter_modifier=effective_scan_modifier,
            config=config,
            surge=req.surge.value if hasattr(req.surge, "value") else req.surge,
            transport_fee=transport_fee,
        )
    else:
        result = calculate_standard_price(
            service_type=req.service_type.value if hasattr(req.service_type, "value") else req.service_type,
            rooms=req.rooms,
            toilets=req.toilets,
            clothes_count=req.clothes_count,
            extras=req.extras,
            surge=req.surge.value if hasattr(req.surge, "value") else req.surge,
            config=config,
            transport_fee=transport_fee,
        )

    price_adjustment = result.total - result.base_amount - result.extras_total - result.transport_fee
    return PriceEstimateResponse(
        total=result.total,
        breakdown=result.breakdown,
        mode=result.mode,
        surge_multiplier=result.surge_multiplier,
        transport_fee=result.transport_fee,
        base_amount=result.base_amount,
        extras_total=result.extras_total,
        discount=0,
        price_adjustment=price_adjustment,
        duration_hours=result.duration_hours,
        workers=result.workers,
        pricing_version="db-config-v1",
        expires_at=datetime.now(timezone.utc) + timedelta(minutes=10),
        distance_km=authoritative_distance,
        location_status=resolved.status if resolved else "not_provided",
        location_address=resolved.address if resolved else None,
    )
