# JANCO FILE DOCUMENTATION
# Purpose: Global Error Handler Middleware.
# Why: It applies shared behavior to incoming requests.
# Uses or links to: backend/app/security/input.py.
# Imported or linked from: backend/app/main.py.

"""
Global Error Handler Middleware.

Catches all unhandled exceptions and returns a standardised JSON
error response so the frontend always receives a predictable shape:

    {
        "error": {
            "code": "INTERNAL_ERROR",
            "message": "Something went wrong.",
            "details": {}
        }
    }

Stack traces are logged server-side but NEVER sent to the client
(prevents information leakage in production).

Usage::

    from app.middleware.error_handler import register_error_handlers
    register_error_handlers(app)
"""

import logging
from datetime import datetime, timezone

from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.security.input import safe_validation_errors

logger = logging.getLogger("janco")


def _error_response(status: int, code: str, message: str, details=None, request_id: str | None = None):
    """Build standardised error JSON response.

    Args:
        status: HTTP status code.
        code: Machine-readable error code (e.g. VALIDATION_ERROR).
        message: Human-readable explanation.
        details: Optional dict with extra context.

    Returns:
        JSONResponse with the error payload.
    """
    return JSONResponse(
        status_code=status,
        content={
            "error": {
                "code": code,
                "message": message,
                "details": details or {},
                "request_id": request_id,
                "timestamp": datetime.now(timezone.utc).isoformat(),
            }
        },
    )


def register_error_handlers(app: FastAPI) -> None:
    """Attach global exception handlers to the FastAPI app.

    Args:
        app: The FastAPI application instance.
    """

    @app.exception_handler(HTTPException)
    async def http_exception_handler(req: Request, exc: HTTPException):
        detail = exc.detail if isinstance(exc.detail, str) else "The request could not be completed."
        response = _error_response(
            status=exc.status_code,
            code="HTTP_ERROR",
            message=detail[:240],
            request_id=getattr(req.state, "request_id", None),
        )
        if getattr(req.state, "request_id", None):
            response.headers["X-Request-ID"] = req.state.request_id
        return response

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(req: Request, exc: RequestValidationError):
        response = _error_response(
            status=422,
            code="VALIDATION_ERROR",
            message="Request validation failed.",
            details={"errors": safe_validation_errors(exc.errors())},
            request_id=getattr(req.state, "request_id", None),
        )
        if getattr(req.state, "request_id", None):
            response.headers["X-Request-ID"] = req.state.request_id
        return response

    @app.exception_handler(Exception)
    async def generic_exception_handler(req: Request, exc: Exception):
        # Keep request data and exception messages out of normal production
        # logs: provider/database errors can include submitted secrets or
        # sensitive values. Detailed traceback remains available at DEBUG for
        # local diagnosis and should be captured by the error-monitoring SDK.
        logger.error(
            "Unhandled exception request_id=%s method=%s path=%s type=%s",
            getattr(req.state, "request_id", None),
            req.method,
            req.url.path,
            type(exc).__name__,
        )
        logger.debug("Unhandled exception details", exc_info=exc)
        # Return safe response to client — no stack trace
        response = _error_response(
            status=500,
            code="INTERNAL_ERROR",
            message="An unexpected error occurred. Please try again.",
            request_id=getattr(req.state, "request_id", None),
        )
        if getattr(req.state, "request_id", None):
            response.headers["X-Request-ID"] = req.state.request_id
        return response
