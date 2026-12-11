# JANCO FILE DOCUMENTATION
# Purpose: Regression coverage for JSONB booking insert parameters.
# Why: It protects backend behavior against regressions.
# Uses or links to: backend/app/repositories/__init__.py, backend/app/repositories/job_repo.py.
# Imported or linked from: None identified by static analysis; framework, runtime, or external consumers may exist.
# Entry point: Discovered by pytest.

"""Regression coverage for JSONB booking insert parameters."""

import asyncio
import json
from contextlib import asynccontextmanager
from unittest.mock import AsyncMock
from uuid import UUID

import pytest

from app.repositories import job_repo


@pytest.mark.parametrize("extras", [{}, {"kitchen": True, "window_cleaning": False}])
def test_create_job_serializes_extras(monkeypatch, extras):
    customer_id = "e29b5063-3fe8-4d01-a489-c5cfa757029b"
    data = {"user_id": customer_id, "service_type": "house_cleaning", "extras": extras}

    async def insert(query, *values):
        assert "INSERT INTO jobs" in query
        assert values[0] == UUID(customer_id)
        # asyncpg's default JSONB codec accepts JSON text, not a dict.
        assert isinstance(values[2], str)
        assert json.loads(values[2]) == extras
        return {"id": "job-id"}

    connection = type("Connection", (), {})()
    connection.fetchrow = AsyncMock(side_effect=insert)

    class Pool:
        @asynccontextmanager
        async def acquire(self):
            yield connection

    monkeypatch.setattr(job_repo, "get_pool", lambda: Pool())
    result = asyncio.run(job_repo.create_job(data))

    assert result == {"id": "job-id"}
    assert data["extras"] == extras
    connection.fetchrow.assert_awaited_once()
