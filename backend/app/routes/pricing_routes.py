# JANCO FILE DOCUMENTATION
# Purpose: Provides pricing HTTP endpoints for the JANCO backend.
# Why: It exposes server capabilities through the HTTP API.
# Uses or links to: backend/app/middleware/auth.py, backend/app/schema/job_schema.py, backend/app/services/__init__.py, backend/app/services/pricing_service.py.
# Imported or linked from: backend/app/main.py.
# API clients: frontend/api/pricingApi.js, web/lib/api.ts.

"""
Pricing Routes.

Single endpoint to get a price estimate.  Protected so only
authenticated users can query prices.
"""

from __future__ import annotations

from fastapi import APIRouter, Depends

from app.middleware.auth import get_current_user
from app.schema.job_schema import PriceEstimateRequest, PriceEstimateResponse
from app.services import pricing_service

router = APIRouter(prefix="/pricing", tags=["Pricing"])


@router.post("/estimate", response_model=PriceEstimateResponse)
async def estimate_price(
    payload: PriceEstimateRequest,
    user_id: str = Depends(get_current_user),
):
    """Return a price estimate with itemised breakdown.

    Supports standard (per-room) and scan (per-m²) modes.
    Optionally includes transport surcharge when distance_km is provided.
    """
    return await pricing_service.estimate_price(
        req=payload,
        user_id=user_id,
    )
