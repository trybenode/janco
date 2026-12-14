# JANCO FILE DOCUMENTATION
# Purpose: Pydantic schemas for user/profile endpoints.
# Why: It defines validated data shared at API boundaries.
# Uses or links to: backend/app/security/input.py.
# Imported or linked from: backend/app/routes/admin_routes.py, backend/app/routes/auth_routes.py, backend/tests/test_input_security.py.

"""Pydantic schemas for user/profile endpoints."""

from __future__ import annotations

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field, field_validator

from app.security.input import (
    StrictModel,
    normalize_optional_text,
    normalize_plain_text,
    validate_base64url_key,
    validate_email,
    validate_https_or_relative_url,
    validate_phone,
    validate_push_endpoint,
)


def _validate_password_strength(v: str) -> str:
    """Enforce minimum password complexity rules."""
    if any(ord(char) < 32 or ord(char) == 127 for char in v):
        raise ValueError("Password contains unsupported control characters.")
    if len(v) < 8:
        raise ValueError("Password must be at least 8 characters.")
    if not any(c.isupper() for c in v):
        raise ValueError("Password must contain at least one uppercase letter.")
    if not any(c.isdigit() for c in v):
        raise ValueError("Password must contain at least one digit.")
    return v


class UserCreate(StrictModel):
    """Payload for user signup."""
    email: str = Field(..., min_length=3, max_length=254)
    password: str = Field(..., min_length=8, max_length=128)
    full_name: str = Field(..., min_length=1, max_length=80)
    accepted_terms: bool = False

    @field_validator("password")
    @classmethod
    def password_strength(cls, v: str) -> str:
        return _validate_password_strength(v)

    @field_validator("email")
    @classmethod
    def valid_email(cls, v: str) -> str:
        return validate_email(v)

    @field_validator("full_name")
    @classmethod
    def valid_name(cls, v: str) -> str:
        return normalize_plain_text(v, max_length=80)

    @field_validator("accepted_terms")
    @classmethod
    def must_accept_terms(cls, v: bool) -> bool:
        if not v:
            raise ValueError("You must accept the Terms & Conditions and Privacy Policy.")
        return v


class UserLogin(StrictModel):
    """Payload for login — full_name not required."""
    email: str = Field(..., min_length=3, max_length=254)
    password: str = Field(..., min_length=1, max_length=128)

    @field_validator("email")
    @classmethod
    def valid_email(cls, v: str) -> str:
        return validate_email(v)

    @field_validator("password")
    @classmethod
    def valid_password(cls, v: str) -> str:
        if any(ord(char) < 32 or ord(char) == 127 for char in v):
            raise ValueError("Password contains unsupported control characters.")
        return v


class RefreshTokenRequest(StrictModel):
    """Optional body used by Expo; the PWA supplies the HttpOnly cookie."""
    refresh_token: Optional[str] = Field(None, min_length=20, max_length=512)

    @field_validator("refresh_token")
    @classmethod
    def valid_refresh_token(cls, v: str | None) -> str | None:
        return normalize_optional_text(v, max_length=512)


class ProfileUpdate(StrictModel):
    """Payload for updating a user profile."""
    full_name: Optional[str] = Field(None, min_length=1, max_length=80)
    phone: Optional[str] = Field(None, min_length=7, max_length=20)
    avatar_url: Optional[str] = Field(None, max_length=2048)
    address: Optional[str] = Field(None, min_length=1, max_length=300)
    landmark: Optional[str] = Field(None, max_length=200)
    lat: Optional[float] = Field(None, ge=-90, le=90)
    lng: Optional[float] = Field(None, ge=-180, le=180)
    is_registered: Optional[bool] = None

    @field_validator("full_name")
    @classmethod
    def valid_name(cls, v: str | None) -> str | None:
        return normalize_optional_text(v, max_length=80)

    @field_validator("phone")
    @classmethod
    def valid_phone(cls, v: str | None) -> str | None:
        return validate_phone(v) if v is not None else None

    @field_validator("avatar_url")
    @classmethod
    def valid_avatar_url(cls, v: str | None) -> str | None:
        return validate_https_or_relative_url(v) if v else None

    @field_validator("address")
    @classmethod
    def valid_address(cls, v: str | None) -> str | None:
        return normalize_optional_text(v, max_length=300)

    @field_validator("landmark")
    @classmethod
    def valid_landmark(cls, v: str | None) -> str | None:
        return normalize_optional_text(v, max_length=200)


class PasswordUpdate(StrictModel):
    """Payload for updating password."""
    password: str = Field(..., min_length=8, max_length=128)

    @field_validator("password")
    @classmethod
    def password_strength(cls, v: str) -> str:
        return _validate_password_strength(v)


class PasswordResetRequest(StrictModel):
    """Payload for requesting a password reset email."""
    email: str = Field(..., min_length=3, max_length=254)

    @field_validator("email")
    @classmethod
    def valid_email(cls, v: str) -> str:
        return validate_email(v)


class PasswordResetConfirm(StrictModel):
    """Payload for confirming a password reset with token."""
    token: str = Field(..., min_length=20, max_length=256)
    new_password: str = Field(..., min_length=8, max_length=128)

    @field_validator("new_password")
    @classmethod
    def password_strength(cls, v: str) -> str:
        return _validate_password_strength(v)


class PushTokenRequest(StrictModel):
    """Payload for registering an Expo push token."""
    push_token: str = Field(..., min_length=10, max_length=512)

    @field_validator("push_token")
    @classmethod
    def valid_push_token(cls, v: str) -> str:
        return normalize_plain_text(v, max_length=512)


class NotificationPreferencesUpdate(StrictModel):
    booking: Optional[bool] = None
    assignment: Optional[bool] = None
    status: Optional[bool] = None
    chat: Optional[bool] = None
    payment: Optional[bool] = None
    reminders: Optional[bool] = None


class DeleteAccountRequest(StrictModel):
    """Payload for confirming account deletion with a password."""
    password: str = Field(..., min_length=1, max_length=128)


class WebPushSubscriptionRequest(StrictModel):
    """Browser push subscription returned by the Push API."""

    endpoint: str = Field(..., min_length=12, max_length=2048)
    keys: dict[str, str]
    user_agent: Optional[str] = Field(None, max_length=512)

    @field_validator("endpoint")
    @classmethod
    def valid_endpoint(cls, v: str) -> str:
        return validate_push_endpoint(v)

    @field_validator("keys")
    @classmethod
    def valid_keys(cls, v: dict[str, str]) -> dict[str, str]:
        if set(v) != {"p256dh", "auth"}:
            raise ValueError("Push subscription keys are incomplete.")
        return {key: validate_base64url_key(value) for key, value in v.items()}

    @field_validator("user_agent")
    @classmethod
    def valid_user_agent(cls, v: str | None) -> str | None:
        return normalize_optional_text(v, max_length=512)


class UserResponse(BaseModel):
    """User profile returned by the API."""
    id: str
    email: Optional[str] = None
    full_name: Optional[str] = None
    phone: Optional[str] = None
    avatar_url: Optional[str] = None
    user_name: Optional[str] = None
    role: Optional[str] = None
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True
