# JANCO FILE DOCUMENTATION
# Purpose: Completed jobs must not accept new chat messages.
# Why: It protects backend behavior against regressions.
# Uses or links to: backend/app/routes/chat_routes.py, backend/app/schema/chat_schema.py.
# Imported or linked from: None identified by static analysis; framework, runtime, or external consumers may exist.
# Entry point: Discovered by pytest.

"""Completed jobs must not accept new chat messages."""
from unittest.mock import AsyncMock
from uuid import uuid4

import pytest
from fastapi import HTTPException

from app.routes import chat_routes
from app.schema.chat_schema import MessageCreate


@pytest.mark.asyncio
async def test_completed_job_rejects_http_message(monkeypatch):
    monkeypatch.setattr(chat_routes, "_authorize_chat", AsyncMock(return_value={"status": "completed"}))
    create = AsyncMock()
    monkeypatch.setattr(chat_routes.message_repo, "create_message", create)
    with pytest.raises(HTTPException) as caught:
        await chat_routes.send_message(uuid4(), MessageCreate(content="Hello"), "customer")
    assert caught.value.status_code == 409
    create.assert_not_awaited()


@pytest.mark.asyncio
async def test_completion_race_rejects_message(monkeypatch):
    monkeypatch.setattr(chat_routes, "_authorize_chat", AsyncMock(return_value={"status": "in_progress"}))
    monkeypatch.setattr(chat_routes.message_repo, "create_message", AsyncMock(return_value={}))
    with pytest.raises(HTTPException) as caught:
        await chat_routes.send_message(uuid4(), MessageCreate(content="Hello"), "customer")
    assert caught.value.status_code == 409
