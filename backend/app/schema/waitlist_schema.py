# JANCO FILE DOCUMENTATION
# Purpose: Strict public waitlist contracts shared by the landing page and API.
# Why: It defines validated data shared at API boundaries.
# Uses or links to: backend/app/security/input.py.
# Imported or linked from: backend/app/routes/admin_routes.py, backend/app/routes/waitlist_routes.py, backend/tests/test_waitlist_schema.py.

"""Strict public waitlist contracts shared by the landing page and API."""

from __future__ import annotations

from typing import Literal

from pydantic import Field, field_validator

from app.security.input import StrictModel, normalize_plain_text, validate_email, validate_phone

WAITLIST_SERVICES = {
    "house_cleaning",
    "deep_cleaning",
    "post_construction",
    "laundry",
}
WAITLIST_EXPERIENCE = {
    "less_than_one_year",
    "one_to_two_years",
    "one_to_three_years",
    "three_to_five_years",
    "five_to_ten_years",
    "ten_plus_years",
    "none",
}


class WaitlistSubmission(StrictModel):
    first_name: str = Field(..., min_length=1, max_length=60)
    last_name: str = Field(..., min_length=1, max_length=60)
    email: str = Field(..., min_length=3, max_length=254)
    phone: str = Field(..., min_length=7, max_length=20)
    state_of_origin: str = Field(..., min_length=2, max_length=80)
    lga: str = Field(..., min_length=2, max_length=100)
    residential_address: str = Field(..., min_length=3, max_length=300)
    service_types: list[str] = Field(default_factory=list, max_length=4)
    experience_range: str | None = Field(None, max_length=40)
    bio: str | None = Field(None, max_length=1000)
    has_own_equipment: bool | None = None
    consent: bool = False
    consent_version: str = Field("waitlist-v1", min_length=1, max_length=30)
    source: str = Field("landing_page", min_length=1, max_length=40)

    @field_validator("first_name", "last_name", "state_of_origin", "lga")
    @classmethod
    def plain_short_text(cls, value: str) -> str:
        return normalize_plain_text(value, max_length=100)

    @field_validator("email")
    @classmethod
    def valid_email(cls, value: str) -> str:
        return validate_email(value)

    @field_validator("phone")
    @classmethod
    def valid_phone(cls, value: str) -> str:
        return validate_phone(value)

    @field_validator("residential_address")
    @classmethod
    def valid_address(cls, value: str) -> str:
        return normalize_plain_text(value, max_length=300)

    @field_validator("service_types")
    @classmethod
    def valid_services(cls, value: list[str]) -> list[str]:
        normalized = [normalize_plain_text(item, max_length=40) for item in value]
        if any(item not in WAITLIST_SERVICES for item in normalized):
            raise ValueError("One or more selected services are not available.")
        if len(set(normalized)) != len(normalized):
            raise ValueError("Selected services must be unique.")
        return normalized

    @field_validator("experience_range")
    @classmethod
    def valid_experience(cls, value: str | None) -> str | None:
        if value is None:
            return None
        normalized = normalize_plain_text(value, max_length=40)
        if normalized not in WAITLIST_EXPERIENCE:
            raise ValueError("Select a valid experience range.")
        return normalized

    @field_validator("bio")
    @classmethod
    def valid_bio(cls, value: str | None) -> str | None:
        return normalize_plain_text(value, max_length=1000, multiline=True, allow_empty=True) if value is not None else None

    @field_validator("consent_version", "source")
    @classmethod
    def valid_meta(cls, value: str) -> str:
        return normalize_plain_text(value, max_length=40)

    @field_validator("consent")
    @classmethod
    def must_consent(cls, value: bool) -> bool:
        if not value:
            raise ValueError("Consent is required to join the waitlist.")
        return value


class WaitlistStatusPatch(StrictModel):
    status: Literal["new", "contacted", "converted", "archived"]

