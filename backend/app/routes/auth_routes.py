# JANCO FILE DOCUMENTATION
# Purpose: Authentication Routes.
# Why: It exposes server capabilities through the HTTP API.
# Uses or links to: backend/app/config.py, backend/app/middleware/auth.py, backend/app/repositories/__init__.py, backend/app/repositories/user_repo.py, backend/app/schema/user_schema.py, backend/app/security/input.py, backend/app/services/__init__.py, backend/app/services/auth_service.py; 1 more in docs/file-inventory.md.
# Imported or linked from: backend/app/main.py.
# API clients: frontend/api/authApi.js, web/lib/api.ts.

"""
Authentication Routes.

Thin HTTP adapter over auth_service.  No Supabase — all auth is handled
by our own JWT + bcrypt stack.

Endpoints:
    POST   /v1/auth/signup          — create account
    POST   /v1/auth/login           — email/password sign-in
    POST   /v1/auth/refresh         — exchange refresh token for new tokens
    GET    /v1/auth/me              — current user profile  (protected)
    PATCH  /v1/auth/profile         — update profile fields (protected)
    POST   /v1/auth/push-token      — register Expo push token (protected)
    POST   /v1/auth/update-password — change password        (protected)
    POST   /v1/auth/logout          — invalidate all sessions (protected)
"""

from __future__ import annotations

import secrets

from fastapi import APIRouter, Body, Depends, HTTPException, Query, Request, Response

from app.config import settings
from app.middleware.auth import get_current_user
from app.repositories import user_repo
from app.schema.user_schema import (
    DeleteAccountRequest,
    PasswordResetConfirm,
    PasswordResetRequest,
    PasswordUpdate,
    ProfileUpdate,
    PushTokenRequest,
    RefreshTokenRequest,
    NotificationPreferencesUpdate,
    UserCreate,
    UserLogin,
    WebPushSubscriptionRequest,
)
from app.services import auth_service, notification_service

router = APIRouter(prefix="/auth", tags=["Auth"])


def _set_web_session_cookies(response: Response, refresh_token: str) -> None:
    secure = settings.WEB_AUTH_COOKIE_SECURE or settings.APP_ENV in {"staging", "production"}
    max_age = settings.REFRESH_TOKEN_EXPIRE_DAYS * 24 * 60 * 60
    response.set_cookie(
        settings.WEB_AUTH_COOKIE_NAME,
        refresh_token,
        max_age=max_age,
        httponly=True,
        secure=secure,
        samesite=settings.WEB_AUTH_COOKIE_SAMESITE,
        path="/",
    )
    response.set_cookie(
        "janco_csrf",
        secrets.token_urlsafe(32),
        max_age=max_age,
        httponly=False,
        secure=secure,
        samesite=settings.WEB_AUTH_COOKIE_SAMESITE,
        path="/",
    )


def _clear_web_session_cookies(response: Response) -> None:
    response.delete_cookie(settings.WEB_AUTH_COOKIE_NAME, path="/")
    response.delete_cookie("janco_csrf", path="/")


# ---------------------------------------------------------------------------
# Public endpoints (no JWT required)
# ---------------------------------------------------------------------------

@router.post("/signup")
async def signup(payload: UserCreate, response: Response):
    result = await auth_service.signup(
        payload.email, payload.password, payload.full_name,
        accepted_terms=payload.accepted_terms,
    )
    _set_web_session_cookies(response, result["refresh_token"])
    return result


@router.post("/login")
async def login(payload: UserLogin, response: Response):
    result = await auth_service.login(payload.email, payload.password)
    _set_web_session_cookies(response, result["refresh_token"])
    return result


@router.post("/reset-password")
async def request_password_reset(payload: PasswordResetRequest):
    """Send a password reset email (or return token in beta).

    Always returns 200 to prevent email enumeration.
    """
    return await auth_service.request_password_reset(payload.email)


@router.post("/reset-password/confirm")
async def confirm_password_reset(payload: PasswordResetConfirm):
    """Verify reset token and set new password."""
    return await auth_service.confirm_password_reset(payload.token, payload.new_password)


@router.post("/refresh")
async def refresh_token(
    request: Request,
    response: Response,
    payload: RefreshTokenRequest | None = Body(None),
):
    """Exchange a refresh token for new access + refresh tokens.

    Body: ``{"refresh_token": "<token>"}``
    """
    raw_token = request.cookies.get(settings.WEB_AUTH_COOKIE_NAME) or (payload.refresh_token if payload else None)
    if not raw_token:
        raise HTTPException(status_code=401, detail="Refresh token is required.")
    result = await auth_service.refresh(raw_token)
    _set_web_session_cookies(response, result["refresh_token"])
    return result


# ---------------------------------------------------------------------------
# Protected endpoints (JWT required)
# ---------------------------------------------------------------------------

@router.get("/me")
async def get_me(user_id: str = Depends(get_current_user)):
    profile = await user_repo.get_profile(user_id)
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found.")
    return profile


@router.patch("/profile")
async def update_profile(
    payload: ProfileUpdate,
    user_id: str = Depends(get_current_user),
):
    update_data = payload.model_dump(exclude_none=True)
    if not update_data:
        raise HTTPException(status_code=400, detail="No fields to update.")
    result = await user_repo.update_profile(user_id, update_data)
    if not result:
        raise HTTPException(status_code=404, detail="Profile not found.")
    return {"message": "Profile updated.", "profile": result}


@router.post("/push-token")
async def register_push_token(
    payload: PushTokenRequest,
    user_id: str = Depends(get_current_user),
):
    return await notification_service.register_push_token(user_id, payload.push_token)


@router.get("/notification-preferences")
async def get_notification_preferences(user_id: str = Depends(get_current_user)):
    return await user_repo.get_notification_preferences(user_id)


@router.patch("/notification-preferences")
async def update_notification_preferences(
    payload: NotificationPreferencesUpdate,
    user_id: str = Depends(get_current_user),
):
    updates = payload.model_dump(exclude_none=True)
    if not updates:
        raise HTTPException(status_code=400, detail="No notification preferences to update.")
    return await user_repo.update_notification_preferences(user_id, updates)


@router.post("/update-password")
async def update_password(
    payload: PasswordUpdate,
    user_id: str = Depends(get_current_user),
):
    return await auth_service.update_password(user_id, payload.password)


@router.post("/logout")
async def logout(response: Response, user_id: str = Depends(get_current_user)):
    result = await auth_service.logout(user_id)
    _clear_web_session_cookies(response)
    return result


@router.post("/web-push-subscriptions")
async def register_web_push_subscription(
    payload: WebPushSubscriptionRequest,
    user_id: str = Depends(get_current_user),
):
    await user_repo.upsert_web_push_subscription(user_id, payload)
    return {"message": "Browser push subscription registered."}


@router.delete("/web-push-subscriptions")
async def delete_web_push_subscription(
    endpoint: str = Query(..., min_length=12, max_length=2048),
    user_id: str = Depends(get_current_user),
):
    from app.security.input import validate_push_endpoint
    await user_repo.delete_web_push_subscription(user_id, validate_push_endpoint(endpoint))
    return {"message": "Browser push subscription removed."}


@router.delete("/account")
@router.post("/delete-account")
async def delete_account(
    payload: DeleteAccountRequest,
    user_id: str = Depends(get_current_user),
):
    """Delete the authenticated account after password confirmation.

    The account is soft-deleted immediately, direct identifiers are anonymized,
    and all active sessions are invalidated to satisfy data-subject deletion
    requests while preserving minimum legal records.
    """
    return await auth_service.delete_account(user_id, payload.password)
