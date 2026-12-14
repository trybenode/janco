# JANCO FILE DOCUMENTATION
# Purpose: Pydantic schemas for chat/messaging endpoints.
# Why: It defines validated data shared at API boundaries.
# Uses or links to: backend/app/security/input.py.
# Imported or linked from: backend/app/routes/chat_routes.py, backend/tests/test_chat_completion.py, backend/tests/test_input_security.py.

"""Pydantic schemas for chat/messaging endpoints."""

from __future__ import annotations

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field, field_validator

from app.security.input import StrictModel, normalize_plain_text


class MessageCreate(StrictModel):
    """Payload for sending a chat message."""
    content: str = Field(..., min_length=1, max_length=1000)

    @field_validator("content")
    @classmethod
    def trim_content(cls, value: str) -> str:
        return normalize_plain_text(value, max_length=1000, multiline=True)


class MessageResponse(BaseModel):
    """Chat message returned by the API."""
    id: str
    job_id: str
    sender_id: str
    content: str
    read_at: Optional[datetime] = None
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True
