# JANCO FILE DOCUMENTATION
# Purpose: Contract tests for the shared API input security boundary.
# Why: It protects backend behavior against regressions.
# Uses or links to: backend/app/schema/chat_schema.py, backend/app/schema/job_schema.py, backend/app/schema/user_schema.py, backend/app/security/input.py.
# Imported or linked from: None identified by static analysis; framework, runtime, or external consumers may exist.
# Entry point: Discovered by pytest.

"""Contract tests for the shared API input security boundary."""

from datetime import date, timedelta

import pytest
from pydantic import ValidationError

from app.schema.chat_schema import MessageCreate
from app.schema.job_schema import JobCreate
from app.schema.user_schema import UserCreate
from app.security.input import (
    normalize_plain_text,
    validate_base64_image,
    validate_callback_url,
    validate_extras,
)


def test_plain_text_normalizes_unicode_and_newlines() -> None:
    assert normalize_plain_text("  Cafe\u0301\r\nready  ", max_length=40, multiline=True) == "Café\nready"


def test_plain_text_rejects_disallowed_controls_and_overlength() -> None:
    with pytest.raises(ValueError):
        normalize_plain_text("hello\x01world", max_length=40)
    with pytest.raises(ValueError):
        normalize_plain_text("x" * 41, max_length=40)


def test_strict_models_reject_unknown_fields_and_markup_is_plain_text() -> None:
    with pytest.raises(ValidationError):
        UserCreate(email="person@example.com", password="Goodpass1", full_name="A", accepted_terms=True, is_admin=True)
    message = MessageCreate(content=" <script>alert(1)</script> ")
    assert message.content == "<script>alert(1)</script>"


def test_booking_contract_bounds_date_and_extras() -> None:
    valid = JobCreate(
        service_type="house_cleaning",
        scheduled_date=(date.today() + timedelta(days=1)).isoformat(),
        scheduled_time="09:00",
        address="12 Example Street",
        extras={"kitchen": True},
    )
    assert valid.service_type.value == "house_cleaning"
    with pytest.raises(ValidationError):
        JobCreate(service_type="unknown", extras={"not_a_catalog_item": True})
    with pytest.raises(ValueError):
        validate_extras({"kitchen": "yes"})


def test_urls_and_image_signatures_are_allowlisted() -> None:
    assert validate_callback_url("/payment/callback") == "/payment/callback"
    with pytest.raises(ValueError):
        validate_callback_url("https://app.example.com/payment/callback")
    with pytest.raises(ValueError):
        validate_callback_url("javascript:alert(1)")
    import base64
    png = base64.b64encode(b"\x89PNG\r\n\x1a\n" + b"0" * 100).decode()
    assert validate_base64_image(png).startswith("iVBOR")
    with pytest.raises(ValueError):
        validate_base64_image(base64.b64encode(b"not-an-image" * 30).decode())
