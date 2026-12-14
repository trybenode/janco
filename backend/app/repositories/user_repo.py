# JANCO FILE DOCUMENTATION
# Purpose: User / Profile Repository — asyncpg implementation.
# Why: It centralizes persistence access for backend workflows.
# Uses or links to: backend/app/db/pool.py.
# Imported or linked from: backend/app/routes/admin_routes.py, backend/app/routes/auth_routes.py, backend/app/services/auth_service.py, backend/app/services/notification_service.py.

"""
User / Profile Repository — asyncpg implementation.

All database CRUD for the ``profiles`` table.  No business logic —
that belongs in services.  Every function returns raw data dicts
or raises on failure.
"""

from __future__ import annotations

import uuid
import json
from typing import Any

from app.db.pool import get_pool

_PROFILE_UPDATE_COLUMNS = frozenset({
    "full_name", "phone", "avatar_url", "address", "landmark",
    "lat", "lng", "is_registered",
})


async def upsert_web_push_subscription(user_id: str, payload: Any) -> None:
    """Upsert one browser subscription scoped to its authenticated user."""
    data = payload.model_dump() if hasattr(payload, "model_dump") else payload
    pool = get_pool()
    async with pool.acquire() as conn:
        await conn.execute(
            """
            INSERT INTO web_push_subscriptions (user_id, endpoint, p256dh, auth, user_agent, active, last_seen_at)
            VALUES ($1, $2, $3, $4, $5, TRUE, NOW())
            ON CONFLICT (user_id, endpoint) DO UPDATE SET
                p256dh = EXCLUDED.p256dh,
                auth = EXCLUDED.auth,
                user_agent = EXCLUDED.user_agent,
                active = TRUE,
                last_seen_at = NOW()
            """,
            uuid.UUID(str(user_id)), data["endpoint"], data["keys"]["p256dh"],
            data["keys"]["auth"], data.get("user_agent"),
        )


async def delete_web_push_subscription(user_id: str, endpoint: str) -> None:
    pool = get_pool()
    async with pool.acquire() as conn:
        await conn.execute(
            "UPDATE web_push_subscriptions SET active = FALSE, last_seen_at = NOW() WHERE user_id = $1 AND endpoint = $2",
            uuid.UUID(str(user_id)), endpoint,
        )


async def get_active_web_push_subscriptions(user_id: str) -> list[dict]:
    pool = get_pool()
    async with pool.acquire() as conn:
        rows = await conn.fetch(
            "SELECT id, endpoint, p256dh, auth FROM web_push_subscriptions WHERE user_id = $1 AND active = TRUE",
            uuid.UUID(str(user_id)),
        )
    return [dict(row) for row in rows]


async def deactivate_web_push_subscription(subscription_id: str) -> None:
    pool = get_pool()
    async with pool.acquire() as conn:
        await conn.execute(
            "UPDATE web_push_subscriptions SET active = FALSE, last_seen_at = NOW() WHERE id = $1",
            uuid.UUID(str(subscription_id)),
        )


async def create_profile(user_id: str, data: dict[str, Any]) -> dict:
    """Insert a new profile row.

    Args:
        user_id: New user's UUID.
        data: Profile fields (email, full_name, role, password_hash, etc.).

    Returns:
        The created profile row as a dict.
    """
    pool = get_pool()
    cols = ["id"] + list(data.keys())
    vals: list[Any] = [uuid.UUID(str(user_id))] + list(data.values())
    placeholders = ", ".join(f"${i + 1}" for i in range(len(vals)))
    col_names = ", ".join(cols)
    async with pool.acquire() as conn:
        row = await conn.fetchrow(
            f"INSERT INTO profiles ({col_names}) VALUES ({placeholders}) RETURNING *",
            *vals,
        )
    return dict(row) if row else {}


async def get_profile(user_id: str) -> dict | None:
    """Fetch a single active profile by user ID.

    Deleted accounts are intentionally hidden from normal profile reads.
    """
    pool = get_pool()
    async with pool.acquire() as conn:
        row = await conn.fetchrow(
            # Never return the hash to callers — strip it here
            "SELECT id, email, full_name, phone, avatar_url, role, address, "
            "landmark, lat, lng, push_token, is_registered, created_at, deleted_at "
            "FROM profiles WHERE id = $1 AND deleted_at IS NULL AND is_active = TRUE",
            uuid.UUID(str(user_id)),
        )
    return dict(row) if row else None


async def get_recipients(audience: str) -> list[dict]:
    """Return broadcast recipients for an audience segment.

    Args:
        audience: 'all_customers' | 'all_janitors' | 'all_users'.

    Returns:
        List of {id, email, full_name, push_token} for active accounts only.
    """
    role_filter = {
        "all_customers": "AND role = 'customer'",
        "all_janitors": "AND role = 'janitor'",
        "all_users": "AND role IN ('customer','janitor')",
    }.get(audience)
    if role_filter is None:
        return []

    pool = get_pool()
    async with pool.acquire() as conn:
        rows = await conn.fetch(
            f"""
            SELECT id::text, email, full_name, push_token
            FROM profiles
            WHERE is_active = TRUE {role_filter}
            """
        )
    return [dict(r) for r in rows]


async def get_recipient(user_id: str) -> dict | None:
    """Return a single broadcast recipient by id (active accounts only)."""
    pool = get_pool()
    async with pool.acquire() as conn:
        row = await conn.fetchrow(
            "SELECT id::text, email, full_name, push_token "
            "FROM profiles WHERE id = $1 AND is_active = TRUE",
            uuid.UUID(str(user_id)),
        )
    return dict(row) if row else None


async def update_profile(user_id: str, data: dict[str, Any]) -> dict | None:
    """Update profile fields.

    Args:
        user_id: Primary key.
        data: Fields to update (only non-None keys should be passed).

    Returns:
        Updated profile dict or None if not found.
    """
    unknown = set(data) - _PROFILE_UPDATE_COLUMNS
    if unknown:
        raise ValueError("Unsupported profile fields.")
    if not data:
        return await get_profile(user_id)
    pool = get_pool()
    set_clauses = ", ".join(f"{k} = ${i + 2}" for i, k in enumerate(data.keys()))
    vals: list[Any] = [uuid.UUID(str(user_id))] + list(data.values())
    async with pool.acquire() as conn:
        row = await conn.fetchrow(
            f"UPDATE profiles SET {set_clauses} WHERE id = $1 AND deleted_at IS NULL RETURNING "
            "id, email, full_name, phone, avatar_url, role, address, "
            "landmark, lat, lng, push_token, is_registered, created_at",
            *vals,
        )
    return dict(row) if row else None


async def get_notification_preferences(user_id: str) -> dict:
    pool = get_pool()
    async with pool.acquire() as conn:
        row = await conn.fetchval("SELECT notification_preferences FROM profiles WHERE id = $1", uuid.UUID(str(user_id)))
    return dict(row or {"booking": True, "assignment": True, "status": True, "chat": True, "payment": True, "reminders": True})


async def update_notification_preferences(user_id: str, updates: dict[str, bool]) -> dict:
    current = await get_notification_preferences(user_id)
    current.update(updates)
    pool = get_pool()
    async with pool.acquire() as conn:
        value = await conn.fetchval("UPDATE profiles SET notification_preferences = $2::jsonb WHERE id = $1 RETURNING notification_preferences", uuid.UUID(str(user_id)), json.dumps(current))
    return dict(value or current)


async def anonymize_profile(user_id: str) -> bool:
    """Permanently remove direct identifiers from a user profile.

    This is the privacy-safe baseline for a standard account-deletion flow.
    It preserves the record key for auditability while removing personal data.
    """
    pool = get_pool()
    async with pool.acquire() as conn:
        result = await conn.execute(
            """
            UPDATE profiles
            SET email = $2,
                full_name = 'Deleted User',
                phone = NULL,
                avatar_url = NULL,
                address = NULL,
                landmark = NULL,
                lat = NULL,
                lng = NULL,
                push_token = NULL,
                is_registered = FALSE,
                password_hash = NULL,
                is_active = FALSE,
                deleted_at = COALESCE(deleted_at, NOW()),
                anonymized_at = COALESCE(anonymized_at, NOW())
            WHERE id = $1 AND deleted_at IS NULL
            """,
            uuid.UUID(str(user_id)),
            f"deleted+{user_id}@janco.app",
        )
    return bool(result)
