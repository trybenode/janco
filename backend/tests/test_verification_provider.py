# JANCO FILE DOCUMENTATION
# Purpose: Provider checks must pass both liveness and identity match.
# Why: It protects backend behavior against regressions.
# Uses or links to: backend/app/services/__init__.py, backend/app/services/verification_service.py.
# Imported or linked from: None identified by static analysis; framework, runtime, or external consumers may exist.
# Entry point: Discovered by pytest.

"""Provider checks must pass both liveness and identity match."""
from unittest.mock import AsyncMock

import pytest
from fastapi import HTTPException

from app.services import verification_service as service


@pytest.mark.asyncio
async def test_provider_requires_both_checks(monkeypatch):
    monkeypatch.setattr(service, "_get_verification_record", AsyncMock(return_value=None))
    monkeypatch.setattr(service, "_mock_allowed", lambda: False)
    request = AsyncMock(side_effect=[{"entity": {"liveness": {"liveness_check": True}}}, {"entity": {"selfie_verification": {"match": True}}}])
    monkeypatch.setattr(service, "_dojah_request", request)
    save = AsyncMock()
    mark = AsyncMock(return_value={"status": "verified"})
    monkeypatch.setattr(service, "_upsert_verification_record", save)
    monkeypatch.setattr(service, "_mark_verified", mark)
    result = await service.verify_identity_and_selfie("user", "nin", "12345678901", "image")
    assert result["status"] == "verified"
    assert request.await_args_list[0].args[1] == "/api/v1/ml/liveness"
    assert request.await_args_list[1].args[1] == "/api/v1/kyc/nin/verify"
    assert "12345678901" not in str(save.await_args)
    assert "image" not in str(save.await_args)


@pytest.mark.asyncio
async def test_failed_liveness_never_marks_verified(monkeypatch):
    monkeypatch.setattr(service, "_get_verification_record", AsyncMock(return_value=None))
    monkeypatch.setattr(service, "_mock_allowed", lambda: False)
    request = AsyncMock(return_value={"entity": {"liveness": {"liveness_check": False}}})
    mark = AsyncMock()
    monkeypatch.setattr(service, "_dojah_request", request)
    monkeypatch.setattr(service, "_upsert_verification_record", AsyncMock())
    monkeypatch.setattr(service, "_mark_verified", mark)
    with pytest.raises(HTTPException) as caught:
        await service.verify_identity_and_selfie("user", "bvn", "12345678901", "image")
    assert caught.value.status_code == 400
    assert request.await_count == 1
    mark.assert_not_awaited()


@pytest.mark.asyncio
async def test_mock_provider_never_verifies_pwa(monkeypatch):
    monkeypatch.setattr(service, "_get_verification_record", AsyncMock(return_value=None))
    monkeypatch.setattr(service, "_mock_allowed", lambda: True)
    with pytest.raises(HTTPException) as caught:
        await service.verify_identity_and_selfie("user", "nin", "12345678901", "image")
    assert caught.value.status_code == 503


@pytest.mark.asyncio
async def test_matching_failure_does_not_verify(monkeypatch):
    monkeypatch.setattr(service, "_get_verification_record", AsyncMock(return_value=None))
    monkeypatch.setattr(service, "_mock_allowed", lambda: False)
    monkeypatch.setattr(service, "_dojah_request", AsyncMock(side_effect=[{"entity": {"liveness": {"liveness_check": True}}}, {"entity": {"selfie_verification": {"match": False}}}]))
    save = AsyncMock()
    mark = AsyncMock()
    monkeypatch.setattr(service, "_upsert_verification_record", save)
    monkeypatch.setattr(service, "_mark_verified", mark)
    with pytest.raises(HTTPException):
        await service.verify_identity_and_selfie("user", "nin", "12345678901", "image")
    assert save.await_args.args[1]["retry_count"] == 1
    mark.assert_not_awaited()


@pytest.mark.asyncio
async def test_provider_failure_does_not_count_as_a_failed_attempt(monkeypatch):
    monkeypatch.setattr(service, "_get_verification_record", AsyncMock(return_value=None))
    monkeypatch.setattr(service, "_mock_allowed", lambda: False)
    monkeypatch.setattr(service, "_dojah_request", AsyncMock(side_effect=HTTPException(status_code=502)))
    save = AsyncMock()
    monkeypatch.setattr(service, "_upsert_verification_record", save)
    with pytest.raises(HTTPException) as caught:
        await service.verify_identity_and_selfie("user", "nin", "12345678901", "image")
    assert caught.value.status_code == 502
    save.assert_not_awaited()


def test_production_rejects_mock(monkeypatch):
    monkeypatch.setattr(service.settings, "APP_ENV", "production")
    monkeypatch.setattr(service, "USE_MOCK", True)
    with pytest.raises(HTTPException) as caught:
        service._mock_allowed()
    assert caught.value.status_code == 503
