# JANCO FILE DOCUMENTATION
# Purpose: Strict, shared input rules for the mobile and web API clients.
# Why: It centralizes safeguards used at API boundaries.
# Uses or links to: backend/app/catalog.py.
# Imported or linked from: backend/app/middleware/error_handler.py, backend/app/routes/admin_routes.py, backend/app/routes/auth_routes.py, backend/app/routes/booking_routes.py, backend/app/routes/chat_routes.py, backend/app/routes/janitor_routes.py, backend/app/routes/payment_routes.py, backend/app/routes/rating_routes.py; 13 more in docs/file-inventory.md.

"""Strict, shared input rules for the mobile and web API clients.

The API is the authority for all normalization and validation.  These helpers
intentionally deal in plain text only: JANCO does not accept user supplied
HTML or markup.
"""

from __future__ import annotations

import base64
import binascii
import re
import unicodedata
from datetime import date
from typing import Any
from urllib.parse import urlparse

from pydantic import ConfigDict
from pydantic import BaseModel

from app.catalog import EXTRA_DEFINITIONS, SERVICE_EXTRA_KEYS


class StrictModel(BaseModel):
    """Base model that rejects accidental or attacker-controlled fields."""

    model_config = ConfigDict(extra="forbid", validate_assignment=True, str_strip_whitespace=False)


_DISALLOWED_CONTROL_CHARS = {*(chr(i) for i in range(0, 32)), chr(127)} - {"\n", "\r", "\t"}
_EMAIL_RE = re.compile(r"^[^\s@<>]+@[^\s@<>]+\.[^\s@<>]{2,}$", re.ASCII)
_PHONE_RE = re.compile(r"^\+?[0-9 ()-]{7,20}$")
_IDEMPOTENCY_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._:-]{7,127}$")
_TIME_RE = re.compile(r"^(?:[01]\d|2[0-3]):[0-5]\d$")
_BASE64URL_RE = re.compile(r"^[A-Za-z0-9_-]{8,512}$")
_EXTRA_KEYS = frozenset(EXTRA_DEFINITIONS.keys())
_ALLOWED_INTERNAL_PATH = re.compile(r"^/(?:portal|book|payment/callback|services|pricing|janitor|login|support|offline)(?:[/?#].*)?$")


def normalize_plain_text(value: str, *, max_length: int, multiline: bool = False, allow_empty: bool = False) -> str:
    """Normalize a user string and reject invisible/control characters.

    NFKC makes visually equivalent Unicode sequences consistent. Newlines are
    retained only for fields such as chat and notes; all other whitespace is
    collapsed to a single space.
    """
    if not isinstance(value, str):
        raise ValueError("Expected plain text.")
    value = unicodedata.normalize("NFKC", value).replace("\x00", "")
    if any(char in _DISALLOWED_CONTROL_CHARS for char in value):
        raise ValueError("Text contains unsupported control characters.")
    value = value.replace("\r\n", "\n").replace("\r", "\n").strip()
    if multiline:
        value = "\n".join(" ".join(line.split()) for line in value.split("\n"))
        value = re.sub(r"\n{3,}", "\n\n", value)
    else:
        value = " ".join(value.split())
    if not value and not allow_empty:
        raise ValueError("Value cannot be empty.")
    if len(value) > max_length:
        raise ValueError(f"Value must be {max_length} characters or fewer.")
    return value


def normalize_optional_text(value: str | None, *, max_length: int, multiline: bool = False) -> str | None:
    if value is None:
        return None
    return normalize_plain_text(value, max_length=max_length, multiline=multiline, allow_empty=True) or None


def validate_email(value: str) -> str:
    value = normalize_plain_text(value, max_length=254).lower()
    if not _EMAIL_RE.fullmatch(value):
        raise ValueError("Enter a valid email address.")
    return value


def validate_phone(value: str) -> str:
    value = normalize_plain_text(value, max_length=20)
    if not _PHONE_RE.fullmatch(value):
        raise ValueError("Enter a valid phone number.")
    return value


def validate_idempotency_key(value: str | None) -> str | None:
    if value is None:
        return None
    value = normalize_plain_text(value, max_length=128)
    if not _IDEMPOTENCY_RE.fullmatch(value):
        raise ValueError("Invalid idempotency key.")
    return value


def validate_time(value: str | None) -> str | None:
    if value is None:
        return None
    value = normalize_plain_text(value, max_length=5)
    if not _TIME_RE.fullmatch(value):
        raise ValueError("Time must use HH:MM format.")
    return value


def validate_iso_date(value: str | None) -> str | None:
    if value is None:
        return None
    value = normalize_plain_text(value, max_length=10)
    try:
        parsed = date.fromisoformat(value)
    except ValueError as exc:
        raise ValueError("Date must use YYYY-MM-DD format.") from exc
    if parsed < date.today():
        raise ValueError("Date cannot be in the past.")
    return parsed.isoformat()


def validate_extras(value: dict[str, Any] | None) -> dict[str, bool] | None:
    if value is None:
        return None
    if not isinstance(value, dict) or any(key not in _EXTRA_KEYS for key in value):
        raise ValueError("One or more extras are not available for this service.")
    if any(not isinstance(enabled, bool) for enabled in value.values()):
        raise ValueError("Extras must be boolean selections.")
    return dict(value)


def validate_extras_for_service(service_type: str, value: dict[str, Any] | None) -> dict[str, bool] | None:
    """Validate canonical extra keys and reject extras for another service."""
    normalized = validate_extras(value)
    if normalized is None:
        return None
    allowed = set(SERVICE_EXTRA_KEYS.get(str(service_type), ()))
    if any(key not in allowed for key in normalized):
        raise ValueError("One or more extras are not available for this service.")
    return normalized


def validate_base64_image(value: str, *, max_decoded_bytes: int = 5 * 1024 * 1024) -> str:
    if value.startswith("data:"):
        prefix, separator, payload = value.partition(",")
        if not separator or ";base64" not in prefix.lower():
            raise ValueError("Image must be base64 encoded.")
        value = payload
    value = "".join(value.split())
    if len(value) < 100 or len(value) > max_decoded_bytes * 2:
        raise ValueError("Image payload is outside the supported size range.")
    try:
        decoded = base64.b64decode(value, validate=True)
    except (binascii.Error, ValueError) as exc:
        raise ValueError("Image payload is not valid base64.") from exc
    if len(decoded) > max_decoded_bytes:
        raise ValueError("Image payload is too large.")
    if not (decoded.startswith(b"\xff\xd8\xff") or decoded.startswith(b"\x89PNG\r\n\x1a\n")):
        raise ValueError("Only JPEG and PNG images are supported.")
    return value


def validate_https_url(value: str, *, max_length: int = 2048) -> str:
    value = normalize_plain_text(value, max_length=max_length)
    parsed = urlparse(value)
    if parsed.scheme != "https" or not parsed.netloc or parsed.username or parsed.password:
        raise ValueError("URL must use HTTPS without embedded credentials.")
    return value


def validate_https_or_relative_url(value: str, *, max_length: int = 2048) -> str:
    value = normalize_plain_text(value, max_length=max_length)
    if value.startswith("/") and not value.startswith("//") and not re.search(r"[\u0000-\u001f\u007f]", value):
        return value
    return validate_https_url(value, max_length=max_length)


def validate_callback_url(value: str | None, *, allowed_origins: set[str] | None = None) -> str | None:
    if value is None:
        return None
    value = normalize_plain_text(value, max_length=2048)
    parsed = urlparse(value)
    if parsed.scheme == "https" and parsed.netloc and not parsed.username and not parsed.password:
        host = (parsed.hostname or "").lower()
        if host == "checkout.paystack.com" or host == "paystack.com" or host.endswith(".paystack.com"):
            return value
        if allowed_origins and f"{parsed.scheme}://{parsed.netloc}" in allowed_origins:
            return value
        # The callback normally belongs to the configured web origin. The
        # route layer applies the deployment-specific allowlist as well.
    if parsed.scheme == "http" and parsed.hostname in {"localhost", "127.0.0.1"} and not parsed.username and not parsed.password:
        return value
    if parsed.scheme == "" and value.startswith("/") and not value.startswith("//") and _ALLOWED_INTERNAL_PATH.fullmatch(value):
        return value
    raise ValueError("Callback URL is not allowed.")


def validate_push_endpoint(value: str) -> str:
    return validate_https_url(value, max_length=2048)


def validate_base64url_key(value: str) -> str:
    value = normalize_plain_text(value, max_length=512)
    if not _BASE64URL_RE.fullmatch(value):
        raise ValueError("Invalid push subscription key.")
    return value


def safe_internal_path(value: Any) -> str:
    """Return an approved internal notification path, or the portal home."""
    if not isinstance(value, str) or "\x00" in value:
        return "/portal"
    value = value.strip()
    if _ALLOWED_INTERNAL_PATH.fullmatch(value):
        return value
    return "/portal"


def safe_validation_errors(errors: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Keep validation responses useful without echoing submitted secrets."""
    safe: list[dict[str, Any]] = []
    for error in errors[:50]:
        location = [str(part) for part in error.get("loc", []) if part != "body"]
        item = {"loc": location, "type": str(error.get("type", "value_error")), "message": str(error.get("msg", "Invalid value."))[:240]}
        safe.append(item)
    return safe
