# JANCO FILE DOCUMENTATION
# Purpose: Contract coverage for customer gift-booking fields.
# Why: It protects backend behavior against regressions.
# Uses or links to: backend/app/schema/job_schema.py.
# Imported or linked from: None identified by static analysis; framework, runtime, or external consumers may exist.
# Entry point: Discovered by pytest.

"""Contract coverage for customer gift-booking fields."""

import pytest
from pydantic import ValidationError

from app.schema.job_schema import JobCreate


def test_gift_booking_requires_and_normalizes_recipient_details() -> None:
    booking = JobCreate(
        service_type="house_cleaning",
        is_gift=True,
        gift_recipient_name="  Ada  Lovelace ",
        gift_recipient_phone="08012345678",
        address="12 Example Street",
    )

    assert booking.gift_recipient_name == "Ada Lovelace"
    assert booking.gift_recipient_phone == "08012345678"


def test_gift_booking_rejects_missing_recipient_details() -> None:
    with pytest.raises(ValidationError):
        JobCreate(service_type="house_cleaning", is_gift=True, address="12 Example Street")


def test_regular_booking_rejects_recipient_details() -> None:
    with pytest.raises(ValidationError):
        JobCreate(
            service_type="house_cleaning",
            is_gift=False,
            gift_recipient_name="Ada Lovelace",
            gift_recipient_phone="08012345678",
        )
