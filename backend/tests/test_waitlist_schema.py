# JANCO FILE DOCUMENTATION
# Purpose: Contract coverage for public landing-page waitlist inputs.
# Why: It protects backend behavior against regressions.
# Uses or links to: backend/app/schema/waitlist_schema.py.
# Imported or linked from: None identified by static analysis; framework, runtime, or external consumers may exist.
# Entry point: Discovered by pytest.

"""Contract coverage for public landing-page waitlist inputs."""

import pytest
from pydantic import ValidationError

from app.schema.waitlist_schema import WaitlistSubmission


def base_payload() -> dict:
    return {
        "first_name": "Ada",
        "last_name": "Lovelace",
        "email": "ada@example.com",
        "phone": "+234 801 234 5678",
        "state_of_origin": "Lagos",
        "lga": "Ikeja",
        "residential_address": "12 Example Street",
        "consent": True,
    }


def test_customer_waitlist_normalizes_plain_text() -> None:
    payload = base_payload()
    payload["first_name"] = "  Ada\u0301  "
    result = WaitlistSubmission(**payload)
    assert result.first_name == "Adá"
    assert result.email == "ada@example.com"


def test_waitlist_rejects_unknown_fields_and_markup_controls() -> None:
    payload = base_payload()
    payload["is_admin"] = True
    with pytest.raises(ValidationError):
        WaitlistSubmission(**payload)

    payload = base_payload()
    payload["first_name"] = "Ada\x01"
    with pytest.raises(ValidationError):
        WaitlistSubmission(**payload)


def test_janitor_fields_use_allowlists() -> None:
    payload = base_payload() | {
        "service_types": ["house_cleaning", "laundry"],
        "experience_range": "one_to_two_years",
        "bio": "I have three years of experience.",
        "has_own_equipment": True,
    }
    result = WaitlistSubmission(**payload)
    assert result.service_types == ["house_cleaning", "laundry"]

    payload["service_types"] = ["unsupported_service"]
    with pytest.raises(ValidationError):
        WaitlistSubmission(**payload)
