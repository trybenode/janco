# JANCO FILE DOCUMENTATION
# Purpose: Booking transport pricing when address resolution has no distance.
# Why: It protects backend behavior against regressions.
# Uses or links to: backend/app/repositories/pricing_config.py, backend/app/schema/job_schema.py, backend/app/services/__init__.py, backend/app/services/booking_service.py, backend/app/services/location_service.py.
# Imported or linked from: None identified by static analysis; framework, runtime, or external consumers may exist.
# Entry point: Discovered by pytest.

"""Booking transport pricing when address resolution has no distance."""

import asyncio
from unittest.mock import AsyncMock

import pytest

from app.repositories.pricing_config import DEFAULT_CONFIG
from app.schema.job_schema import JobCreate
from app.services import booking_service
from app.services.location_service import ResolvedLocation


@pytest.mark.parametrize("distance", [None, 0.0, 11.0])
def test_booking_transport_uses_server_distance(monkeypatch, distance):
    resolved = ResolvedLocation("Test address", None, None, None, distance, "unresolved")
    monkeypatch.setattr(booking_service, "get_pool", lambda: None)
    monkeypatch.setattr(booking_service, "load_config", AsyncMock(return_value=DEFAULT_CONFIG))
    monkeypatch.setattr(booking_service, "resolve_address", AsyncMock(return_value=resolved))
    create_job = AsyncMock(side_effect=lambda data: data)
    monkeypatch.setattr(booking_service.job_repo, "create_job", create_job)

    result = asyncio.run(booking_service.create_booking(
        "customer-id",
        JobCreate(service_type="house_cleaning", address="Test address", distance_km=500),
    ))

    expected = booking_service.calculate_transport_fee(distance or 0.0, DEFAULT_CONFIG)
    assert result["transport_fee"] == expected
    create_job.assert_awaited_once()
