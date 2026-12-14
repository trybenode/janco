# JANCO FILE DOCUMENTATION
# Purpose: Public, backend-authoritative service catalog.
# Why: It exposes server capabilities through the HTTP API.
# Uses or links to: backend/app/catalog.py, backend/app/db/pool.py, backend/app/repositories/pricing_config.py.
# Imported or linked from: backend/app/main.py.
# API clients: web/lib/api.ts.

"""Public, backend-authoritative service catalog."""

from __future__ import annotations

from fastapi import APIRouter

from app.catalog import SERVICE_CATALOG, extra_catalog_item
from app.db.pool import get_pool
from app.repositories.pricing_config import load_config

router = APIRouter(prefix="/services", tags=["Services"])


@router.get("/catalog")
async def get_catalog():
    """Return service definitions and currently configured extra prices."""
    config = await load_config(get_pool())
    services = []
    for service in SERVICE_CATALOG:
        item = {key: value for key, value in service.items() if key != "extra_keys"}
        item["extras"] = [extra_catalog_item(key, config) for key in service["extra_keys"]]
        services.append(item)
    return {"services": services, "version": "2026.10.28"}
