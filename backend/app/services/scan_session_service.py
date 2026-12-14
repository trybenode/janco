# JANCO FILE DOCUMENTATION
# Purpose: Local-first live scan orchestration with server verification of final frames.
# Why: It keeps business workflows separate from HTTP handlers.
# Uses or links to: backend/app/engines/room_scan_engine.py, backend/app/repositories/__init__.py, backend/app/repositories/scan_repo.py, backend/app/schema/scan_schema.py.
# Imported or linked from: backend/app/routes/room_scan_routes.py.

"""Local-first live scan orchestration with server verification of final frames."""

from __future__ import annotations

from datetime import datetime, timedelta, timezone

from fastapi import HTTPException

from app.engines.room_scan_engine import ClutterLevel, ScanResult, analyse_room_image, calculate_price_modifier, classify_clutter, classify_room_size
from app.repositories import scan_repo
from app.schema.scan_schema import RoomScanResponse, ScanSessionCreate, ScanSessionFinalize


def _response(result: ScanResult, *, scan_id: str | None = None, session_id: str | None = None, warnings: list[str] | None = None) -> RoomScanResponse:
    return RoomScanResponse(
        estimated_area=result.estimated_area,
        room_size=result.room_size.value,
        clutter_level=result.clutter_level.value,
        clutter_score=result.clutter_score,
        price_modifier=result.price_modifier,
        confidence=result.confidence,
        analysis_mode="live_sampled_verified",
        details=result.details,
        scan_id=scan_id,
        session_id=session_id,
        warnings=warnings or [],
    )


async def create_session(user_id: str, payload: ScanSessionCreate) -> dict:
    expires_at = datetime.now(timezone.utc) + timedelta(minutes=30)
    return await scan_repo.create_session(user_id, {
        "service_type": payload.service_type.value,
        "room_label": payload.room_label,
        "capture_mode": payload.capture_mode,
        "client": payload.client,
        "expires_at": expires_at,
    })


async def finalize_session(user_id: str, session_id: str, payload: ScanSessionFinalize) -> RoomScanResponse:
    session = await scan_repo.get_owned_session(session_id, user_id)
    if not session:
        raise HTTPException(status_code=404, detail="Scan session not found.")
    if session["status"] != "active":
        raise HTTPException(status_code=409, detail="This scan session is no longer active.")
    if session["expires_at"] <= datetime.now(timezone.utc):
        raise HTTPException(status_code=410, detail="This scan session expired. Start a new scan.")

    results = [analyse_room_image(frame.image_base64, frame.width, frame.height) for frame in payload.frames]
    area = sum(result.estimated_area for result in results) / len(results)
    clutter_score = sum(result.clutter_score for result in results) / len(results)
    modifier = sum(result.price_modifier for result in results) / len(results)
    confidence = sum(result.confidence for result in results) / len(results)
    representative = max(results, key=lambda result: result.confidence)
    if payload.manual_area_m2:
        area = round(max(1.0, min(payload.manual_area_m2, 2000.0)), 2)
    room_size = classify_room_size(area)
    clutter_level = classify_clutter(clutter_score)
    if payload.manual_clutter_level:
        clutter_level = ClutterLevel(payload.manual_clutter_level)
        modifier = calculate_price_modifier(room_size, clutter_level)
    else:
        modifier = calculate_price_modifier(room_size, clutter_level)
    warnings: list[str] = []
    if confidence < 0.6:
        warnings.append("Scan confidence is limited. Review the measured area before continuing.")
    if len(results) > 1 and max(result.estimated_area for result in results) - min(result.estimated_area for result in results) > 20:
        warnings.append("The final frames differ materially. Use the editable area if the room is irregular.")
    scan_id = await scan_repo.save_verified_scan(user_id, session_id, {
        "estimated_area": area,
        "room_size": room_size.value,
        "clutter_level": clutter_level.value,
        "clutter_score": clutter_score,
        "price_modifier": modifier,
        "confidence": confidence,
        "warnings": warnings,
    }, session["expires_at"])
    finalized = await scan_repo.finalize_session(session_id, user_id)
    if not finalized:
        raise HTTPException(status_code=409, detail="The scan session could not be finalized. Please retry.")
    representative = ScanResult(
        estimated_area=area,
        room_size=room_size,
        clutter_level=clutter_level,
        clutter_score=clutter_score,
        price_modifier=modifier,
        confidence=confidence,
        analysis_mode="live_sampled_verified",
        details=representative.details,
    )
    return _response(representative, scan_id=scan_id, session_id=session_id, warnings=warnings)


async def cancel_session(user_id: str, session_id: str) -> dict:
    session = await scan_repo.cancel_session(session_id, user_id)
    if not session:
        raise HTTPException(status_code=404, detail="Scan session not found.")
    return session
