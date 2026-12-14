# JANCO FILE DOCUMENTATION
# Purpose: JANCO Backend Configuration.
# Why: It groups this functionality for reuse or execution within the project.
# Uses or links to: None identified by static analysis; framework, runtime, or external consumers may exist.
# Imported or linked from: backend/app/db/pool.py, backend/app/main.py, backend/app/middleware/rate_limiter.py, backend/app/repositories/token_repo.py, backend/app/routes/auth_routes.py, backend/app/routes/legal_routes.py, backend/app/routes/payment_routes.py, backend/app/routes/verification_routes.py; 9 more in docs/file-inventory.md.

"""
JANCO Backend Configuration.

Loads all environment variables on import and validates that required
values are present.  If any required var is missing the app crashes
on startup with a clear error — fail fast, not at request time.

Usage::

    from app.config import settings
    db_url = settings.DATABASE_URL
"""

import os
from dotenv import load_dotenv

load_dotenv()


class _Settings:
    """Simple settings container. Validates required vars on init."""

    def __init__(self):
        # Database
        self.DATABASE_URL: str = self._require("DATABASE_URL")

        # JWT — HS256 with a strong random secret (≥32 bytes).
        # Generate: python -c "import secrets; print(secrets.token_hex(32))"
        self.JWT_SECRET: str = self._require("JWT_SECRET")
        self.JWT_ALGORITHM: str = os.getenv("JWT_ALGORITHM", "HS256")
        self.ACCESS_TOKEN_EXPIRE_MINUTES: int = int(
            os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "15")
        )
        self.REFRESH_TOKEN_EXPIRE_DAYS: int = int(
            os.getenv("REFRESH_TOKEN_EXPIRE_DAYS", "7")
        )

        # Environment ("development" | "staging" | "production")
        self.APP_ENV: str = os.getenv("APP_ENV", "development")

        # CORS (comma-separated origins)
        raw_origins = os.getenv(
            "CORS_ORIGINS",
            "http://localhost:8081,http://localhost:19006,exp://localhost:8081,https://janco-seven.vercel.app,https://janco.vercel.app",
        )
        self.CORS_ORIGINS: list[str] = [o.strip() for o in raw_origins.split(",")]

        # Rate-limit defaults (requests per minute)
        self.RATE_LIMIT_GENERAL: int = int(os.getenv("RATE_LIMIT_GENERAL", "100"))
        self.RATE_LIMIT_AUTH: int = int(os.getenv("RATE_LIMIT_AUTH", "5"))
        self.RATE_LIMIT_QUOTE: int = int(os.getenv("RATE_LIMIT_QUOTE", "30"))
        self.RATE_LIMIT_BOOKING: int = int(os.getenv("RATE_LIMIT_BOOKING", "20"))
        self.RATE_LIMIT_PAYMENT: int = int(os.getenv("RATE_LIMIT_PAYMENT", "15"))
        self.RATE_LIMIT_CHAT: int = int(os.getenv("RATE_LIMIT_CHAT", "60"))
        self.RATE_LIMIT_VERIFICATION: int = int(os.getenv("RATE_LIMIT_VERIFICATION", "10"))
        self.RATE_LIMIT_PUSH: int = int(os.getenv("RATE_LIMIT_PUSH", "20"))
        self.RATE_LIMIT_WAITLIST: int = int(os.getenv("RATE_LIMIT_WAITLIST", "10"))

        # Payment (Paystack)
        self.PAYSTACK_SECRET_KEY: str = os.getenv("PAYSTACK_SECRET_KEY", "")
        self.PAYSTACK_WEBHOOK_SECRET: str = os.getenv("PAYSTACK_WEBHOOK_SECRET", "")

        # Browser session / push security.  The PWA uses the HttpOnly refresh
        # cookie; Expo continues to receive the JSON token response.
        self.WEB_AUTH_COOKIE_NAME: str = os.getenv("WEB_AUTH_COOKIE_NAME", "janco_refresh")
        raw_same_site = os.getenv("WEB_AUTH_COOKIE_SAMESITE", "lax").strip().lower()
        self.WEB_AUTH_COOKIE_SAMESITE: str = (
            raw_same_site if raw_same_site in {"lax", "strict", "none"} else "lax"
        )
        self.WEB_AUTH_COOKIE_SECURE: bool = os.getenv("WEB_AUTH_COOKIE_SECURE", "false").lower() == "true"
        self.WEB_PUSH_VAPID_PRIVATE_KEY: str = os.getenv("WEB_PUSH_VAPID_PRIVATE_KEY", "")
        self.WEB_PUSH_VAPID_PUBLIC_KEY: str = os.getenv("WEB_PUSH_VAPID_PUBLIC_KEY", "")
        self.WEB_PUSH_VAPID_SUBJECT: str = os.getenv("WEB_PUSH_VAPID_SUBJECT", "mailto:support@janco.app")
        self.DOJAH_WEBHOOK_SECRET: str = os.getenv("DOJAH_WEBHOOK_SECRET", "")

        # Address resolution and server-side transport pricing.
        self.GEOCODING_PROVIDER: str = os.getenv("GEOCODING_PROVIDER", "google").lower()
        self.GEOCODING_API_KEY: str = os.getenv("GEOCODING_API_KEY", "")
        self.GEOCODING_COUNTRY: str = os.getenv("GEOCODING_COUNTRY", "NG")
        self.GEOCODING_TIMEOUT_SECONDS: float = float(os.getenv("GEOCODING_TIMEOUT_SECONDS", "8"))
        self.SERVICE_ORIGIN_LAT: float | None = self._optional_float("SERVICE_ORIGIN_LAT")
        self.SERVICE_ORIGIN_LNG: float | None = self._optional_float("SERVICE_ORIGIN_LNG")

        # Email (Resend)
        self.RESEND_API_KEY: str = os.getenv("RESEND_API_KEY", "")
        self.FROM_EMAIL: str = os.getenv("FROM_EMAIL", "noreply@janco.app")

        # SMS (Termii) — janitor alerts & reminders. Mocked (logged) when no key.
        self.TERMII_API_KEY: str = os.getenv("TERMII_API_KEY", "")
        self.TERMII_SENDER_ID: str = os.getenv("TERMII_SENDER_ID", "JANCO")
        self.SMS_MOCK: bool = os.getenv("SMS_MOCK", "true").lower() == "true"

        # Scheduled reminders (in-process loop)
        self.REMINDERS_ENABLED: bool = os.getenv("REMINDERS_ENABLED", "true").lower() == "true"
        self.REMINDER_POLL_MINUTES: int = int(os.getenv("REMINDER_POLL_MINUTES", "10"))
        self.REMINDER_MORNING_HOUR: int = int(os.getenv("REMINDER_MORNING_HOUR", "7"))
        self.REMINDER_SOON_HOURS: int = int(os.getenv("REMINDER_SOON_HOURS", "3"))
        # App timezone offset from UTC in hours (Nigeria / WAT = +1)
        self.APP_TZ_OFFSET_HOURS: int = int(os.getenv("APP_TZ_OFFSET_HOURS", "1"))

        # Error monitoring
        self.SENTRY_DSN: str = os.getenv("SENTRY_DSN", "")

        # Redis (optional — enables rate limiter, pricing cache, pub/sub)
        self.REDIS_URL: str = os.getenv("REDIS_URL", "")

        # Legal docs — bump when Terms/Privacy content materially changes.
        # The active version is stored against each signup (profiles.terms_version).
        self.LEGAL_VERSION: str = os.getenv("LEGAL_VERSION", "1.0")

    @staticmethod
    def _require(name: str) -> str:
        """Return env var value or raise with a helpful message."""
        value = os.getenv(name)
        if not value:
            raise RuntimeError(
                f"Missing required environment variable: {name}. "
                f"Add it to backend/.env and restart."
            )
        return value

    @staticmethod
    def _optional_float(name: str) -> float | None:
        value = os.getenv(name, "").strip()
        if not value:
            return None
        try:
            return float(value)
        except ValueError as exc:
            raise RuntimeError(f"{name} must be a number when configured.") from exc


settings = _Settings()
