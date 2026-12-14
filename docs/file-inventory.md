# JANCO file inventory

This inventory documents maintainable workspace files, their purpose, and verified direct local dependencies. Static analysis can miss dynamic imports, API consumers, asset references, and framework discovery; absence from a list is not proof that a file is unused.

## Maintenance

- Update the header and this inventory when a file changes purpose, gains a direct dependency, or acquires a new direct consumer.
- Verify importers and route/framework entry points in source before listing them. Do not infer consumers from names alone.
- Keep shebangs, Python module docstrings, Next.js directives, license notices, and lint directives intact.
- JSON, lockfiles, existing Markdown, and binary assets are documented here without modifying their formats. Do not record secrets or private environment values.
- Installed dependencies, virtual environments, build artifacts, caches, generated Next.js declarations, operating-system metadata, and private environment files are excluded.

## Files

### `.github/workflows/build-and-push-backend.yml`

Defines the build and push backend GitHub Actions workflow for repository automation.

- **Why:** It defines how this part of the project is built, run, or deployed.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified. GitHub Actions discovers this workflow by convention.
- **Documentation:** Source header and inventory.

### `.github/workflows/ci.yml`

Defines the ci GitHub Actions workflow for repository automation.

- **Why:** It defines how this part of the project is built, run, or deployed.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified. GitHub Actions discovers this workflow by convention.
- **Documentation:** Source header and inventory.

### `.gitignore`

Defines files excluded from Git tracking for this directory.

- **Why:** It keeps local or generated files out of the corresponding workspace operation.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `API_REFERENCE.md`

Documents api reference.

- **Why:** It provides written context for people working with the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `CHECKLIST.md`

Documents checklist.

- **Why:** It provides written context for people working with the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `COMPLETION_REPORT.md`

Documents completion report.

- **Why:** It provides written context for people working with the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `JANCO_Brand_Guide.pdf`

Workspace resource for janco brand guide.

- **Why:** It provides a document resource preserved in its original format.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `JANCO_PRD.md`

Documents janco prd.

- **Why:** It provides written context for people working with the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `PRICING_BOOKING_FIX.md`

Documents pricing booking fix.

- **Why:** It provides written context for people working with the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `QUICK_GUIDE.md`

Documents quick guide.

- **Why:** It provides written context for people working with the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `README.md`

Documents readme.

- **Why:** It provides written context for people working with the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `RENDER_BLUEPRINT.md`

Documents render blueprint.

- **Why:** It provides written context for people working with the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `Trybenode_Tech_Agency_Invoice_Template.docx`

Workspace resource for trybenode tech agency invoice template.

- **Why:** It provides a document resource preserved in its original format.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `backend/.dockerignore`

Defines files excluded from Docker build context for this directory.

- **Why:** It keeps local or generated files out of the corresponding workspace operation.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `backend/.env.example`

Documents configuration keys for the backend environment.

- **Why:** It shows which settings are needed without distributing private credentials.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `backend/.env.production.template`

Documents configuration keys for the backend environment.

- **Why:** It shows which settings are needed without distributing private credentials.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `backend/.gitignore`

Defines files excluded from Git tracking for this directory.

- **Why:** It keeps local or generated files out of the corresponding workspace operation.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `backend/Dockerfile`

Defines the backend container build and runtime image.

- **Why:** It defines how this part of the project is built, run, or deployed.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `backend/Todo`

Workspace resource for todo.

- **Why:** It records configuration used by the workspace.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `backend/app/api/_init_.py`

Contains no executable code; the file’s intended use is not documented.

- **Why:** Its intended use is not documented in the existing source.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `backend/app/api/area_ai.py`

Contains no executable code; the file’s intended use is not documented.

- **Why:** Its intended use is not documented in the existing source.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `backend/app/api/matchmaker.py`

Contains no executable code; the file’s intended use is not documented.

- **Why:** Its intended use is not documented in the existing source.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `backend/app/auth.py`

Contains no executable code; the file’s intended use is not documented.

- **Why:** Its intended use is not documented in the existing source.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `backend/app/catalog.py`

Defines the backend service catalog and canonical extra definitions.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `backend/app/engines/pricing_engine.py`, `backend/app/routes/service_routes.py`, `backend/app/security/input.py`
- **Documentation:** Source header and inventory.

### `backend/app/config.py`

JANCO Backend Configuration.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `backend/app/db/pool.py`, `backend/app/main.py`, `backend/app/middleware/rate_limiter.py`, `backend/app/repositories/token_repo.py`, `backend/app/routes/auth_routes.py`, `backend/app/routes/legal_routes.py`, `backend/app/routes/payment_routes.py`, `backend/app/routes/verification_routes.py`, `backend/app/services/auth_service.py`, `backend/app/services/email_service.py`, `backend/app/services/location_service.py`, `backend/app/services/notification_service.py`, `backend/app/services/payment_service.py`, `backend/app/services/reminder_service.py`, `backend/app/services/sms_service.py`, `backend/app/services/verification_service.py`, `backend/app/utils/security.py`
- **Documentation:** Source header and inventory.

### `backend/app/db/migrations.py`

Defines and runs the startup schema and configuration migrations.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** `backend/app/db/pool.py`
- **Imported or linked from:** `backend/app/main.py`
- **Documentation:** Source header and inventory.

### `backend/app/db/pool.py`

Creates and shares the asynchronous PostgreSQL connection pool.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** `backend/app/config.py`
- **Imported or linked from:** `backend/app/db/migrations.py`, `backend/app/main.py`, `backend/app/repositories/janitor_repo.py`, `backend/app/repositories/job_repo.py`, `backend/app/repositories/message_repo.py`, `backend/app/repositories/recurring_repo.py`, `backend/app/repositories/scan_repo.py`, `backend/app/repositories/token_repo.py`, `backend/app/repositories/user_repo.py`, `backend/app/routes/admin_routes.py`, `backend/app/routes/booking_routes.py`, `backend/app/routes/payment_routes.py`, `backend/app/routes/rating_routes.py`, `backend/app/routes/service_routes.py`, `backend/app/routes/waitlist_routes.py`, `backend/app/services/auth_service.py`, `backend/app/services/booking_service.py`, `backend/app/services/janitor_service.py`, `backend/app/services/notification_service.py`, `backend/app/services/payment_service.py`, `backend/app/services/pricing_service.py`, `backend/app/services/reminder_service.py`, `backend/app/services/room_scan_service.py`, `backend/app/services/verification_service.py`
- **Documentation:** Source header and inventory.

### `backend/app/db/redis.py`

Redis client singleton.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `backend/app/main.py`, `backend/app/middleware/rate_limiter.py`, `backend/app/repositories/job_repo.py`, `backend/app/repositories/pricing_config.py`, `backend/app/routes/admin_routes.py`, `backend/app/routes/chat_routes.py`
- **Documentation:** Source header and inventory.

### `backend/app/db/supabase_client.py`

Provides supabase client database infrastructure for the JANCO backend.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `backend/app/engines/__init__.py`

Contains no executable code; the file’s intended use is not documented.

- **Why:** Its intended use is not documented in the existing source.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `backend/app/engines/dispatch_engine.py`

Dispatch Engine — Multi-Objective Worker Assignment.

- **Why:** It keeps domain calculations reusable and testable.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `backend/app/services/janitor_service.py`, `backend/tests/test_dispatch_engine.py`
- **Documentation:** Source header and inventory.

### `backend/app/engines/pricing_engine.py`

Calculates server-authoritative cleaning, laundry, scan, extras, and transport prices.

- **Why:** It keeps domain calculations reusable and testable.
- **Uses or links to:** `backend/app/catalog.py`, `backend/app/repositories/pricing_config.py`
- **Imported or linked from:** `backend/app/routes/janitor_routes.py`, `backend/app/routes/room_scan_routes.py`, `backend/app/schema/job_schema.py`, `backend/app/schema/scan_schema.py`, `backend/app/services/booking_service.py`, `backend/app/services/pricing_service.py`, `backend/app/services/room_scan_service.py`, `backend/tests/test_pricing_engine.py`
- **Documentation:** Source header and inventory.

### `backend/app/engines/room_scan_engine.py`

Room Scan Engine — Pure Computation Module.

- **Why:** It keeps domain calculations reusable and testable.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `backend/app/services/room_scan_service.py`, `backend/app/services/scan_session_service.py`, `backend/tests/test_room_scan_engine.py`
- **Documentation:** Source header and inventory.

### `backend/app/engines/trust.png`

Visual asset used for trust.

- **Why:** It keeps domain calculations reusable and testable.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `backend/app/engines/trust_engine.py`

Trust Engine — Pure Computation Module.

- **Why:** It keeps domain calculations reusable and testable.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `backend/app/routes/rating_routes.py`, `backend/app/services/verification_service.py`, `backend/tests/test_trust_engine.py`
- **Documentation:** Source header and inventory.

### `backend/app/legal/privacy_v1.md`

Documents privacy v1.

- **Why:** It provides written context for people working with the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `backend/app/routes/legal_routes.py`
- **Documentation:** Inventory only; file format or existing document is preserved.

### `backend/app/legal/terms_v1.md`

Documents terms v1.

- **Why:** It provides written context for people working with the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `backend/app/routes/legal_routes.py`
- **Documentation:** Inventory only; file format or existing document is preserved.

### `backend/app/main.py`

Creates the FastAPI application, registers routes and middleware, and manages startup and shutdown.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** `backend/app/config.py`, `backend/app/db/migrations.py`, `backend/app/db/pool.py`, `backend/app/db/redis.py`, `backend/app/middleware/error_handler.py`, `backend/app/middleware/logging_middleware.py`, `backend/app/middleware/rate_limiter.py`, `backend/app/repositories/message_repo.py`, `backend/app/routes/admin_routes.py`, `backend/app/routes/auth_routes.py`, `backend/app/routes/booking_routes.py`, `backend/app/routes/chat_routes.py`, `backend/app/routes/janitor_routes.py`, `backend/app/routes/legal_routes.py`, `backend/app/routes/location_routes.py`, `backend/app/routes/payment_routes.py`, `backend/app/routes/pricing_routes.py`, `backend/app/routes/rating_routes.py`, `backend/app/routes/recurring_routes.py`, `backend/app/routes/room_scan_routes.py`, `backend/app/routes/service_routes.py`, `backend/app/routes/verification_routes.py`, `backend/app/routes/waitlist_routes.py`, `backend/app/services/__init__.py`, `backend/app/services/reminder_service.py`
- **Imported or linked from:** None statically identified. FastAPI/ASGI application entry point (loaded by the server).
- **Documentation:** Source header and inventory.

### `backend/app/middleware.py`

Contains no executable code; the file’s intended use is not documented.

- **Why:** Its intended use is not documented in the existing source.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `backend/app/middleware/__init__.py`

Contains no executable code; the file’s intended use is not documented.

- **Why:** Its intended use is not documented in the existing source.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `backend/app/middleware/auth.py`

JWT Authentication Middleware.

- **Why:** It applies shared behavior to incoming requests.
- **Uses or links to:** `backend/app/utils/security.py`
- **Imported or linked from:** `backend/app/routes/admin_routes.py`, `backend/app/routes/auth_routes.py`, `backend/app/routes/booking_routes.py`, `backend/app/routes/chat_routes.py`, `backend/app/routes/janitor_routes.py`, `backend/app/routes/location_routes.py`, `backend/app/routes/payment_routes.py`, `backend/app/routes/pricing_routes.py`, `backend/app/routes/rating_routes.py`, `backend/app/routes/recurring_routes.py`, `backend/app/routes/room_scan_routes.py`, `backend/app/routes/verification_routes.py`, `backend/app/routes/waitlist_routes.py`
- **Documentation:** Source header and inventory.

### `backend/app/middleware/error_handler.py`

Global Error Handler Middleware.

- **Why:** It applies shared behavior to incoming requests.
- **Uses or links to:** `backend/app/security/input.py`
- **Imported or linked from:** `backend/app/main.py`
- **Documentation:** Source header and inventory.

### `backend/app/middleware/logging_middleware.py`

Structured Logging Middleware.

- **Why:** It applies shared behavior to incoming requests.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `backend/app/main.py`
- **Documentation:** Source header and inventory.

### `backend/app/middleware/rate_limiter.py`

Rate Limiter Middleware.

- **Why:** It applies shared behavior to incoming requests.
- **Uses or links to:** `backend/app/config.py`, `backend/app/db/redis.py`
- **Imported or linked from:** `backend/app/main.py`, `backend/tests/test_concurrency.py`
- **Documentation:** Source header and inventory.

### `backend/app/models/job_model.py`

Contains no executable code; the file’s intended use is not documented.

- **Why:** Its intended use is not documented in the existing source.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `backend/app/models/message_model.py`

Contains no executable code; the file’s intended use is not documented.

- **Why:** Its intended use is not documented in the existing source.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `backend/app/models/user_model.py`

Contains no executable code; the file’s intended use is not documented.

- **Why:** Its intended use is not documented in the existing source.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `backend/app/repositories/__init__.py`

Contains no executable code; the file’s intended use is not documented.

- **Why:** Its intended use is not documented in the existing source.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `backend/app/routes/admin_routes.py`, `backend/app/routes/auth_routes.py`, `backend/app/routes/booking_routes.py`, `backend/app/routes/chat_routes.py`, `backend/app/routes/payment_routes.py`, `backend/app/routes/rating_routes.py`, `backend/app/routes/recurring_routes.py`, `backend/app/routes/room_scan_routes.py`, `backend/app/routes/verification_routes.py`, `backend/app/services/auth_service.py`, `backend/app/services/booking_service.py`, `backend/app/services/janitor_service.py`, `backend/app/services/notification_service.py`, `backend/app/services/pricing_service.py`, `backend/app/services/recurring_service.py`, `backend/app/services/scan_session_service.py`, `backend/app/services/verification_service.py`, `backend/tests/test_job_repo.py`
- **Documentation:** Source header and inventory.

### `backend/app/repositories/janitor_repo.py`

Janitor Repository — asyncpg implementation.

- **Why:** It centralizes persistence access for backend workflows.
- **Uses or links to:** `backend/app/db/pool.py`
- **Imported or linked from:** `backend/app/routes/admin_routes.py`, `backend/app/routes/rating_routes.py`, `backend/app/routes/verification_routes.py`, `backend/app/services/booking_service.py`, `backend/app/services/janitor_service.py`, `backend/app/services/verification_service.py`
- **Documentation:** Source header and inventory.

### `backend/app/repositories/job_repo.py`

Job Repository — asyncpg implementation.

- **Why:** It centralizes persistence access for backend workflows.
- **Uses or links to:** `backend/app/db/pool.py`, `backend/app/db/redis.py`, `backend/app/schema/job_schema.py`
- **Imported or linked from:** `backend/app/routes/admin_routes.py`, `backend/app/routes/booking_routes.py`, `backend/app/routes/chat_routes.py`, `backend/app/routes/payment_routes.py`, `backend/app/routes/rating_routes.py`, `backend/app/services/booking_service.py`, `backend/app/services/recurring_service.py`, `backend/tests/test_concurrency.py`, `backend/tests/test_job_repo.py`
- **Documentation:** Source header and inventory.

### `backend/app/repositories/message_repo.py`

Stores and retrieves job messages and removes history after its retention period.

- **Why:** It centralizes persistence access for backend workflows.
- **Uses or links to:** `backend/app/db/pool.py`
- **Imported or linked from:** `backend/app/main.py`, `backend/app/routes/chat_routes.py`
- **Documentation:** Source header and inventory.

### `backend/app/repositories/pricing_config.py`

Pricing Config Repository.

- **Why:** It centralizes persistence access for backend workflows.
- **Uses or links to:** `backend/app/db/redis.py`
- **Imported or linked from:** `backend/app/engines/pricing_engine.py`, `backend/app/routes/admin_routes.py`, `backend/app/routes/service_routes.py`, `backend/app/services/booking_service.py`, `backend/app/services/janitor_service.py`, `backend/app/services/pricing_service.py`, `backend/tests/test_booking_transport.py`, `backend/tests/test_concurrency.py`, `backend/tests/test_pricing_engine.py`
- **Documentation:** Source header and inventory.

### `backend/app/repositories/recurring_repo.py`

Persistence for customer recurring booking series.

- **Why:** It centralizes persistence access for backend workflows.
- **Uses or links to:** `backend/app/db/pool.py`
- **Imported or linked from:** `backend/app/routes/recurring_routes.py`, `backend/app/services/recurring_service.py`
- **Documentation:** Source header and inventory.

### `backend/app/repositories/scan_repo.py`

Persistence helpers for short-lived live room-scan sessions.

- **Why:** It centralizes persistence access for backend workflows.
- **Uses or links to:** `backend/app/db/pool.py`
- **Imported or linked from:** `backend/app/routes/room_scan_routes.py`, `backend/app/services/booking_service.py`, `backend/app/services/pricing_service.py`, `backend/app/services/scan_session_service.py`
- **Documentation:** Source header and inventory.

### `backend/app/repositories/token_repo.py`

Refresh Token Repository.

- **Why:** It centralizes persistence access for backend workflows.
- **Uses or links to:** `backend/app/config.py`, `backend/app/db/pool.py`, `backend/app/utils/security.py`
- **Imported or linked from:** `backend/app/services/auth_service.py`, `backend/tests/test_concurrency.py`
- **Documentation:** Source header and inventory.

### `backend/app/repositories/user_repo.py`

User / Profile Repository — asyncpg implementation.

- **Why:** It centralizes persistence access for backend workflows.
- **Uses or links to:** `backend/app/db/pool.py`
- **Imported or linked from:** `backend/app/routes/admin_routes.py`, `backend/app/routes/auth_routes.py`, `backend/app/services/auth_service.py`, `backend/app/services/notification_service.py`
- **Documentation:** Source header and inventory.

### `backend/app/routes/admin_routes.py`

Provides admin HTTP endpoints for the JANCO backend.

- **Why:** It exposes server capabilities through the HTTP API.
- **Uses or links to:** `backend/app/db/pool.py`, `backend/app/db/redis.py`, `backend/app/middleware/auth.py`, `backend/app/repositories/__init__.py`, `backend/app/repositories/janitor_repo.py`, `backend/app/repositories/job_repo.py`, `backend/app/repositories/pricing_config.py`, `backend/app/repositories/user_repo.py`, `backend/app/schema/user_schema.py`, `backend/app/schema/waitlist_schema.py`, `backend/app/security/input.py`, `backend/app/services/__init__.py`, `backend/app/services/email_service.py`, `backend/app/services/notification_service.py`, `backend/app/utils/security.py`
- **Imported or linked from:** `backend/app/main.py`
- **Documentation:** Source header and inventory.

### `backend/app/routes/auth_routes.py`

Authentication Routes.

- **Why:** It exposes server capabilities through the HTTP API.
- **Uses or links to:** `backend/app/config.py`, `backend/app/middleware/auth.py`, `backend/app/repositories/__init__.py`, `backend/app/repositories/user_repo.py`, `backend/app/schema/user_schema.py`, `backend/app/security/input.py`, `backend/app/services/__init__.py`, `backend/app/services/auth_service.py`, `backend/app/services/notification_service.py`
- **Imported or linked from:** `backend/app/main.py`
- **Verified API clients:** `frontend/api/authApi.js`, `web/lib/api.ts`.
- **Documentation:** Source header and inventory.

### `backend/app/routes/booking_routes.py`

Booking Routes — Thin HTTP Handlers.

- **Why:** It exposes server capabilities through the HTTP API.
- **Uses or links to:** `backend/app/db/pool.py`, `backend/app/middleware/auth.py`, `backend/app/repositories/__init__.py`, `backend/app/repositories/job_repo.py`, `backend/app/schema/job_schema.py`, `backend/app/security/input.py`, `backend/app/services/__init__.py`, `backend/app/services/booking_service.py`, `backend/app/services/recurring_service.py`
- **Imported or linked from:** `backend/app/main.py`
- **Verified API clients:** `frontend/api/bookingApi.js`, `web/lib/api.ts`.
- **Documentation:** Source header and inventory.

### `backend/app/routes/chat_routes.py`

Exposes authorized HTTP and WebSocket job chat, including completed-job sending restrictions.

- **Why:** It exposes server capabilities through the HTTP API.
- **Uses or links to:** `backend/app/db/redis.py`, `backend/app/middleware/auth.py`, `backend/app/repositories/__init__.py`, `backend/app/repositories/job_repo.py`, `backend/app/repositories/message_repo.py`, `backend/app/schema/chat_schema.py`, `backend/app/security/input.py`, `backend/app/utils/security.py`
- **Imported or linked from:** `backend/app/main.py`, `backend/tests/test_chat_completion.py`
- **Verified API clients:** `frontend/api/chatApi.js`, `web/lib/api.ts`.
- **Documentation:** Source header and inventory.

### `backend/app/routes/janitor_routes.py`

Provides janitor HTTP endpoints for the JANCO backend.

- **Why:** It exposes server capabilities through the HTTP API.
- **Uses or links to:** `backend/app/engines/pricing_engine.py`, `backend/app/middleware/auth.py`, `backend/app/security/input.py`, `backend/app/services/__init__.py`, `backend/app/services/janitor_service.py`
- **Imported or linked from:** `backend/app/main.py`
- **Verified API clients:** `frontend/api/janitorApi.js`, `web/lib/api.ts`.
- **Documentation:** Source header and inventory.

### `backend/app/routes/legal_routes.py`

Provides legal HTTP endpoints for the JANCO backend.

- **Why:** It exposes server capabilities through the HTTP API.
- **Uses or links to:** `backend/app/config.py`, `backend/app/legal/privacy_v1.md`, `backend/app/legal/terms_v1.md`
- **Imported or linked from:** `backend/app/main.py`
- **Documentation:** Source header and inventory.

### `backend/app/routes/location_routes.py`

Address resolution used by quote and booking flows.

- **Why:** It exposes server capabilities through the HTTP API.
- **Uses or links to:** `backend/app/middleware/auth.py`, `backend/app/schema/location_schema.py`, `backend/app/services/location_service.py`
- **Imported or linked from:** `backend/app/main.py`
- **Verified API clients:** `web/lib/api.ts`.
- **Documentation:** Source header and inventory.

### `backend/app/routes/payment_routes.py`

Payment Routes — Paystack integration.

- **Why:** It exposes server capabilities through the HTTP API.
- **Uses or links to:** `backend/app/config.py`, `backend/app/db/pool.py`, `backend/app/middleware/auth.py`, `backend/app/repositories/__init__.py`, `backend/app/repositories/job_repo.py`, `backend/app/security/input.py`, `backend/app/services/__init__.py`, `backend/app/services/payment_service.py`
- **Imported or linked from:** `backend/app/main.py`
- **Verified API clients:** `frontend/api/paymentApi.js`, `web/lib/api.ts`.
- **Documentation:** Source header and inventory.

### `backend/app/routes/pricing_routes.py`

Provides pricing HTTP endpoints for the JANCO backend.

- **Why:** It exposes server capabilities through the HTTP API.
- **Uses or links to:** `backend/app/middleware/auth.py`, `backend/app/schema/job_schema.py`, `backend/app/services/__init__.py`, `backend/app/services/pricing_service.py`
- **Imported or linked from:** `backend/app/main.py`
- **Verified API clients:** `frontend/api/pricingApi.js`, `web/lib/api.ts`.
- **Documentation:** Source header and inventory.

### `backend/app/routes/rating_routes.py`

Rating Routes — asyncpg implementation.

- **Why:** It exposes server capabilities through the HTTP API.
- **Uses or links to:** `backend/app/db/pool.py`, `backend/app/engines/trust_engine.py`, `backend/app/middleware/auth.py`, `backend/app/repositories/__init__.py`, `backend/app/repositories/janitor_repo.py`, `backend/app/repositories/job_repo.py`, `backend/app/security/input.py`
- **Imported or linked from:** `backend/app/main.py`
- **Verified API clients:** `frontend/api/ratingApi.js`, `web/lib/api.ts`.
- **Documentation:** Source header and inventory.

### `backend/app/routes/recurring_routes.py`

Customer controls for recurring booking series.

- **Why:** It exposes server capabilities through the HTTP API.
- **Uses or links to:** `backend/app/middleware/auth.py`, `backend/app/repositories/__init__.py`, `backend/app/repositories/recurring_repo.py`, `backend/app/schema/recurrence_schema.py`, `backend/app/services/__init__.py`, `backend/app/services/recurring_service.py`
- **Imported or linked from:** `backend/app/main.py`
- **Verified API clients:** `web/lib/api.ts`.
- **Documentation:** Source header and inventory.

### `backend/app/routes/room_scan_routes.py`

Provides room scan HTTP endpoints for the JANCO backend.

- **Why:** It exposes server capabilities through the HTTP API.
- **Uses or links to:** `backend/app/engines/pricing_engine.py`, `backend/app/middleware/auth.py`, `backend/app/repositories/__init__.py`, `backend/app/repositories/scan_repo.py`, `backend/app/schema/scan_schema.py`, `backend/app/security/input.py`, `backend/app/services/__init__.py`, `backend/app/services/room_scan_service.py`, `backend/app/services/scan_session_service.py`
- **Imported or linked from:** `backend/app/main.py`
- **Verified API clients:** `frontend/api/roomScanApi.js`, `web/lib/api.ts`.
- **Documentation:** Source header and inventory.

### `backend/app/routes/service_routes.py`

Public, backend-authoritative service catalog.

- **Why:** It exposes server capabilities through the HTTP API.
- **Uses or links to:** `backend/app/catalog.py`, `backend/app/db/pool.py`, `backend/app/repositories/pricing_config.py`
- **Imported or linked from:** `backend/app/main.py`
- **Verified API clients:** `web/lib/api.ts`.
- **Documentation:** Source header and inventory.

### `backend/app/routes/verification_routes.py`

Exposes authenticated janitor identity verification and provider callback endpoints.

- **Why:** It exposes server capabilities through the HTTP API.
- **Uses or links to:** `backend/app/config.py`, `backend/app/middleware/auth.py`, `backend/app/repositories/__init__.py`, `backend/app/repositories/janitor_repo.py`, `backend/app/security/input.py`, `backend/app/services/__init__.py`, `backend/app/services/verification_service.py`
- **Imported or linked from:** `backend/app/main.py`
- **Verified API clients:** `frontend/api/verificationApi.js`, `web/lib/api.ts`.
- **Documentation:** Source header and inventory.

### `backend/app/routes/waitlist_routes.py`

Public landing-page waitlist submissions and admin review.

- **Why:** It exposes server capabilities through the HTTP API.
- **Uses or links to:** `backend/app/db/pool.py`, `backend/app/middleware/auth.py`, `backend/app/schema/waitlist_schema.py`, `backend/app/security/input.py`
- **Imported or linked from:** `backend/app/main.py`
- **Documentation:** Source header and inventory.

### `backend/app/schema/chat_schema.py`

Pydantic schemas for chat/messaging endpoints.

- **Why:** It defines validated data shared at API boundaries.
- **Uses or links to:** `backend/app/security/input.py`
- **Imported or linked from:** `backend/app/routes/chat_routes.py`, `backend/tests/test_chat_completion.py`, `backend/tests/test_input_security.py`
- **Documentation:** Source header and inventory.

### `backend/app/schema/job_schema.py`

Pydantic schemas for job-related endpoints.

- **Why:** It defines validated data shared at API boundaries.
- **Uses or links to:** `backend/app/engines/pricing_engine.py`, `backend/app/security/input.py`
- **Imported or linked from:** `backend/app/repositories/job_repo.py`, `backend/app/routes/booking_routes.py`, `backend/app/routes/pricing_routes.py`, `backend/app/services/booking_service.py`, `backend/app/services/pricing_service.py`, `backend/app/services/recurring_service.py`, `backend/tests/test_booking_transport.py`, `backend/tests/test_concurrency.py`, `backend/tests/test_gift_booking.py`, `backend/tests/test_input_security.py`
- **Documentation:** Source header and inventory.

### `backend/app/schema/location_schema.py`

Strict location request/response contracts.

- **Why:** It defines validated data shared at API boundaries.
- **Uses or links to:** `backend/app/security/input.py`
- **Imported or linked from:** `backend/app/routes/location_routes.py`
- **Documentation:** Source header and inventory.

### `backend/app/schema/recurrence_schema.py`

Request/response contracts for recurring booking series.

- **Why:** It defines validated data shared at API boundaries.
- **Uses or links to:** `backend/app/security/input.py`
- **Imported or linked from:** `backend/app/routes/recurring_routes.py`
- **Documentation:** Source header and inventory.

### `backend/app/schema/scan_schema.py`

Pydantic schemas for room-scan endpoints.

- **Why:** It defines validated data shared at API boundaries.
- **Uses or links to:** `backend/app/engines/pricing_engine.py`, `backend/app/security/input.py`
- **Imported or linked from:** `backend/app/routes/room_scan_routes.py`, `backend/app/services/room_scan_service.py`, `backend/app/services/scan_session_service.py`
- **Documentation:** Source header and inventory.

### `backend/app/schema/user_schema.py`

Pydantic schemas for user/profile endpoints.

- **Why:** It defines validated data shared at API boundaries.
- **Uses or links to:** `backend/app/security/input.py`
- **Imported or linked from:** `backend/app/routes/admin_routes.py`, `backend/app/routes/auth_routes.py`, `backend/tests/test_input_security.py`
- **Documentation:** Source header and inventory.

### `backend/app/schema/waitlist_schema.py`

Strict public waitlist contracts shared by the landing page and API.

- **Why:** It defines validated data shared at API boundaries.
- **Uses or links to:** `backend/app/security/input.py`
- **Imported or linked from:** `backend/app/routes/admin_routes.py`, `backend/app/routes/waitlist_routes.py`, `backend/tests/test_waitlist_schema.py`
- **Documentation:** Source header and inventory.

### `backend/app/security/__init__.py`

Shared request and output security primitives.

- **Why:** It centralizes safeguards used at API boundaries.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `backend/app/security/input.py`

Strict, shared input rules for the mobile and web API clients.

- **Why:** It centralizes safeguards used at API boundaries.
- **Uses or links to:** `backend/app/catalog.py`
- **Imported or linked from:** `backend/app/middleware/error_handler.py`, `backend/app/routes/admin_routes.py`, `backend/app/routes/auth_routes.py`, `backend/app/routes/booking_routes.py`, `backend/app/routes/chat_routes.py`, `backend/app/routes/janitor_routes.py`, `backend/app/routes/payment_routes.py`, `backend/app/routes/rating_routes.py`, `backend/app/routes/room_scan_routes.py`, `backend/app/routes/verification_routes.py`, `backend/app/routes/waitlist_routes.py`, `backend/app/schema/chat_schema.py`, `backend/app/schema/job_schema.py`, `backend/app/schema/location_schema.py`, `backend/app/schema/recurrence_schema.py`, `backend/app/schema/scan_schema.py`, `backend/app/schema/user_schema.py`, `backend/app/schema/waitlist_schema.py`, `backend/app/services/location_service.py`, `backend/app/services/notification_service.py`, `backend/tests/test_input_security.py`
- **Documentation:** Source header and inventory.

### `backend/app/services/__init__.py`

Contains no executable code; the file’s intended use is not documented.

- **Why:** Its intended use is not documented in the existing source.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `backend/app/main.py`, `backend/app/routes/admin_routes.py`, `backend/app/routes/auth_routes.py`, `backend/app/routes/booking_routes.py`, `backend/app/routes/janitor_routes.py`, `backend/app/routes/payment_routes.py`, `backend/app/routes/pricing_routes.py`, `backend/app/routes/recurring_routes.py`, `backend/app/routes/room_scan_routes.py`, `backend/app/routes/verification_routes.py`, `backend/app/services/auth_service.py`, `backend/app/services/booking_service.py`, `backend/app/services/notification_service.py`, `backend/app/services/recurring_service.py`, `backend/app/services/reminder_service.py`, `backend/tests/test_booking_transport.py`, `backend/tests/test_verification_provider.py`
- **Documentation:** Source header and inventory.

### `backend/app/services/auth_service.py`

Provides auth business operations for the JANCO backend.

- **Why:** It keeps business workflows separate from HTTP handlers.
- **Uses or links to:** `backend/app/config.py`, `backend/app/db/pool.py`, `backend/app/repositories/__init__.py`, `backend/app/repositories/token_repo.py`, `backend/app/repositories/user_repo.py`, `backend/app/services/__init__.py`, `backend/app/services/email_service.py`, `backend/app/utils/security.py`
- **Imported or linked from:** `backend/app/routes/auth_routes.py`, `backend/tests/test_user_deletion.py`
- **Documentation:** Source header and inventory.

### `backend/app/services/booking_service.py`

Creates and manages bookings, calculates server-side prices, and coordinates assignment and rebooking.

- **Why:** It keeps business workflows separate from HTTP handlers.
- **Uses or links to:** `backend/app/db/pool.py`, `backend/app/engines/pricing_engine.py`, `backend/app/repositories/__init__.py`, `backend/app/repositories/janitor_repo.py`, `backend/app/repositories/job_repo.py`, `backend/app/repositories/pricing_config.py`, `backend/app/repositories/scan_repo.py`, `backend/app/schema/job_schema.py`, `backend/app/services/__init__.py`, `backend/app/services/location_service.py`, `backend/app/services/notification_service.py`
- **Imported or linked from:** `backend/app/routes/booking_routes.py`, `backend/app/services/recurring_service.py`, `backend/tests/test_booking_transport.py`
- **Documentation:** Source header and inventory.

### `backend/app/services/email_service.py`

Email Service — Resend integration.

- **Why:** It keeps business workflows separate from HTTP handlers.
- **Uses or links to:** `backend/app/config.py`
- **Imported or linked from:** `backend/app/routes/admin_routes.py`, `backend/app/services/auth_service.py`, `backend/app/services/notification_service.py`
- **Documentation:** Source header and inventory.

### `backend/app/services/janitor_service.py`

Provides janitor business operations for the JANCO backend.

- **Why:** It keeps business workflows separate from HTTP handlers.
- **Uses or links to:** `backend/app/db/pool.py`, `backend/app/engines/dispatch_engine.py`, `backend/app/repositories/__init__.py`, `backend/app/repositories/janitor_repo.py`, `backend/app/repositories/pricing_config.py`
- **Imported or linked from:** `backend/app/routes/janitor_routes.py`, `backend/tests/test_concurrency.py`
- **Documentation:** Source header and inventory.

### `backend/app/services/location_service.py`

Server-authoritative address resolution and transport distance helpers.

- **Why:** It keeps business workflows separate from HTTP handlers.
- **Uses or links to:** `backend/app/config.py`, `backend/app/security/input.py`
- **Imported or linked from:** `backend/app/routes/location_routes.py`, `backend/app/services/booking_service.py`, `backend/app/services/pricing_service.py`, `backend/tests/test_booking_transport.py`
- **Documentation:** Source header and inventory.

### `backend/app/services/notification_service.py`

Notification Service.

- **Why:** It keeps business workflows separate from HTTP handlers.
- **Uses or links to:** `backend/app/config.py`, `backend/app/db/pool.py`, `backend/app/repositories/__init__.py`, `backend/app/repositories/user_repo.py`, `backend/app/security/input.py`, `backend/app/services/__init__.py`, `backend/app/services/email_service.py`, `backend/app/services/sms_service.py`
- **Imported or linked from:** `backend/app/routes/admin_routes.py`, `backend/app/routes/auth_routes.py`, `backend/app/services/booking_service.py`, `backend/app/services/payment_service.py`, `backend/app/services/reminder_service.py`
- **Documentation:** Source header and inventory.

### `backend/app/services/payment_service.py`

Payment Service — Paystack integration.

- **Why:** It keeps business workflows separate from HTTP handlers.
- **Uses or links to:** `backend/app/config.py`, `backend/app/db/pool.py`, `backend/app/services/notification_service.py`
- **Imported or linked from:** `backend/app/routes/payment_routes.py`
- **Documentation:** Source header and inventory.

### `backend/app/services/pricing_service.py`

Provides pricing business operations for the JANCO backend.

- **Why:** It keeps business workflows separate from HTTP handlers.
- **Uses or links to:** `backend/app/db/pool.py`, `backend/app/engines/pricing_engine.py`, `backend/app/repositories/__init__.py`, `backend/app/repositories/pricing_config.py`, `backend/app/repositories/scan_repo.py`, `backend/app/schema/job_schema.py`, `backend/app/services/location_service.py`
- **Imported or linked from:** `backend/app/routes/pricing_routes.py`
- **Documentation:** Source header and inventory.

### `backend/app/services/recurring_service.py`

Recurring booking series and generated occurrence jobs.

- **Why:** It keeps business workflows separate from HTTP handlers.
- **Uses or links to:** `backend/app/repositories/__init__.py`, `backend/app/repositories/job_repo.py`, `backend/app/repositories/recurring_repo.py`, `backend/app/schema/job_schema.py`, `backend/app/services/__init__.py`, `backend/app/services/booking_service.py`
- **Imported or linked from:** `backend/app/routes/booking_routes.py`, `backend/app/routes/recurring_routes.py`
- **Documentation:** Source header and inventory.

### `backend/app/services/reminder_service.py`

Reminder Service — in-process scheduled booking reminders.

- **Why:** It keeps business workflows separate from HTTP handlers.
- **Uses or links to:** `backend/app/config.py`, `backend/app/db/pool.py`, `backend/app/services/__init__.py`, `backend/app/services/notification_service.py`
- **Imported or linked from:** `backend/app/main.py`
- **Documentation:** Source header and inventory.

### `backend/app/services/room_scan_service.py`

Provides room scan business operations for the JANCO backend.

- **Why:** It keeps business workflows separate from HTTP handlers.
- **Uses or links to:** `backend/app/db/pool.py`, `backend/app/engines/pricing_engine.py`, `backend/app/engines/room_scan_engine.py`, `backend/app/schema/scan_schema.py`
- **Imported or linked from:** `backend/app/routes/room_scan_routes.py`
- **Documentation:** Source header and inventory.

### `backend/app/services/scan_session_service.py`

Local-first live scan orchestration with server verification of final frames.

- **Why:** It keeps business workflows separate from HTTP handlers.
- **Uses or links to:** `backend/app/engines/room_scan_engine.py`, `backend/app/repositories/__init__.py`, `backend/app/repositories/scan_repo.py`, `backend/app/schema/scan_schema.py`
- **Imported or linked from:** `backend/app/routes/room_scan_routes.py`
- **Documentation:** Source header and inventory.

### `backend/app/services/sms_service.py`

SMS Service — Termii integration.

- **Why:** It keeps business workflows separate from HTTP handlers.
- **Uses or links to:** `backend/app/config.py`
- **Imported or linked from:** `backend/app/services/notification_service.py`
- **Documentation:** Source header and inventory.

### `backend/app/services/verification_service.py`

Coordinates Dojah identity and liveness checks and stores verification outcomes without ID numbers.

- **Why:** It keeps business workflows separate from HTTP handlers.
- **Uses or links to:** `backend/app/config.py`, `backend/app/db/pool.py`, `backend/app/engines/trust_engine.py`, `backend/app/repositories/__init__.py`, `backend/app/repositories/janitor_repo.py`
- **Imported or linked from:** `backend/app/routes/verification_routes.py`, `backend/tests/test_verification_provider.py`
- **Documentation:** Source header and inventory.

### `backend/app/testscript.py`

Provides testscript functionality for the JANCO workspace.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `backend/app/utils/geo location`

Workspace resource for geo location.

- **Why:** It records configuration used by the workspace.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `backend/app/utils/helpers`

Workspace resource for helpers.

- **Why:** It records configuration used by the workspace.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `backend/app/utils/security.py`

Security Utilities — password hashing and JWT token lifecycle.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** `backend/app/config.py`
- **Imported or linked from:** `backend/app/middleware/auth.py`, `backend/app/repositories/token_repo.py`, `backend/app/routes/admin_routes.py`, `backend/app/routes/chat_routes.py`, `backend/app/services/auth_service.py`
- **Documentation:** Source header and inventory.

### `backend/locustfile.py`

JANCO Load & Performance Test Suite =====================================.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `backend/migrations/000_initial_schema.sql`

Defines the PostgreSQL schema and migration statements used to initialise JANCO data.

- **Why:** It establishes the persistent structures needed by application workflows.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `backend/requirements-dev.txt`

Lists Python dependencies for backend development and testing.

- **Why:** It makes the required Python environment reproducible.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `backend/requirements.txt`

Lists Python dependencies for the backend runtime.

- **Why:** It makes the required Python environment reproducible.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `backend/tests/__init__.py`

Contains no executable code; the file’s intended use is not documented.

- **Why:** Its intended use is not documented in the existing source.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified. Discovered by pytest.
- **Documentation:** Source header and inventory.

### `backend/tests/test_booking_transport.py`

Booking transport pricing when address resolution has no distance.

- **Why:** It protects backend behavior against regressions.
- **Uses or links to:** `backend/app/repositories/pricing_config.py`, `backend/app/schema/job_schema.py`, `backend/app/services/__init__.py`, `backend/app/services/booking_service.py`, `backend/app/services/location_service.py`
- **Imported or linked from:** None statically identified. Discovered by pytest.
- **Documentation:** Source header and inventory.

### `backend/tests/test_chat_completion.py`

Completed jobs must not accept new chat messages.

- **Why:** It protects backend behavior against regressions.
- **Uses or links to:** `backend/app/routes/chat_routes.py`, `backend/app/schema/chat_schema.py`
- **Imported or linked from:** None statically identified. Discovered by pytest.
- **Documentation:** Source header and inventory.

### `backend/tests/test_concurrency.py`

Concurrency, race condition, and double-booking tests.

- **Why:** It protects backend behavior against regressions.
- **Uses or links to:** `backend/app/middleware/rate_limiter.py`, `backend/app/repositories/job_repo.py`, `backend/app/repositories/pricing_config.py`, `backend/app/repositories/token_repo.py`, `backend/app/schema/job_schema.py`, `backend/app/services/janitor_service.py`
- **Imported or linked from:** None statically identified. Discovered by pytest.
- **Documentation:** Source header and inventory.

### `backend/tests/test_dispatch_engine.py`

Unit tests for the dispatch engine.

- **Why:** It protects backend behavior against regressions.
- **Uses or links to:** `backend/app/engines/dispatch_engine.py`
- **Imported or linked from:** None statically identified. Discovered by pytest.
- **Documentation:** Source header and inventory.

### `backend/tests/test_gift_booking.py`

Contract coverage for customer gift-booking fields.

- **Why:** It protects backend behavior against regressions.
- **Uses or links to:** `backend/app/schema/job_schema.py`
- **Imported or linked from:** None statically identified. Discovered by pytest.
- **Documentation:** Source header and inventory.

### `backend/tests/test_input_security.py`

Contract tests for the shared API input security boundary.

- **Why:** It protects backend behavior against regressions.
- **Uses or links to:** `backend/app/schema/chat_schema.py`, `backend/app/schema/job_schema.py`, `backend/app/schema/user_schema.py`, `backend/app/security/input.py`
- **Imported or linked from:** None statically identified. Discovered by pytest.
- **Documentation:** Source header and inventory.

### `backend/tests/test_job_repo.py`

Regression coverage for JSONB booking insert parameters.

- **Why:** It protects backend behavior against regressions.
- **Uses or links to:** `backend/app/repositories/__init__.py`, `backend/app/repositories/job_repo.py`
- **Imported or linked from:** None statically identified. Discovered by pytest.
- **Documentation:** Source header and inventory.

### `backend/tests/test_pricing_engine.py`

Unit tests for the pricing engine (linear per-unit model).

- **Why:** It protects backend behavior against regressions.
- **Uses or links to:** `backend/app/engines/pricing_engine.py`, `backend/app/repositories/pricing_config.py`
- **Imported or linked from:** None statically identified. Discovered by pytest.
- **Documentation:** Source header and inventory.

### `backend/tests/test_room_scan_engine.py`

Unit tests for the room scan engine.

- **Why:** It protects backend behavior against regressions.
- **Uses or links to:** `backend/app/engines/room_scan_engine.py`
- **Imported or linked from:** None statically identified. Discovered by pytest.
- **Documentation:** Source header and inventory.

### `backend/tests/test_trust_engine.py`

Unit tests for the trust engine.

- **Why:** It protects backend behavior against regressions.
- **Uses or links to:** `backend/app/engines/trust_engine.py`
- **Imported or linked from:** None statically identified. Discovered by pytest.
- **Documentation:** Source header and inventory.

### `backend/tests/test_user_deletion.py`

Verifies user deletion behavior in the backend test suite.

- **Why:** It protects backend behavior against regressions.
- **Uses or links to:** `backend/app/services/auth_service.py`
- **Imported or linked from:** None statically identified. Discovered by pytest.
- **Documentation:** Source header and inventory.

### `backend/tests/test_verification_provider.py`

Provider checks must pass both liveness and identity match.

- **Why:** It protects backend behavior against regressions.
- **Uses or links to:** `backend/app/services/__init__.py`, `backend/app/services/verification_service.py`
- **Imported or linked from:** None statically identified. Discovered by pytest.
- **Documentation:** Source header and inventory.

### `backend/tests/test_waitlist_schema.py`

Contract coverage for public landing-page waitlist inputs.

- **Why:** It protects backend behavior against regressions.
- **Uses or links to:** `backend/app/schema/waitlist_schema.py`
- **Imported or linked from:** None statically identified. Discovered by pytest.
- **Documentation:** Source header and inventory.

### `context.md`

Documents context.

- **Why:** It provides written context for people working with the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `create_invoice.py`

Provides create invoice functionality for the JANCO workspace.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `create_trybenode_invoice.py`

Provides create trybenode invoice functionality for the JANCO workspace.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `docker-compose.yml`

Configures the docker compose deployment or local runtime.

- **Why:** It defines how this part of the project is built, run, or deployed.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `frontend/.gitignore`

Defines files excluded from Git tracking for this directory.

- **Why:** It keeps local or generated files out of the corresponding workspace operation.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `frontend/App.jsx`

Wraps the Expo app in authentication and theme providers and renders its content.

- **Why:** It provides the shared context required by the mobile application.
- **Uses or links to:** `frontend/App/components/AppContent.jsx`, `frontend/App/constants/theme/ThemeContext.js`, `frontend/App/hooks/authContext.js`
- **Imported or linked from:** `frontend/index.js`
- **Documentation:** Source header and inventory.

### `frontend/App/components/AppContent.jsx`

Provides the app content interface component for the Expo mobile application.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** `frontend/App/constants/theme/ThemeContext.js`, `frontend/App/navigation/RootNavigator.jsx`, `frontend/App/store/authStore.js`, `frontend/assets/fonts/Chewy-Regular.ttf`, `frontend/assets/fonts/Quicksand-Bold.ttf`, `frontend/assets/fonts/Quicksand-Medium.ttf`, `frontend/assets/fonts/Quicksand-Regular.ttf`
- **Imported or linked from:** `frontend/App.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/components/ExternalLink.jsx`

Provides the external link interface component for the Expo mobile application.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `frontend/App/components/HapticTab.jsx`

Provides the haptic tab interface component for the Expo mobile application.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `frontend/App/components/ParallaxScrollView.jsx`

Provides the parallax scroll view interface component for the Expo mobile application.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** `frontend/App/components/ThemedView.jsx`, `frontend/App/components/ui/TabBarBackground.jsx`, `frontend/App/hooks/useColorScheme.js`
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `frontend/App/components/ThemedView.jsx`

Provides the themed view interface component for the Expo mobile application.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** `frontend/App/hooks/useThemeColor.js`
- **Imported or linked from:** `frontend/App/components/ParallaxScrollView.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/components/job/StatusTimeline.jsx`

Provides the status timeline interface component for the Expo mobile application.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** `frontend/App/components/ui/AppText.jsx`, `frontend/App/constants/theme/ThemeContext.js`
- **Imported or linked from:** `frontend/App/screens/JobStatusScreen.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/components/theme/normalize.js`

Provides the normalize interface component for the Expo mobile application.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `frontend/App/components/ui/AppButton.jsx`

Provides the app button interface component for the Expo mobile application.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** `frontend/App/constants/theme/ThemeContext.js`, `frontend/App/constants/theme/index.js`
- **Imported or linked from:** `frontend/App/components/ui/DatePickerField.jsx`, `frontend/App/components/ui/EmptyState.jsx`, `frontend/App/components/ui/TimePickerField.jsx`, `frontend/App/screens/BookingScreen.jsx`, `frontend/App/screens/HomeScreen.jsx`, `frontend/App/screens/Janitor/JanitorDashBoardScreen.jsx`, `frontend/App/screens/Janitor/JanitorRegistrationScreen.jsx`, `frontend/App/screens/Janitor/JanitorScheduleScreen.jsx`, `frontend/App/screens/Janitor/JanitorStatusScreen.jsx`, `frontend/App/screens/Janitor/VerificationScreen.jsx`, `frontend/App/screens/JobStatusScreen.jsx`, `frontend/App/screens/NearbyJanitorsScreen.jsx`, `frontend/App/screens/PaymentScreen.jsx`, `frontend/App/screens/PriceEstimateScreen.jsx`, `frontend/App/screens/ProfileScreen.jsx`, `frontend/App/screens/RatingScreen.jsx`, `frontend/App/screens/RoomScanScreen.jsx`, `frontend/App/screens/auth/ForgetPasswordScreen.jsx`, `frontend/App/screens/auth/LoginScreen.jsx`, `frontend/App/screens/auth/RegistrationScreen.jsx`, `frontend/App/screens/auth/SignupScreen.jsx`, `frontend/App/screens/auth/UpdatePasswordScreen.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/components/ui/AppCard.jsx`

Provides the app card interface component for the Expo mobile application.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** `frontend/App/constants/theme/ThemeContext.js`
- **Imported or linked from:** `frontend/App/screens/BookingHistoryScreen.jsx`, `frontend/App/screens/BookingScreen.jsx`, `frontend/App/screens/HomeScreen.jsx`, `frontend/App/screens/Janitor/JanitorDashBoardScreen.jsx`, `frontend/App/screens/Janitor/JanitorRegistrationScreen.jsx`, `frontend/App/screens/Janitor/JanitorScheduleScreen.jsx`, `frontend/App/screens/Janitor/VerificationScreen.jsx`, `frontend/App/screens/JobStatusScreen.jsx`, `frontend/App/screens/NearbyJanitorsScreen.jsx`, `frontend/App/screens/PriceEstimateScreen.jsx`, `frontend/App/screens/ProfileScreen.jsx`, `frontend/App/screens/RatingScreen.jsx`, `frontend/App/screens/RoomScanScreen.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/components/ui/AppHeader.jsx`

Provides the app header interface component for the Expo mobile application.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** `frontend/App/components/ui/AppText.jsx`, `frontend/App/constants/theme/ThemeContext.js`, `frontend/App/constants/theme/index.js`
- **Imported or linked from:** `frontend/App/components/ui/ScreenWrapper.jsx`, `frontend/App/screens/Janitor/VerificationScreen.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/components/ui/AppInput.jsx`

Provides the app input interface component for the Expo mobile application.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** `frontend/App/constants/theme/ThemeContext.js`, `frontend/App/constants/theme/index.js`
- **Imported or linked from:** `frontend/App/screens/BookingScreen.jsx`, `frontend/App/screens/Janitor/JanitorRegistrationScreen.jsx`, `frontend/App/screens/Janitor/VerificationScreen.jsx`, `frontend/App/screens/ProfileScreen.jsx`, `frontend/App/screens/auth/ForgetPasswordScreen.jsx`, `frontend/App/screens/auth/LoginScreen.jsx`, `frontend/App/screens/auth/RegistrationScreen.jsx`, `frontend/App/screens/auth/SignupScreen.jsx`, `frontend/App/screens/auth/UpdatePasswordScreen.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/components/ui/AppText.jsx`

Provides the app text interface component for the Expo mobile application.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** `frontend/App/constants/theme/ThemeContext.js`, `frontend/App/constants/theme/typography.js`
- **Imported or linked from:** `frontend/App/components/job/StatusTimeline.jsx`, `frontend/App/components/ui/AppHeader.jsx`, `frontend/App/components/ui/BottomNavBar.jsx`, `frontend/App/components/ui/DatePickerField.jsx`, `frontend/App/components/ui/EmptyState.jsx`, `frontend/App/components/ui/TimePickerField.jsx`, `frontend/App/navigation/TabNavigator.jsx`, `frontend/App/screens/AuthCallbackScreen.jsx`, `frontend/App/screens/BookingHistoryScreen.jsx`, `frontend/App/screens/BookingScreen.jsx`, `frontend/App/screens/ChatScreen.jsx`, `frontend/App/screens/HomeScreen.jsx`, `frontend/App/screens/Janitor/JanitorDashBoardScreen.jsx`, `frontend/App/screens/Janitor/JanitorRegistrationScreen.jsx`, `frontend/App/screens/Janitor/JanitorScheduleScreen.jsx`, `frontend/App/screens/Janitor/JanitorStatusScreen.jsx`, `frontend/App/screens/Janitor/VerificationScreen.jsx`, `frontend/App/screens/JobStatusScreen.jsx`, `frontend/App/screens/LegalScreen.jsx`, `frontend/App/screens/NearbyJanitorsScreen.jsx`, `frontend/App/screens/PaymentScreen.jsx`, `frontend/App/screens/PriceEstimateScreen.jsx`, `frontend/App/screens/ProfileScreen.jsx`, `frontend/App/screens/RatingScreen.jsx`, `frontend/App/screens/RoomScanScreen.jsx`, `frontend/App/screens/SplashScreen.jsx`, `frontend/App/screens/auth/ForgetPasswordScreen.jsx`, `frontend/App/screens/auth/LoginScreen.jsx`, `frontend/App/screens/auth/RegistrationScreen.jsx`, `frontend/App/screens/auth/SignupScreen.jsx`, `frontend/App/screens/auth/UpdatePasswordScreen.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/components/ui/BottomNavBar.jsx`

Provides the bottom nav bar interface component for the Expo mobile application.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** `frontend/App/components/ui/AppText.jsx`, `frontend/App/constants/theme/ThemeContext.js`
- **Imported or linked from:** `frontend/App/components/ui/ScreenWrapper.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/components/ui/DatePickerField.jsx`

Provides the date picker field interface component for the Expo mobile application.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** `frontend/App/components/ui/AppButton.jsx`, `frontend/App/components/ui/AppText.jsx`, `frontend/App/constants/theme/ThemeContext.js`, `frontend/App/constants/theme/index.js`
- **Imported or linked from:** `frontend/App/screens/BookingScreen.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/components/ui/EmptyState.jsx`

Provides the empty state interface component for the Expo mobile application.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** `frontend/App/components/ui/AppButton.jsx`, `frontend/App/components/ui/AppText.jsx`, `frontend/App/constants/theme/ThemeContext.js`
- **Imported or linked from:** `frontend/App/screens/BookingHistoryScreen.jsx`, `frontend/App/screens/Janitor/JanitorDashBoardScreen.jsx`, `frontend/App/screens/Janitor/JanitorScheduleScreen.jsx`, `frontend/App/screens/NearbyJanitorsScreen.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/components/ui/ErrorBoundary.jsx`

Provides the error boundary interface component for the Expo mobile application.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `frontend/App/components/ui/IconSymbol.ios.jsx`

Provides the icon symbol ios interface component for the Expo mobile application.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `frontend/App/components/ui/IconSymbol.jsx`

Provides the icon symbol interface component for the Expo mobile application.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `frontend/App/components/ui/OfflineBanner.jsx`

Provides the offline banner interface component for the Expo mobile application.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** `frontend/App/constants/theme/ThemeContext.js`, `frontend/App/store/networkStore.js`
- **Imported or linked from:** `frontend/App/navigation/RootNavigator.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/components/ui/ScreenWrapper.jsx`

Provides the screen wrapper interface component for the Expo mobile application.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** `frontend/App/components/ui/AppHeader.jsx`, `frontend/App/components/ui/BottomNavBar.jsx`, `frontend/App/constants/theme/ThemeContext.js`, `frontend/App/constants/theme/index.js`
- **Imported or linked from:** `frontend/App/screens/BookingHistoryScreen.jsx`, `frontend/App/screens/BookingScreen.jsx`, `frontend/App/screens/HomeScreen.jsx`, `frontend/App/screens/Janitor/JanitorDashBoardScreen.jsx`, `frontend/App/screens/Janitor/JanitorRegistrationScreen.jsx`, `frontend/App/screens/Janitor/JanitorScheduleScreen.jsx`, `frontend/App/screens/Janitor/JanitorStatusScreen.jsx`, `frontend/App/screens/Janitor/VerificationScreen.jsx`, `frontend/App/screens/JobStatusScreen.jsx`, `frontend/App/screens/LegalScreen.jsx`, `frontend/App/screens/NearbyJanitorsScreen.jsx`, `frontend/App/screens/PaymentScreen.jsx`, `frontend/App/screens/PriceEstimateScreen.jsx`, `frontend/App/screens/ProfileScreen.jsx`, `frontend/App/screens/RatingScreen.jsx`, `frontend/App/screens/RoomScanScreen.jsx`, `frontend/App/screens/auth/ForgetPasswordScreen.jsx`, `frontend/App/screens/auth/LoginScreen.jsx`, `frontend/App/screens/auth/RegistrationScreen.jsx`, `frontend/App/screens/auth/SignupScreen.jsx`, `frontend/App/screens/auth/UpdatePasswordScreen.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/components/ui/Skeleton.jsx`

Provides the skeleton interface component for the Expo mobile application.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** `frontend/App/constants/theme/ThemeContext.js`
- **Imported or linked from:** `frontend/App/screens/BookingHistoryScreen.jsx`, `frontend/App/screens/ChatScreen.jsx`, `frontend/App/screens/Janitor/JanitorScheduleScreen.jsx`, `frontend/App/screens/JobStatusScreen.jsx`, `frontend/App/screens/NearbyJanitorsScreen.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/components/ui/TabBarBackground.ios.jsx`

Provides the tab bar background ios interface component for the Expo mobile application.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `frontend/App/components/ui/TabBarBackground.jsx`

Provides the tab bar background interface component for the Expo mobile application.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `frontend/App/components/ParallaxScrollView.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/components/ui/TimePickerField.jsx`

Provides the time picker field interface component for the Expo mobile application.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** `frontend/App/components/ui/AppButton.jsx`, `frontend/App/components/ui/AppText.jsx`, `frontend/App/constants/theme/ThemeContext.js`, `frontend/App/constants/theme/index.js`
- **Imported or linked from:** `frontend/App/screens/BookingScreen.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/constants/Colors.js`

Defines colors constants used by the Expo mobile application.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `frontend/App/hooks/useThemeColor.js`
- **Documentation:** Source header and inventory.

### `frontend/App/constants/services.js`

Defines services constants used by the Expo mobile application.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `frontend/App/screens/BookingScreen.jsx`, `frontend/App/screens/HomeScreen.jsx`, `frontend/App/screens/Janitor/JanitorRegistrationScreen.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/constants/theme/ThemeContext.js`

Defines theme context constants used by the Expo mobile application.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** `frontend/App/constants/theme/colors.js`, `frontend/App/constants/theme/elevation.js`, `frontend/App/constants/theme/spacing.js`, `frontend/App/constants/theme/typography.js`
- **Imported or linked from:** `frontend/App.jsx`, `frontend/App/components/AppContent.jsx`, `frontend/App/components/job/StatusTimeline.jsx`, `frontend/App/components/ui/AppButton.jsx`, `frontend/App/components/ui/AppCard.jsx`, `frontend/App/components/ui/AppHeader.jsx`, `frontend/App/components/ui/AppInput.jsx`, `frontend/App/components/ui/AppText.jsx`, `frontend/App/components/ui/BottomNavBar.jsx`, `frontend/App/components/ui/DatePickerField.jsx`, `frontend/App/components/ui/EmptyState.jsx`, `frontend/App/components/ui/OfflineBanner.jsx`, `frontend/App/components/ui/ScreenWrapper.jsx`, `frontend/App/components/ui/Skeleton.jsx`, `frontend/App/components/ui/TimePickerField.jsx`, `frontend/App/navigation/RootNavigator.jsx`, `frontend/App/navigation/TabNavigator.jsx`, `frontend/App/screens/AuthCallbackScreen.jsx`, `frontend/App/screens/BookingHistoryScreen.jsx`, `frontend/App/screens/BookingScreen.jsx`, `frontend/App/screens/ChatScreen.jsx`, `frontend/App/screens/HomeScreen.jsx`, `frontend/App/screens/Janitor/JanitorDashBoardScreen.jsx`, `frontend/App/screens/Janitor/JanitorRegistrationScreen.jsx`, `frontend/App/screens/Janitor/JanitorScheduleScreen.jsx`, `frontend/App/screens/Janitor/JanitorStatusScreen.jsx`, `frontend/App/screens/Janitor/VerificationScreen.jsx`, `frontend/App/screens/JobStatusScreen.jsx`, `frontend/App/screens/LegalScreen.jsx`, `frontend/App/screens/NearbyJanitorsScreen.jsx`, `frontend/App/screens/PaymentScreen.jsx`, `frontend/App/screens/PriceEstimateScreen.jsx`, `frontend/App/screens/ProfileScreen.jsx`, `frontend/App/screens/RatingScreen.jsx`, `frontend/App/screens/RoomScanScreen.jsx`, `frontend/App/screens/SplashScreen.jsx`, `frontend/App/screens/auth/ForgetPasswordScreen.jsx`, `frontend/App/screens/auth/LoginScreen.jsx`, `frontend/App/screens/auth/RegistrationScreen.jsx`, `frontend/App/screens/auth/SignupScreen.jsx`, `frontend/App/screens/auth/UpdatePasswordScreen.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/constants/theme/colors.js`

Defines colors constants used by the Expo mobile application.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `frontend/App/constants/theme/ThemeContext.js`, `frontend/App/constants/theme/index.js`
- **Documentation:** Source header and inventory.

### `frontend/App/constants/theme/elevation.js`

Defines elevation constants used by the Expo mobile application.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `frontend/App/constants/theme/ThemeContext.js`, `frontend/App/constants/theme/index.js`
- **Documentation:** Source header and inventory.

### `frontend/App/constants/theme/index.js`

Defines index constants used by the Expo mobile application.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** `frontend/App/constants/theme/colors.js`, `frontend/App/constants/theme/elevation.js`, `frontend/App/constants/theme/spacing.js`, `frontend/App/constants/theme/typography.js`
- **Imported or linked from:** `frontend/App/components/ui/AppButton.jsx`, `frontend/App/components/ui/AppHeader.jsx`, `frontend/App/components/ui/AppInput.jsx`, `frontend/App/components/ui/DatePickerField.jsx`, `frontend/App/components/ui/ScreenWrapper.jsx`, `frontend/App/components/ui/TimePickerField.jsx`, `frontend/App/screens/Janitor/JanitorScheduleScreen.jsx`, `frontend/App/screens/RoomScanScreen.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/constants/theme/spacing.js`

Defines spacing constants used by the Expo mobile application.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `frontend/App/constants/theme/ThemeContext.js`, `frontend/App/constants/theme/index.js`
- **Documentation:** Source header and inventory.

### `frontend/App/constants/theme/typography.js`

Defines typography constants used by the Expo mobile application.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `frontend/App/components/ui/AppText.jsx`, `frontend/App/constants/theme/ThemeContext.js`, `frontend/App/constants/theme/index.js`
- **Documentation:** Source header and inventory.

### `frontend/App/hooks/authContext.js`

Provides the auth context React hook for the Expo mobile application.

- **Why:** It shares stateful behavior across interface components.
- **Uses or links to:** `frontend/App/hooks/useAuth.js`
- **Imported or linked from:** `frontend/App.jsx`, `frontend/App/navigation/RootNavigator.jsx`, `frontend/App/navigation/TabNavigator.jsx`, `frontend/App/screens/BookingScreen.jsx`, `frontend/App/screens/ChatScreen.jsx`, `frontend/App/screens/HomeScreen.jsx`, `frontend/App/screens/Janitor/JanitorDashBoardScreen.jsx`, `frontend/App/screens/Janitor/JanitorRegistrationScreen.jsx`, `frontend/App/screens/Janitor/JanitorScheduleScreen.jsx`, `frontend/App/screens/Janitor/JanitorStatusScreen.jsx`, `frontend/App/screens/ProfileScreen.jsx`, `frontend/App/screens/auth/RegistrationScreen.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/hooks/useAuth.js`

Provides the use auth React hook for the Expo mobile application.

- **Why:** It shares stateful behavior across interface components.
- **Uses or links to:** `frontend/App/store/authStore.js`
- **Imported or linked from:** `frontend/App/hooks/authContext.js`
- **Documentation:** Source header and inventory.

### `frontend/App/hooks/useChat.js`

Manages job chat history, WebSocket connectivity, and message sending for mobile screens.

- **Why:** It keeps live chat state and HTTP fallback behavior together.
- **Uses or links to:** `frontend/App/store/authStore.js`, `frontend/api/chatApi.js`, `frontend/api/config.js`
- **Imported or linked from:** `frontend/App/screens/ChatScreen.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/hooks/useColorScheme.js`

Provides the use color scheme React hook for the Expo mobile application.

- **Why:** It shares stateful behavior across interface components.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `frontend/App/components/ParallaxScrollView.jsx`, `frontend/App/hooks/useThemeColor.js`
- **Documentation:** Source header and inventory.

### `frontend/App/hooks/useColorScheme.web.js`

Provides the use color scheme web React hook for the Expo mobile application.

- **Why:** It shares stateful behavior across interface components.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `frontend/App/hooks/useJanitors.js`

Provides the use janitors React hook for the Expo mobile application.

- **Why:** It shares stateful behavior across interface components.
- **Uses or links to:** `frontend/api/bookingApi.js`, `frontend/api/janitorApi.js`
- **Imported or linked from:** `frontend/App/screens/Janitor/JanitorDashBoardScreen.jsx`, `frontend/App/screens/Janitor/JanitorScheduleScreen.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/hooks/useJob.js`

Provides the use job React hook for the Expo mobile application.

- **Why:** It shares stateful behavior across interface components.
- **Uses or links to:** `frontend/App/store/networkStore.js`, `frontend/api/bookingApi.js`
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `frontend/App/hooks/useNotifications.js`

Provides the use notifications React hook for the Expo mobile application.

- **Why:** It shares stateful behavior across interface components.
- **Uses or links to:** `frontend/api/authApi.js`
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `frontend/App/hooks/useThemeColor.js`

Provides the use theme color React hook for the Expo mobile application.

- **Why:** It shares stateful behavior across interface components.
- **Uses or links to:** `frontend/App/constants/Colors.js`, `frontend/App/hooks/useColorScheme.js`
- **Imported or linked from:** `frontend/App/components/ThemedView.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/hooks/useUserLocation.js`

Provides the use user location React hook for the Expo mobile application.

- **Why:** It shares stateful behavior across interface components.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `frontend/App/screens/BookingScreen.jsx`, `frontend/App/screens/ProfileScreen.jsx`, `frontend/App/screens/auth/RegistrationScreen.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/navigation/RootNavigator.jsx`

Selects the mobile navigation stack for authentication, loading, and signed-in screens.

- **Why:** It directs users to the appropriate screens as their session state changes.
- **Uses or links to:** `frontend/App/components/ui/OfflineBanner.jsx`, `frontend/App/constants/theme/ThemeContext.js`, `frontend/App/hooks/authContext.js`, `frontend/App/navigation/TabNavigator.jsx`, `frontend/App/screens/AuthCallbackScreen.jsx`, `frontend/App/screens/BookingHistoryScreen.jsx`, `frontend/App/screens/ChatScreen.jsx`, `frontend/App/screens/Janitor/JanitorDashBoardScreen.jsx`, `frontend/App/screens/Janitor/JanitorRegistrationScreen.jsx`, `frontend/App/screens/Janitor/JanitorStatusScreen.jsx`, `frontend/App/screens/Janitor/VerificationScreen.jsx`, `frontend/App/screens/JobStatusScreen.jsx`, `frontend/App/screens/LegalScreen.jsx`, `frontend/App/screens/NearbyJanitorsScreen.jsx`, `frontend/App/screens/PriceEstimateScreen.jsx`, `frontend/App/screens/RatingScreen.jsx`, `frontend/App/screens/RoomScanScreen.jsx`, `frontend/App/screens/SplashScreen.jsx`, `frontend/App/screens/auth/ForgetPasswordScreen.jsx`, `frontend/App/screens/auth/LoginScreen.jsx`, `frontend/App/screens/auth/RegistrationScreen.jsx`, `frontend/App/screens/auth/SignupScreen.jsx`, `frontend/App/screens/auth/UpdatePasswordScreen.jsx`
- **Imported or linked from:** `frontend/App/components/AppContent.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/navigation/TabNavigator.jsx`

Defines tab navigator navigation for the Expo mobile application.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** `frontend/App/components/ui/AppText.jsx`, `frontend/App/constants/theme/ThemeContext.js`, `frontend/App/hooks/authContext.js`, `frontend/App/screens/BookingHistoryScreen.jsx`, `frontend/App/screens/BookingScreen.jsx`, `frontend/App/screens/HomeScreen.jsx`, `frontend/App/screens/Janitor/JanitorDashBoardScreen.jsx`, `frontend/App/screens/Janitor/JanitorScheduleScreen.jsx`, `frontend/App/screens/ProfileScreen.jsx`
- **Imported or linked from:** `frontend/App/navigation/RootNavigator.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/screens/AuthCallbackScreen.jsx`

Renders the auth callback screen in the Expo mobile application.

- **Why:** It provides a navigable screen in the mobile experience.
- **Uses or links to:** `frontend/App/components/ui/AppText.jsx`, `frontend/App/constants/theme/ThemeContext.js`, `frontend/App/store/authStore.js`
- **Imported or linked from:** `frontend/App/navigation/RootNavigator.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/screens/BookingHistoryScreen.jsx`

Renders the booking history screen in the Expo mobile application.

- **Why:** It provides a navigable screen in the mobile experience.
- **Uses or links to:** `frontend/App/components/ui/AppCard.jsx`, `frontend/App/components/ui/AppText.jsx`, `frontend/App/components/ui/EmptyState.jsx`, `frontend/App/components/ui/ScreenWrapper.jsx`, `frontend/App/components/ui/Skeleton.jsx`, `frontend/App/constants/theme/ThemeContext.js`, `frontend/api/bookingApi.js`
- **Imported or linked from:** `frontend/App/navigation/RootNavigator.jsx`, `frontend/App/navigation/TabNavigator.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/screens/BookingScreen.jsx`

Collects service, space, schedule, and review details for a mobile booking.

- **Why:** It provides a navigable screen in the mobile experience.
- **Uses or links to:** `frontend/App/components/ui/AppButton.jsx`, `frontend/App/components/ui/AppCard.jsx`, `frontend/App/components/ui/AppInput.jsx`, `frontend/App/components/ui/AppText.jsx`, `frontend/App/components/ui/DatePickerField.jsx`, `frontend/App/components/ui/ScreenWrapper.jsx`, `frontend/App/components/ui/TimePickerField.jsx`, `frontend/App/constants/services.js`, `frontend/App/constants/theme/ThemeContext.js`, `frontend/App/hooks/authContext.js`, `frontend/App/hooks/useUserLocation.js`
- **Imported or linked from:** `frontend/App/navigation/TabNavigator.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/screens/ChatScreen.jsx`

Renders the chat screen in the Expo mobile application.

- **Why:** It provides a navigable screen in the mobile experience.
- **Uses or links to:** `frontend/App/components/ui/AppText.jsx`, `frontend/App/components/ui/Skeleton.jsx`, `frontend/App/constants/theme/ThemeContext.js`, `frontend/App/hooks/authContext.js`, `frontend/App/hooks/useChat.js`
- **Imported or linked from:** `frontend/App/navigation/RootNavigator.jsx`, `frontend/App/screens/Janitor/JanitorChatScreen.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/screens/HomeScreen.jsx`

Renders the home screen in the Expo mobile application.

- **Why:** It provides a navigable screen in the mobile experience.
- **Uses or links to:** `frontend/App/components/ui/AppButton.jsx`, `frontend/App/components/ui/AppCard.jsx`, `frontend/App/components/ui/AppText.jsx`, `frontend/App/components/ui/ScreenWrapper.jsx`, `frontend/App/constants/services.js`, `frontend/App/constants/theme/ThemeContext.js`, `frontend/App/hooks/authContext.js`
- **Imported or linked from:** `frontend/App/navigation/TabNavigator.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/screens/Janitor/JanitorChatScreen.jsx`

Renders the janitor chat screen in the Expo mobile application.

- **Why:** It provides a navigable screen in the mobile experience.
- **Uses or links to:** `frontend/App/screens/ChatScreen.jsx`
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `frontend/App/screens/Janitor/JanitorDashBoardScreen.jsx`

Renders the janitor dash board screen in the Expo mobile application.

- **Why:** It provides a navigable screen in the mobile experience.
- **Uses or links to:** `frontend/App/components/ui/AppButton.jsx`, `frontend/App/components/ui/AppCard.jsx`, `frontend/App/components/ui/AppText.jsx`, `frontend/App/components/ui/EmptyState.jsx`, `frontend/App/components/ui/ScreenWrapper.jsx`, `frontend/App/constants/theme/ThemeContext.js`, `frontend/App/hooks/authContext.js`, `frontend/App/hooks/useJanitors.js`
- **Imported or linked from:** `frontend/App/navigation/RootNavigator.jsx`, `frontend/App/navigation/TabNavigator.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/screens/Janitor/JanitorRegistrationScreen.jsx`

Renders the janitor registration screen in the Expo mobile application.

- **Why:** It provides a navigable screen in the mobile experience.
- **Uses or links to:** `frontend/App/components/ui/AppButton.jsx`, `frontend/App/components/ui/AppCard.jsx`, `frontend/App/components/ui/AppInput.jsx`, `frontend/App/components/ui/AppText.jsx`, `frontend/App/components/ui/ScreenWrapper.jsx`, `frontend/App/constants/services.js`, `frontend/App/constants/theme/ThemeContext.js`, `frontend/App/hooks/authContext.js`, `frontend/api/janitorApi.js`
- **Imported or linked from:** `frontend/App/navigation/RootNavigator.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/screens/Janitor/JanitorScheduleScreen.jsx`

Renders the janitor schedule screen in the Expo mobile application.

- **Why:** It provides a navigable screen in the mobile experience.
- **Uses or links to:** `frontend/App/components/ui/AppButton.jsx`, `frontend/App/components/ui/AppCard.jsx`, `frontend/App/components/ui/AppText.jsx`, `frontend/App/components/ui/EmptyState.jsx`, `frontend/App/components/ui/ScreenWrapper.jsx`, `frontend/App/components/ui/Skeleton.jsx`, `frontend/App/constants/theme/ThemeContext.js`, `frontend/App/constants/theme/index.js`, `frontend/App/hooks/authContext.js`, `frontend/App/hooks/useJanitors.js`
- **Imported or linked from:** `frontend/App/navigation/TabNavigator.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/screens/Janitor/JanitorStatusScreen.jsx`

Renders the janitor status screen in the Expo mobile application.

- **Why:** It provides a navigable screen in the mobile experience.
- **Uses or links to:** `frontend/App/components/ui/AppButton.jsx`, `frontend/App/components/ui/AppText.jsx`, `frontend/App/components/ui/ScreenWrapper.jsx`, `frontend/App/constants/theme/ThemeContext.js`, `frontend/App/hooks/authContext.js`, `frontend/api/janitorApi.js`, `frontend/assets/approval.png`
- **Imported or linked from:** `frontend/App/navigation/RootNavigator.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/screens/Janitor/VerificationScreen.jsx`

Presents the mobile identity, selfie, and verification-result steps.

- **Why:** It provides a navigable screen in the mobile experience.
- **Uses or links to:** `frontend/App/components/ui/AppButton.jsx`, `frontend/App/components/ui/AppCard.jsx`, `frontend/App/components/ui/AppHeader.jsx`, `frontend/App/components/ui/AppInput.jsx`, `frontend/App/components/ui/AppText.jsx`, `frontend/App/components/ui/ScreenWrapper.jsx`, `frontend/App/constants/theme/ThemeContext.js`, `frontend/api/verificationApi.js`
- **Imported or linked from:** `frontend/App/navigation/RootNavigator.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/screens/JobStatusScreen.jsx`

Renders the job status screen in the Expo mobile application.

- **Why:** It provides a navigable screen in the mobile experience.
- **Uses or links to:** `frontend/App/components/job/StatusTimeline.jsx`, `frontend/App/components/ui/AppButton.jsx`, `frontend/App/components/ui/AppCard.jsx`, `frontend/App/components/ui/AppText.jsx`, `frontend/App/components/ui/ScreenWrapper.jsx`, `frontend/App/components/ui/Skeleton.jsx`, `frontend/App/constants/theme/ThemeContext.js`, `frontend/api/bookingApi.js`, `frontend/api/janitorApi.js`
- **Imported or linked from:** `frontend/App/navigation/RootNavigator.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/screens/LegalScreen.jsx`

Renders the legal screen in the Expo mobile application.

- **Why:** It provides a navigable screen in the mobile experience.
- **Uses or links to:** `frontend/App/components/ui/AppText.jsx`, `frontend/App/components/ui/ScreenWrapper.jsx`, `frontend/App/constants/theme/ThemeContext.js`, `frontend/api/legalApi.js`
- **Imported or linked from:** `frontend/App/navigation/RootNavigator.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/screens/NearbyJanitorsScreen.jsx`

Renders the nearby janitors screen in the Expo mobile application.

- **Why:** It provides a navigable screen in the mobile experience.
- **Uses or links to:** `frontend/App/components/ui/AppButton.jsx`, `frontend/App/components/ui/AppCard.jsx`, `frontend/App/components/ui/AppText.jsx`, `frontend/App/components/ui/EmptyState.jsx`, `frontend/App/components/ui/ScreenWrapper.jsx`, `frontend/App/components/ui/Skeleton.jsx`, `frontend/App/constants/theme/ThemeContext.js`, `frontend/api/bookingApi.js`, `frontend/api/janitorApi.js`
- **Imported or linked from:** `frontend/App/navigation/RootNavigator.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/screens/PaymentScreen.jsx`

Renders the payment screen in the Expo mobile application.

- **Why:** It provides a navigable screen in the mobile experience.
- **Uses or links to:** `frontend/App/components/ui/AppButton.jsx`, `frontend/App/components/ui/AppText.jsx`, `frontend/App/components/ui/ScreenWrapper.jsx`, `frontend/App/constants/theme/ThemeContext.js`, `frontend/api/paymentApi.js`
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `frontend/App/screens/PriceEstimateScreen.jsx`

Renders the price estimate screen in the Expo mobile application.

- **Why:** It provides a navigable screen in the mobile experience.
- **Uses or links to:** `frontend/App/components/ui/AppButton.jsx`, `frontend/App/components/ui/AppCard.jsx`, `frontend/App/components/ui/AppText.jsx`, `frontend/App/components/ui/ScreenWrapper.jsx`, `frontend/App/constants/theme/ThemeContext.js`, `frontend/api/pricingApi.js`, `frontend/api/roomScanApi.js`
- **Imported or linked from:** `frontend/App/navigation/RootNavigator.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/screens/ProfileScreen.jsx`

Renders the profile screen in the Expo mobile application.

- **Why:** It provides a navigable screen in the mobile experience.
- **Uses or links to:** `frontend/App/components/ui/AppButton.jsx`, `frontend/App/components/ui/AppCard.jsx`, `frontend/App/components/ui/AppInput.jsx`, `frontend/App/components/ui/AppText.jsx`, `frontend/App/components/ui/ScreenWrapper.jsx`, `frontend/App/constants/theme/ThemeContext.js`, `frontend/App/hooks/authContext.js`, `frontend/App/hooks/useUserLocation.js`, `frontend/App/store/authStore.js`
- **Imported or linked from:** `frontend/App/navigation/TabNavigator.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/screens/RatingScreen.jsx`

Renders the rating screen in the Expo mobile application.

- **Why:** It provides a navigable screen in the mobile experience.
- **Uses or links to:** `frontend/App/components/ui/AppButton.jsx`, `frontend/App/components/ui/AppCard.jsx`, `frontend/App/components/ui/AppText.jsx`, `frontend/App/components/ui/ScreenWrapper.jsx`, `frontend/App/constants/theme/ThemeContext.js`, `frontend/api/ratingApi.js`
- **Imported or linked from:** `frontend/App/navigation/RootNavigator.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/screens/RoomScanScreen.jsx`

Renders the room scan screen in the Expo mobile application.

- **Why:** It provides a navigable screen in the mobile experience.
- **Uses or links to:** `frontend/App/components/ui/AppButton.jsx`, `frontend/App/components/ui/AppCard.jsx`, `frontend/App/components/ui/AppText.jsx`, `frontend/App/components/ui/ScreenWrapper.jsx`, `frontend/App/constants/theme/ThemeContext.js`, `frontend/App/constants/theme/index.js`, `frontend/api/roomScanApi.js`
- **Imported or linked from:** `frontend/App/navigation/RootNavigator.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/screens/SplashScreen.jsx`

Renders the splash screen in the Expo mobile application.

- **Why:** It provides a navigable screen in the mobile experience.
- **Uses or links to:** `frontend/App/components/ui/AppText.jsx`, `frontend/App/constants/theme/ThemeContext.js`, `frontend/assets/logo.png`
- **Imported or linked from:** `frontend/App/navigation/RootNavigator.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/screens/auth/ForgetPasswordScreen.jsx`

Renders the forget password screen in the Expo mobile application.

- **Why:** It provides a navigable screen in the mobile experience.
- **Uses or links to:** `frontend/App/components/ui/AppButton.jsx`, `frontend/App/components/ui/AppInput.jsx`, `frontend/App/components/ui/AppText.jsx`, `frontend/App/components/ui/ScreenWrapper.jsx`, `frontend/App/constants/theme/ThemeContext.js`, `frontend/api/authApi.js`
- **Imported or linked from:** `frontend/App/navigation/RootNavigator.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/screens/auth/LoginScreen.jsx`

Renders the login screen in the Expo mobile application.

- **Why:** It provides a navigable screen in the mobile experience.
- **Uses or links to:** `frontend/App/components/ui/AppButton.jsx`, `frontend/App/components/ui/AppInput.jsx`, `frontend/App/components/ui/AppText.jsx`, `frontend/App/components/ui/ScreenWrapper.jsx`, `frontend/App/constants/theme/ThemeContext.js`, `frontend/App/store/authStore.js`, `frontend/assets/logo.png`
- **Imported or linked from:** `frontend/App/navigation/RootNavigator.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/screens/auth/RegistrationScreen.jsx`

Renders the registration screen in the Expo mobile application.

- **Why:** It provides a navigable screen in the mobile experience.
- **Uses or links to:** `frontend/App/components/ui/AppButton.jsx`, `frontend/App/components/ui/AppInput.jsx`, `frontend/App/components/ui/AppText.jsx`, `frontend/App/components/ui/ScreenWrapper.jsx`, `frontend/App/constants/theme/ThemeContext.js`, `frontend/App/hooks/authContext.js`, `frontend/App/hooks/useUserLocation.js`, `frontend/App/store/authStore.js`
- **Imported or linked from:** `frontend/App/navigation/RootNavigator.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/screens/auth/SignupScreen.jsx`

Renders the signup screen in the Expo mobile application.

- **Why:** It provides a navigable screen in the mobile experience.
- **Uses or links to:** `frontend/App/components/ui/AppButton.jsx`, `frontend/App/components/ui/AppInput.jsx`, `frontend/App/components/ui/AppText.jsx`, `frontend/App/components/ui/ScreenWrapper.jsx`, `frontend/App/constants/theme/ThemeContext.js`, `frontend/App/store/authStore.js`
- **Imported or linked from:** `frontend/App/navigation/RootNavigator.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/screens/auth/UpdatePasswordScreen.jsx`

Renders the update password screen in the Expo mobile application.

- **Why:** It provides a navigable screen in the mobile experience.
- **Uses or links to:** `frontend/App/components/ui/AppButton.jsx`, `frontend/App/components/ui/AppInput.jsx`, `frontend/App/components/ui/AppText.jsx`, `frontend/App/components/ui/ScreenWrapper.jsx`, `frontend/App/constants/theme/ThemeContext.js`, `frontend/api/authApi.js`
- **Imported or linked from:** `frontend/App/navigation/RootNavigator.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/store/authStore.js`

Manages auth state in the Expo mobile application.

- **Why:** It keeps application state available to its consumers.
- **Uses or links to:** `frontend/api/authApi.js`, `frontend/api/client.js`
- **Imported or linked from:** `frontend/App/components/AppContent.jsx`, `frontend/App/hooks/useAuth.js`, `frontend/App/hooks/useChat.js`, `frontend/App/screens/AuthCallbackScreen.jsx`, `frontend/App/screens/ProfileScreen.jsx`, `frontend/App/screens/auth/LoginScreen.jsx`, `frontend/App/screens/auth/RegistrationScreen.jsx`, `frontend/App/screens/auth/SignupScreen.jsx`
- **Documentation:** Source header and inventory.

### `frontend/App/store/bookingStore.js`

Manages booking state in the Expo mobile application.

- **Why:** It keeps application state available to its consumers.
- **Uses or links to:** `frontend/api/bookingApi.js`, `frontend/api/pricingApi.js`
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `frontend/App/store/networkStore.js`

Manages network state in the Expo mobile application.

- **Why:** It keeps application state available to its consumers.
- **Uses or links to:** `frontend/api/client.js`
- **Imported or linked from:** `frontend/App/components/ui/OfflineBanner.jsx`, `frontend/App/hooks/useJob.js`
- **Documentation:** Source header and inventory.

### `frontend/api/authApi.js`

Provides auth api integration and shared functionality for the Expo mobile application.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** `frontend/api/client.js`
- **Imported or linked from:** `frontend/App/hooks/useNotifications.js`, `frontend/App/screens/auth/ForgetPasswordScreen.jsx`, `frontend/App/screens/auth/UpdatePasswordScreen.jsx`, `frontend/App/store/authStore.js`
- **Backend API routes:** `backend/app/routes/auth_routes.py`.
- **Documentation:** Source header and inventory.

### `frontend/api/bookingApi.js`

Provides booking api integration and shared functionality for the Expo mobile application.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** `frontend/api/client.js`
- **Imported or linked from:** `frontend/App/hooks/useJanitors.js`, `frontend/App/hooks/useJob.js`, `frontend/App/screens/BookingHistoryScreen.jsx`, `frontend/App/screens/JobStatusScreen.jsx`, `frontend/App/screens/NearbyJanitorsScreen.jsx`, `frontend/App/store/bookingStore.js`
- **Backend API routes:** `backend/app/routes/booking_routes.py`.
- **Documentation:** Source header and inventory.

### `frontend/api/chatApi.js`

Provides chat api integration and shared functionality for the Expo mobile application.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** `frontend/api/client.js`
- **Imported or linked from:** `frontend/App/hooks/useChat.js`
- **Backend API routes:** `backend/app/routes/chat_routes.py`.
- **Documentation:** Source header and inventory.

### `frontend/api/client.js`

Provides the shared HTTP client used by Expo mobile API modules.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** `frontend/api/config.js`
- **Imported or linked from:** `frontend/App/store/authStore.js`, `frontend/App/store/networkStore.js`, `frontend/api/authApi.js`, `frontend/api/bookingApi.js`, `frontend/api/chatApi.js`, `frontend/api/janitorApi.js`, `frontend/api/legalApi.js`, `frontend/api/paymentApi.js`, `frontend/api/pricingApi.js`, `frontend/api/ratingApi.js`, `frontend/api/roomScanApi.js`, `frontend/api/verificationApi.js`
- **Documentation:** Source header and inventory.

### `frontend/api/config.js`

Provides config integration and shared functionality for the Expo mobile application.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `frontend/App/hooks/useChat.js`, `frontend/api/client.js`
- **Documentation:** Source header and inventory.

### `frontend/api/janitorApi.js`

Provides janitor api integration and shared functionality for the Expo mobile application.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** `frontend/api/client.js`
- **Imported or linked from:** `frontend/App/hooks/useJanitors.js`, `frontend/App/screens/Janitor/JanitorRegistrationScreen.jsx`, `frontend/App/screens/Janitor/JanitorStatusScreen.jsx`, `frontend/App/screens/JobStatusScreen.jsx`, `frontend/App/screens/NearbyJanitorsScreen.jsx`
- **Backend API routes:** `backend/app/routes/janitor_routes.py`.
- **Documentation:** Source header and inventory.

### `frontend/api/legalApi.js`

Provides legal api integration and shared functionality for the Expo mobile application.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** `frontend/api/client.js`
- **Imported or linked from:** `frontend/App/screens/LegalScreen.jsx`
- **Documentation:** Source header and inventory.

### `frontend/api/paymentApi.js`

Provides payment api integration and shared functionality for the Expo mobile application.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** `frontend/api/client.js`
- **Imported or linked from:** `frontend/App/screens/PaymentScreen.jsx`
- **Backend API routes:** `backend/app/routes/payment_routes.py`.
- **Documentation:** Source header and inventory.

### `frontend/api/pricingApi.js`

Provides pricing api integration and shared functionality for the Expo mobile application.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** `frontend/api/client.js`
- **Imported or linked from:** `frontend/App/screens/PriceEstimateScreen.jsx`, `frontend/App/store/bookingStore.js`
- **Backend API routes:** `backend/app/routes/pricing_routes.py`.
- **Documentation:** Source header and inventory.

### `frontend/api/ratingApi.js`

Provides rating api integration and shared functionality for the Expo mobile application.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** `frontend/api/client.js`
- **Imported or linked from:** `frontend/App/screens/RatingScreen.jsx`
- **Backend API routes:** `backend/app/routes/rating_routes.py`.
- **Documentation:** Source header and inventory.

### `frontend/api/roomScanApi.js`

Provides room scan api integration and shared functionality for the Expo mobile application.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** `frontend/api/client.js`
- **Imported or linked from:** `frontend/App/screens/PriceEstimateScreen.jsx`, `frontend/App/screens/RoomScanScreen.jsx`
- **Backend API routes:** `backend/app/routes/room_scan_routes.py`.
- **Documentation:** Source header and inventory.

### `frontend/api/verificationApi.js`

Provides verification api integration and shared functionality for the Expo mobile application.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** `frontend/api/client.js`
- **Imported or linked from:** `frontend/App/screens/Janitor/VerificationScreen.jsx`
- **Backend API routes:** `backend/app/routes/verification_routes.py`.
- **Documentation:** Source header and inventory.

### `frontend/app.json`

Defines app configuration or structured data.

- **Why:** It provides structured configuration or data to project tooling or the application.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `frontend/assets/adaptive-icon.png`

Visual asset used for adaptive icon.

- **Why:** It supplies a visual asset for the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `frontend/assets/approval.png`

Visual asset used for approval.

- **Why:** It supplies a visual asset for the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `frontend/App/screens/Janitor/JanitorStatusScreen.jsx`
- **Documentation:** Inventory only; file format or existing document is preserved.

### `frontend/assets/favicon.png`

Visual asset used for favicon.

- **Why:** It supplies a visual asset for the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `frontend/assets/fonts/Chewy-Regular.ttf`

Font asset providing chewy regular typography.

- **Why:** It supplies a bundled font for consistent typography.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `frontend/App/components/AppContent.jsx`
- **Documentation:** Inventory only; file format or existing document is preserved.

### `frontend/assets/fonts/Quicksand-Bold.ttf`

Font asset providing quicksand bold typography.

- **Why:** It supplies a bundled font for consistent typography.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `frontend/App/components/AppContent.jsx`
- **Documentation:** Inventory only; file format or existing document is preserved.

### `frontend/assets/fonts/Quicksand-Light.ttf`

Font asset providing quicksand light typography.

- **Why:** It supplies a bundled font for consistent typography.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `frontend/assets/fonts/Quicksand-Medium.ttf`

Font asset providing quicksand medium typography.

- **Why:** It supplies a bundled font for consistent typography.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `frontend/App/components/AppContent.jsx`
- **Documentation:** Inventory only; file format or existing document is preserved.

### `frontend/assets/fonts/Quicksand-Regular.ttf`

Font asset providing quicksand regular typography.

- **Why:** It supplies a bundled font for consistent typography.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `frontend/App/components/AppContent.jsx`
- **Documentation:** Inventory only; file format or existing document is preserved.

### `frontend/assets/fonts/Quicksand-SemiBold.ttf`

Font asset providing quicksand semi bold typography.

- **Why:** It supplies a bundled font for consistent typography.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `frontend/assets/fonts/Quicksand-VariableFont_wght.ttf`

Font asset providing quicksand variable font wght typography.

- **Why:** It supplies a bundled font for consistent typography.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `frontend/assets/fonts/SpaceMono-Regular.ttf`

Font asset providing space mono regular typography.

- **Why:** It supplies a bundled font for consistent typography.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `frontend/assets/icon.png`

Visual asset used for icon.

- **Why:** It supplies a visual asset for the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `frontend/assets/logo.png`

Visual asset used for logo.

- **Why:** It supplies a visual asset for the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `frontend/App/screens/SplashScreen.jsx`, `frontend/App/screens/auth/LoginScreen.jsx`
- **Documentation:** Inventory only; file format or existing document is preserved.

### `frontend/assets/logoT.png`

Visual asset used for logo t.

- **Why:** It supplies a visual asset for the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `frontend/assets/logo_imresizer.png`

Visual asset used for logo imresizer.

- **Why:** It supplies a visual asset for the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `frontend/assets/splash-icon.png`

Visual asset used for splash icon.

- **Why:** It supplies a visual asset for the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `frontend/assets/squared-image.jpg`

Visual asset used for squared image.

- **Why:** It supplies a visual asset for the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `frontend/eas.json`

Defines eas configuration or structured data.

- **Why:** It provides structured configuration or data to project tooling or the application.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `frontend/index.js`

Configures or provides index functionality for the Expo mobile application.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** `frontend/App.jsx`
- **Imported or linked from:** None statically identified. Expo application entry point.
- **Documentation:** Source header and inventory.

### `frontend/package-lock.json`

Locks installed package versions for the frontend project.

- **Why:** It provides structured configuration or data to project tooling or the application.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `frontend/package.json`

Defines package configuration or structured data.

- **Why:** It provides structured configuration or data to project tooling or the application.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `frontend/script.js`

Configures or provides script functionality for the Expo mobile application.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `input 1.json`

Defines input 1 configuration or structured data.

- **Why:** It provides structured configuration or data to project tooling or the application.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `input 2.md`

Documents input 2.

- **Why:** It provides written context for people working with the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `janco-admin/.gitignore`

Defines files excluded from Git tracking for this directory.

- **Why:** It keeps local or generated files out of the corresponding workspace operation.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `janco-admin/CLAUDE.md`

Documents claude.

- **Why:** It provides written context for people working with the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `janco-admin/README.md`

Documents readme.

- **Why:** It provides written context for people working with the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `janco-admin/app/api/auth/login/route.ts`

Defines the /api/auth/login HTTP route handler for the admin application.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified. Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `janco-admin/app/api/auth/logout/route.ts`

Defines the /api/auth/logout HTTP route handler for the admin application.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified. Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `janco-admin/app/dashboard/admins/page.tsx`

Defines the /dashboard/admins page for the admin application.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `janco-admin/components/ui/Badge.tsx`, `janco-admin/components/ui/Skeleton.tsx`, `janco-admin/components/ui/SlideOver.tsx`, `janco-admin/hooks/useAdmins.ts`, `janco-admin/lib/api.ts`, `janco-admin/lib/auth.ts`, `janco-admin/lib/utils.ts`
- **Imported or linked from:** None statically identified. Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `janco-admin/app/dashboard/analytics/page.tsx`

Defines the /dashboard/analytics page for the admin application.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `janco-admin/components/charts/RatingDistribution.tsx`, `janco-admin/components/charts/ServicePieChart.tsx`, `janco-admin/components/ui/Badge.tsx`, `janco-admin/components/ui/Skeleton.tsx`, `janco-admin/components/ui/StatCard.tsx`, `janco-admin/hooks/useJanitors.ts`, `janco-admin/hooks/useStats.ts`, `janco-admin/lib/utils.ts`
- **Imported or linked from:** `janco-admin/app/dashboard/page.tsx` Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `janco-admin/app/dashboard/broadcast/page.tsx`

Defines the /dashboard/broadcast page for the admin application.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `janco-admin/components/ui/Badge.tsx`, `janco-admin/components/ui/Skeleton.tsx`, `janco-admin/components/ui/SlideOver.tsx`, `janco-admin/hooks/useBroadcast.ts`, `janco-admin/hooks/useCustomers.ts`, `janco-admin/lib/api.ts`, `janco-admin/lib/utils.ts`
- **Imported or linked from:** None statically identified. Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `janco-admin/app/dashboard/customers/page.tsx`

Defines the /dashboard/customers page for the admin application.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `janco-admin/components/ui/Badge.tsx`, `janco-admin/components/ui/Skeleton.tsx`, `janco-admin/components/ui/SlideOver.tsx`, `janco-admin/hooks/useCustomers.ts`, `janco-admin/lib/utils.ts`
- **Imported or linked from:** None statically identified. Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `janco-admin/app/dashboard/finance/page.tsx`

Defines the /dashboard/finance page for the admin application.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `janco-admin/components/ui/Skeleton.tsx`, `janco-admin/components/ui/SlideOver.tsx`, `janco-admin/hooks/useFinance.ts`, `janco-admin/lib/auth.ts`, `janco-admin/lib/utils.ts`
- **Imported or linked from:** None statically identified. Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `janco-admin/app/dashboard/janitors/page.tsx`

Defines the /dashboard/janitors page for the admin application.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `janco-admin/components/ui/Badge.tsx`, `janco-admin/components/ui/Skeleton.tsx`, `janco-admin/components/ui/SlideOver.tsx`, `janco-admin/hooks/useJanitors.ts`, `janco-admin/lib/utils.ts`
- **Imported or linked from:** None statically identified. Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `janco-admin/app/dashboard/jobs/page.tsx`

Defines the /dashboard/jobs page for the admin application.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `janco-admin/components/ui/Badge.tsx`, `janco-admin/components/ui/Skeleton.tsx`, `janco-admin/components/ui/SlideOver.tsx`, `janco-admin/hooks/useJobs.ts`, `janco-admin/lib/api.ts`, `janco-admin/lib/utils.ts`
- **Imported or linked from:** None statically identified. Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `janco-admin/app/dashboard/layout.tsx`

Defines the /dashboard shared layout for the admin application.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `janco-admin/components/layout/Sidebar.tsx`, `janco-admin/components/layout/Topbar.tsx`
- **Imported or linked from:** None statically identified. Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `janco-admin/app/dashboard/page.tsx`

Defines the /dashboard page for the admin application.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `janco-admin/app/dashboard/analytics/page.tsx`, `janco-admin/components/charts/RevenueChart.tsx`, `janco-admin/components/charts/ServicePieChart.tsx`, `janco-admin/components/ui/Badge.tsx`, `janco-admin/components/ui/Skeleton.tsx`, `janco-admin/components/ui/StatCard.tsx`, `janco-admin/hooks/useStats.ts`, `janco-admin/lib/utils.ts`
- **Imported or linked from:** `janco-admin/app/login/page.tsx` Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `janco-admin/app/dashboard/pricing/page.tsx`

Defines the /dashboard/pricing page for the admin application.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `janco-admin/components/ui/Skeleton.tsx`, `janco-admin/hooks/usePricing.ts`, `janco-admin/lib/api.ts`, `janco-admin/lib/utils.ts`
- **Imported or linked from:** None statically identified. Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `janco-admin/app/dashboard/ratings/page.tsx`

Defines the /dashboard/ratings page for the admin application.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `janco-admin/components/ui/Skeleton.tsx`, `janco-admin/hooks/useRatings.ts`, `janco-admin/lib/utils.ts`
- **Imported or linked from:** None statically identified. Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `janco-admin/app/favicon.ico`

Visual asset used for favicon.

- **Why:** It supplies a visual asset for the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `janco-admin/app/globals.css`

Defines shared styles and visual tokens for the admin application.

- **Why:** It keeps the application’s styling consistent across screens.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `janco-admin/app/layout.tsx`
- **Documentation:** Source header and inventory.

### `janco-admin/app/layout.tsx`

Defines the / shared layout for the admin application.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `janco-admin/app/globals.css`, `janco-admin/components/QueryProvider.tsx`
- **Imported or linked from:** None statically identified. Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `janco-admin/app/login/page.tsx`

Defines the /login page for the admin application.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `janco-admin/app/dashboard/page.tsx`, `janco-admin/lib/auth.ts`
- **Imported or linked from:** `janco-admin/lib/api.ts`, `janco-admin/lib/auth.ts` Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `janco-admin/app/page.tsx`

Defines the / page for the admin application.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified. Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `janco-admin/components/QueryProvider.tsx`

Provides the query provider interface component for the admin application.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `janco-admin/app/layout.tsx`
- **Documentation:** Source header and inventory.

### `janco-admin/components/charts/RatingDistribution.tsx`

Provides the rating distribution interface component for the admin application.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `janco-admin/app/dashboard/analytics/page.tsx`
- **Documentation:** Source header and inventory.

### `janco-admin/components/charts/RevenueChart.tsx`

Provides the revenue chart interface component for the admin application.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** `janco-admin/lib/api.ts`, `janco-admin/lib/utils.ts`
- **Imported or linked from:** `janco-admin/app/dashboard/page.tsx`
- **Documentation:** Source header and inventory.

### `janco-admin/components/charts/ServicePieChart.tsx`

Provides the service pie chart interface component for the admin application.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** `janco-admin/lib/utils.ts`
- **Imported or linked from:** `janco-admin/app/dashboard/analytics/page.tsx`, `janco-admin/app/dashboard/page.tsx`
- **Documentation:** Source header and inventory.

### `janco-admin/components/layout/Sidebar.tsx`

Provides the sidebar interface component for the admin application.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** `janco-admin/lib/auth.ts`, `janco-admin/lib/utils.ts`
- **Imported or linked from:** `janco-admin/app/dashboard/layout.tsx`
- **Documentation:** Source header and inventory.

### `janco-admin/components/layout/Topbar.tsx`

Provides the topbar interface component for the admin application.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `janco-admin/app/dashboard/layout.tsx`
- **Documentation:** Source header and inventory.

### `janco-admin/components/ui/Badge.tsx`

Provides the badge interface component for the admin application.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** `janco-admin/lib/utils.ts`
- **Imported or linked from:** `janco-admin/app/dashboard/admins/page.tsx`, `janco-admin/app/dashboard/analytics/page.tsx`, `janco-admin/app/dashboard/broadcast/page.tsx`, `janco-admin/app/dashboard/customers/page.tsx`, `janco-admin/app/dashboard/janitors/page.tsx`, `janco-admin/app/dashboard/jobs/page.tsx`, `janco-admin/app/dashboard/page.tsx`
- **Documentation:** Source header and inventory.

### `janco-admin/components/ui/Skeleton.tsx`

Provides the skeleton interface component for the admin application.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** `janco-admin/lib/utils.ts`
- **Imported or linked from:** `janco-admin/app/dashboard/admins/page.tsx`, `janco-admin/app/dashboard/analytics/page.tsx`, `janco-admin/app/dashboard/broadcast/page.tsx`, `janco-admin/app/dashboard/customers/page.tsx`, `janco-admin/app/dashboard/finance/page.tsx`, `janco-admin/app/dashboard/janitors/page.tsx`, `janco-admin/app/dashboard/jobs/page.tsx`, `janco-admin/app/dashboard/page.tsx`, `janco-admin/app/dashboard/pricing/page.tsx`, `janco-admin/app/dashboard/ratings/page.tsx`
- **Documentation:** Source header and inventory.

### `janco-admin/components/ui/SlideOver.tsx`

Provides the slide over interface component for the admin application.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** `janco-admin/lib/utils.ts`
- **Imported or linked from:** `janco-admin/app/dashboard/admins/page.tsx`, `janco-admin/app/dashboard/broadcast/page.tsx`, `janco-admin/app/dashboard/customers/page.tsx`, `janco-admin/app/dashboard/finance/page.tsx`, `janco-admin/app/dashboard/janitors/page.tsx`, `janco-admin/app/dashboard/jobs/page.tsx`
- **Documentation:** Source header and inventory.

### `janco-admin/components/ui/StatCard.tsx`

Provides the stat card interface component for the admin application.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** `janco-admin/lib/utils.ts`
- **Imported or linked from:** `janco-admin/app/dashboard/analytics/page.tsx`, `janco-admin/app/dashboard/page.tsx`
- **Documentation:** Source header and inventory.

### `janco-admin/eslint.config.mjs`

Configures or provides eslint config functionality for the admin application.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `janco-admin/hooks/useAdmins.ts`

Provides the use admins React hook for the admin application.

- **Why:** It shares stateful behavior across interface components.
- **Uses or links to:** `janco-admin/lib/api.ts`
- **Imported or linked from:** `janco-admin/app/dashboard/admins/page.tsx`
- **Documentation:** Source header and inventory.

### `janco-admin/hooks/useBroadcast.ts`

Provides the use broadcast React hook for the admin application.

- **Why:** It shares stateful behavior across interface components.
- **Uses or links to:** `janco-admin/lib/api.ts`
- **Imported or linked from:** `janco-admin/app/dashboard/broadcast/page.tsx`
- **Documentation:** Source header and inventory.

### `janco-admin/hooks/useCustomers.ts`

Provides the use customers React hook for the admin application.

- **Why:** It shares stateful behavior across interface components.
- **Uses or links to:** `janco-admin/lib/api.ts`
- **Imported or linked from:** `janco-admin/app/dashboard/broadcast/page.tsx`, `janco-admin/app/dashboard/customers/page.tsx`
- **Documentation:** Source header and inventory.

### `janco-admin/hooks/useFinance.ts`

Provides the use finance React hook for the admin application.

- **Why:** It shares stateful behavior across interface components.
- **Uses or links to:** `janco-admin/lib/api.ts`
- **Imported or linked from:** `janco-admin/app/dashboard/finance/page.tsx`
- **Documentation:** Source header and inventory.

### `janco-admin/hooks/useJanitors.ts`

Provides the use janitors React hook for the admin application.

- **Why:** It shares stateful behavior across interface components.
- **Uses or links to:** `janco-admin/lib/api.ts`
- **Imported or linked from:** `janco-admin/app/dashboard/analytics/page.tsx`, `janco-admin/app/dashboard/janitors/page.tsx`
- **Documentation:** Source header and inventory.

### `janco-admin/hooks/useJobs.ts`

Provides the use jobs React hook for the admin application.

- **Why:** It shares stateful behavior across interface components.
- **Uses or links to:** `janco-admin/lib/api.ts`
- **Imported or linked from:** `janco-admin/app/dashboard/jobs/page.tsx`
- **Documentation:** Source header and inventory.

### `janco-admin/hooks/usePricing.ts`

Provides the use pricing React hook for the admin application.

- **Why:** It shares stateful behavior across interface components.
- **Uses or links to:** `janco-admin/lib/api.ts`
- **Imported or linked from:** `janco-admin/app/dashboard/pricing/page.tsx`
- **Documentation:** Source header and inventory.

### `janco-admin/hooks/useRatings.ts`

Provides the use ratings React hook for the admin application.

- **Why:** It shares stateful behavior across interface components.
- **Uses or links to:** `janco-admin/lib/api.ts`
- **Imported or linked from:** `janco-admin/app/dashboard/ratings/page.tsx`
- **Documentation:** Source header and inventory.

### `janco-admin/hooks/useStats.ts`

Provides the use stats React hook for the admin application.

- **Why:** It shares stateful behavior across interface components.
- **Uses or links to:** `janco-admin/lib/api.ts`
- **Imported or linked from:** `janco-admin/app/dashboard/analytics/page.tsx`, `janco-admin/app/dashboard/page.tsx`
- **Documentation:** Source header and inventory.

### `janco-admin/lib/api.ts`

Provides authenticated admin API requests and typed helpers for dashboard data.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** `janco-admin/app/login/page.tsx`, `janco-admin/lib/auth.ts`
- **Imported or linked from:** `janco-admin/app/dashboard/admins/page.tsx`, `janco-admin/app/dashboard/broadcast/page.tsx`, `janco-admin/app/dashboard/jobs/page.tsx`, `janco-admin/app/dashboard/pricing/page.tsx`, `janco-admin/components/charts/RevenueChart.tsx`, `janco-admin/hooks/useAdmins.ts`, `janco-admin/hooks/useBroadcast.ts`, `janco-admin/hooks/useCustomers.ts`, `janco-admin/hooks/useFinance.ts`, `janco-admin/hooks/useJanitors.ts`, `janco-admin/hooks/useJobs.ts`, `janco-admin/hooks/usePricing.ts`, `janco-admin/hooks/useRatings.ts`, `janco-admin/hooks/useStats.ts`
- **Documentation:** Source header and inventory.

### `janco-admin/lib/auth.ts`

Provides auth integration and shared functionality for the admin application.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** `janco-admin/app/login/page.tsx`
- **Imported or linked from:** `janco-admin/app/dashboard/admins/page.tsx`, `janco-admin/app/dashboard/finance/page.tsx`, `janco-admin/app/login/page.tsx`, `janco-admin/components/layout/Sidebar.tsx`, `janco-admin/lib/api.ts`
- **Documentation:** Source header and inventory.

### `janco-admin/lib/utils.ts`

Provides utils integration and shared functionality for the admin application.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `janco-admin/app/dashboard/admins/page.tsx`, `janco-admin/app/dashboard/analytics/page.tsx`, `janco-admin/app/dashboard/broadcast/page.tsx`, `janco-admin/app/dashboard/customers/page.tsx`, `janco-admin/app/dashboard/finance/page.tsx`, `janco-admin/app/dashboard/janitors/page.tsx`, `janco-admin/app/dashboard/jobs/page.tsx`, `janco-admin/app/dashboard/page.tsx`, `janco-admin/app/dashboard/pricing/page.tsx`, `janco-admin/app/dashboard/ratings/page.tsx`, `janco-admin/components/charts/RevenueChart.tsx`, `janco-admin/components/charts/ServicePieChart.tsx`, `janco-admin/components/layout/Sidebar.tsx`, `janco-admin/components/ui/Badge.tsx`, `janco-admin/components/ui/Skeleton.tsx`, `janco-admin/components/ui/SlideOver.tsx`, `janco-admin/components/ui/StatCard.tsx`
- **Documentation:** Source header and inventory.

### `janco-admin/next.config.ts`

Configures or provides next config functionality for the admin application.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `janco-admin/package-lock.json`

Locks installed package versions for the janco admin project.

- **Why:** It provides structured configuration or data to project tooling or the application.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `janco-admin/package.json`

Defines package configuration or structured data.

- **Why:** It provides structured configuration or data to project tooling or the application.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `janco-admin/postcss.config.mjs`

Configures or provides postcss config functionality for the admin application.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `janco-admin/proxy.ts`

Configures or provides proxy functionality for the admin application.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `janco-admin/public/file.svg`

Visual asset used for file.

- **Why:** It supplies a visual asset for the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `janco-admin/public/globe.svg`

Visual asset used for globe.

- **Why:** It supplies a visual asset for the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `janco-admin/public/next.svg`

Visual asset used for next.

- **Why:** It supplies a visual asset for the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `janco-admin/public/vercel.svg`

Visual asset used for vercel.

- **Why:** It supplies a visual asset for the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `janco-admin/public/window.svg`

Visual asset used for window.

- **Why:** It supplies a visual asset for the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `janco-admin/tsconfig.json`

Defines tsconfig configuration or structured data.

- **Why:** It provides structured configuration or data to project tooling or the application.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `render.yaml`

Configures the render deployment or local runtime.

- **Why:** It defines how this part of the project is built, run, or deployed.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `web/.env.example`

Documents configuration keys for the web application environment.

- **Why:** It shows which settings are needed without distributing private credentials.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `web/.gitignore`

Defines files excluded from Git tracking for this directory.

- **Why:** It keeps local or generated files out of the corresponding workspace operation.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `web/AGENTS.md`

Documents agents.

- **Why:** It provides written context for people working with the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `web/CLAUDE.md`

Documents claude.

- **Why:** It provides written context for people working with the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `web/README.md`

Documents readme.

- **Why:** It provides written context for people working with the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `web/ROUTE_PARITY.md`

Documents route parity.

- **Why:** It provides written context for people working with the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `web/app/about/page.tsx`

Defines the /about page for the customer and janitor PWA.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `web/app/book/page.tsx`, `web/components/SiteNav.tsx`
- **Imported or linked from:** `web/components/LandingPage.tsx` Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `web/app/auth/callback/page.tsx`

Defines the /auth/callback page for the customer and janitor PWA.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `web/components/AuthProvider.tsx`
- **Imported or linked from:** None statically identified. Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `web/app/book/_components/BookingProgress.tsx`

Displays the customer's progress through the booking steps.

- **Why:** Keeps the shared step labels and progress presentation together.
- **Uses or links to:** `web/app/book/_lib/bookingConstants.ts`
- **Imported or linked from:** `web/app/book/page.tsx`, `web/tests/booking-components.test.mjs`
- **Documentation:** Source header and inventory.

### `web/app/book/_components/BookingSummary.tsx`

Displays the server quote, booking navigation, and feedback.

- **Why:** Keeps quote and action presentation separate from workflow logic.
- **Uses or links to:** `web/app/book/_hooks/useBooking.ts`, `web/app/book/_lib/bookingConstants.ts`, `web/components/ActionRow.tsx`, `web/components/ToastProvider.tsx`, `web/lib/catalog.ts`
- **Imported or linked from:** `web/app/book/page.tsx`, `web/tests/booking-components.test.mjs`
- **Documentation:** Source header and inventory.

### `web/app/book/_components/ReviewStep.tsx`

Displays the booking review and available janitor choices.

- **Why:** Keeps review presentation separate from matching and submission logic.
- **Uses or links to:** `web/app/book/_hooks/useBooking.ts`
- **Imported or linked from:** `web/app/book/page.tsx`, `web/tests/booking-components.test.mjs`
- **Documentation:** Source header and inventory.

### `web/app/book/_components/ScheduleStep.tsx`

Collects booking schedule, service location, and optional gift recipient details.

- **Why:** Keeps the schedule form separate from persistence and booking submission.
- **Uses or links to:** `web/app/book/_hooks/useBooking.ts`
- **Imported or linked from:** `web/app/book/page.tsx`, `web/tests/booking-components.test.mjs`
- **Documentation:** Source header and inventory.

### `web/app/book/_components/ServiceStep.tsx`

Presents service selection and package inclusions for booking.

- **Why:** Keeps the service step independent from booking workflow state.
- **Uses or links to:** `web/app/book/_hooks/useBooking.ts`, `web/lib/catalog.ts`
- **Imported or linked from:** `web/app/book/page.tsx`, `web/tests/booking-components.test.mjs`
- **Documentation:** Source header and inventory.

### `web/app/book/_components/SpaceStep.tsx`

Collects room, scan, laundry, and extra details for a booking.

- **Why:** Isolates the space step while keeping the server as the pricing source.
- **Uses or links to:** `web/app/book/_hooks/useBooking.ts`, `web/lib/catalog.ts`
- **Imported or linked from:** `web/app/book/page.tsx`, `web/tests/booking-components.test.mjs`
- **Documentation:** Source header and inventory.

### `web/app/book/_hooks/useBooking.ts`

Manages booking draft state, server quotes, matching, and payment initiation.

- **Why:** Keeps booking workflow and side effects separate from its presentation components.
- **Uses or links to:** `web/app/book/_lib/bookingConstants.ts`, `web/components/AuthProvider.tsx`, `web/lib/api.ts`, `web/lib/catalog.ts`, `web/lib/forms.ts`, `web/lib/security.ts`, `web/lib/types.ts`
- **Imported or linked from:** `web/app/book/page.tsx` and the booking step and summary components.
- **Documentation:** Source header and inventory.

### `web/app/book/_lib/bookingConstants.ts`

Defines the booking flow's visible steps.

- **Why:** Keeps step navigation and progress display in sync.
- **Uses or links to:** None.
- **Imported or linked from:** `web/app/book/_hooks/useBooking.ts`, `web/app/book/_components/BookingProgress.tsx`, `web/app/book/_components/BookingSummary.tsx`
- **Documentation:** Source header and inventory.

### `web/app/book/page.tsx`

Guides customers through service details, gift recipients, scheduling, server quotes, and payment.

- **Why:** It composes the protected booking route from focused workflow and presentation components.
- **Uses or links to:** `web/app/book/_components/BookingProgress.tsx`, `web/app/book/_components/BookingSummary.tsx`, `web/app/book/_components/ReviewStep.tsx`, `web/app/book/_components/ScheduleStep.tsx`, `web/app/book/_components/ServiceStep.tsx`, `web/app/book/_components/SpaceStep.tsx`, `web/app/book/_hooks/useBooking.ts`, `web/components/MobileHeader.tsx`, `web/components/Protected.tsx`, `web/components/SiteNav.tsx`
- **Imported or linked from:** `web/app/about/page.tsx`, `web/app/nearby-janitors/page.tsx`, `web/app/portal/bookings/page.tsx`, `web/app/portal/page.tsx`, `web/app/pricing/page.tsx`, `web/app/room-scan/page.tsx`, `web/components/LandingPage.tsx`, `web/components/SiteNav.tsx` Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `web/app/forgot-password/page.tsx`

Defines the /forgot-password page for the customer and janitor PWA.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `web/app/login/page.tsx`, `web/components/SiteNav.tsx`, `web/components/ToastProvider.tsx`, `web/lib/api.ts`, `web/public/logo.png`
- **Imported or linked from:** `web/app/login/page.tsx` Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `web/app/global-error.tsx`

Configures or provides global error functionality for the customer and janitor PWA.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified. Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `web/app/globals.css`

Defines shared styles and visual tokens for the PWA.

- **Why:** It keeps the application’s styling consistent across screens.
- **Uses or links to:** `web/public/fonts/Chewy-Regular.ttf`, `web/public/fonts/Quicksand-Bold.ttf`, `web/public/fonts/Quicksand-Medium.ttf`, `web/public/fonts/Quicksand-Regular.ttf`
- **Imported or linked from:** `web/app/layout.tsx`
- **Documentation:** Source header and inventory.

### `web/app/janitor/notifications/page.tsx`

Defines the /janitor/notifications page for the customer and janitor PWA.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `web/app/portal/notifications/page.tsx`
- **Imported or linked from:** None statically identified. Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `web/app/janitor/page.tsx`

Shows janitor availability, earnings, trust information, and assigned job actions.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `web/app/janitor/profile/page.tsx`, `web/app/janitor/schedule/page.tsx`, `web/components/ActionRow.tsx`, `web/components/LoadingState.tsx`, `web/components/MobileHeader.tsx`, `web/components/Protected.tsx`, `web/components/SiteNav.tsx`, `web/components/ToastProvider.tsx`, `web/lib/api.ts`, `web/lib/catalog.ts`, `web/lib/types.ts`
- **Imported or linked from:** `web/components/ProfileScreen.tsx` Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `web/app/janitor/profile/page.tsx`

Defines the /janitor/profile page for the customer and janitor PWA.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `web/components/AuthProvider.tsx`, `web/components/MobileHeader.tsx`, `web/components/ProfileScreen.tsx`, `web/components/Protected.tsx`, `web/components/SiteNav.tsx`, `web/lib/api.ts`, `web/lib/types.ts`
- **Imported or linked from:** `web/app/janitor/page.tsx` Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `web/app/janitor/register/page.tsx`

Defines the /janitor/register page for the customer and janitor PWA.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `web/app/janitor/status/page.tsx`, `web/components/MobileHeader.tsx`, `web/components/Protected.tsx`, `web/components/SiteNav.tsx`, `web/components/ToastProvider.tsx`, `web/lib/api.ts`, `web/lib/forms.ts`
- **Imported or linked from:** `web/components/LandingPage.tsx`, `web/components/ProfileScreen.tsx` Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `web/app/janitor/schedule/page.tsx`

Defines the /janitor/schedule page for the customer and janitor PWA.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `web/components/LoadingState.tsx`, `web/components/MobileHeader.tsx`, `web/components/Protected.tsx`, `web/components/SiteNav.tsx`, `web/components/ToastProvider.tsx`, `web/lib/api.ts`, `web/lib/catalog.ts`, `web/lib/types.ts`
- **Imported or linked from:** `web/app/janitor/page.tsx` Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `web/app/janitor/status/page.tsx`

Defines the /janitor/status page for the customer and janitor PWA.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `web/app/janitor/verification/page.tsx`, `web/components/MobileHeader.tsx`, `web/components/Protected.tsx`, `web/components/SiteNav.tsx`
- **Imported or linked from:** `web/app/janitor/register/page.tsx` Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `web/app/janitor/verification/page.tsx`

Collects janitor ID details and a camera selfie for provider-backed verification.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `web/components/ActionRow.tsx`, `web/components/LoadingState.tsx`, `web/components/MobileHeader.tsx`, `web/components/Protected.tsx`, `web/components/SiteNav.tsx`, `web/components/ToastProvider.tsx`, `web/lib/api.ts`
- **Imported or linked from:** `web/app/janitor/status/page.tsx`, `web/components/ProfileScreen.tsx` Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `web/app/layout.tsx`

Defines the / shared layout for the customer and janitor PWA.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `web/app/globals.css`, `web/components/AuthProvider.tsx`, `web/components/PwaChrome.tsx`, `web/components/ServiceWorkerRegister.tsx`, `web/components/ToastProvider.tsx`, `web/components/WebTheme.tsx`
- **Imported or linked from:** None statically identified. Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `web/app/legal/privacy/page.tsx`

Defines the /legal/privacy page for the customer and janitor PWA.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `web/components/LegalDocument.tsx`
- **Imported or linked from:** None statically identified. Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `web/app/legal/terms/page.tsx`

Defines the /legal/terms page for the customer and janitor PWA.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `web/components/LegalDocument.tsx`
- **Imported or linked from:** `web/components/ProfileScreen.tsx` Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `web/app/login/page.tsx`

Defines the /login page for the customer and janitor PWA.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `web/app/forgot-password/page.tsx`, `web/app/registration/page.tsx`, `web/components/AuthProvider.tsx`, `web/components/SiteNav.tsx`, `web/components/ToastProvider.tsx`, `web/lib/api.ts`, `web/public/logo.png`
- **Imported or linked from:** `web/app/forgot-password/page.tsx`, `web/components/LandingPage.tsx`, `web/components/ProfileScreen.tsx`, `web/components/Protected.tsx`, `web/components/SiteNav.tsx` Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `web/app/manifest.webmanifest`

Defines manifest configuration or structured data.

- **Why:** It provides structured configuration or data to project tooling or the application.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified. Framework-discovered Next.js entry point.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `web/app/nearby-janitors/page.tsx`

Defines the /nearby-janitors page for the customer and janitor PWA.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `web/app/book/page.tsx`, `web/components/MobileHeader.tsx`, `web/components/Protected.tsx`, `web/components/SiteNav.tsx`, `web/lib/api.ts`, `web/lib/types.ts`
- **Imported or linked from:** None statically identified. Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `web/app/offline/page.tsx`

Defines the /offline page for the customer and janitor PWA.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `web/app/portal/page.tsx`
- **Imported or linked from:** None statically identified. Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `web/app/page.tsx`

Defines the / page for the customer and janitor PWA.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `web/components/LandingPage.tsx`
- **Imported or linked from:** None statically identified. Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `web/app/payment/callback/page.tsx`

Defines the /payment/callback page for the customer and janitor PWA.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `web/app/portal/page.tsx`, `web/components/MobileHeader.tsx`, `web/lib/api.ts`
- **Imported or linked from:** None statically identified. Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `web/app/portal/bookings/page.tsx`

Defines the /portal/bookings page for the customer and janitor PWA.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `web/app/book/page.tsx`, `web/components/MobileHeader.tsx`, `web/components/Protected.tsx`, `web/components/SiteNav.tsx`, `web/lib/api.ts`, `web/lib/catalog.ts`, `web/lib/types.ts`
- **Imported or linked from:** `web/components/ProfileScreen.tsx` Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `web/app/portal/chat/[jobId]/page.tsx`

Shows job messages and disables sending after a job is completed.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `web/components/MobileHeader.tsx`, `web/components/Protected.tsx`, `web/components/SiteNav.tsx`, `web/components/ToastProvider.tsx`, `web/lib/api.ts`, `web/lib/forms.ts`, `web/lib/offline.ts`, `web/lib/types.ts`
- **Imported or linked from:** None statically identified. Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `web/app/portal/jobs/[id]/page.tsx`

Shows a booking’s progress, details, live arrival, support, and role-appropriate actions.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `web/components/ActionRow.tsx`, `web/components/AuthProvider.tsx`, `web/components/LoadingState.tsx`, `web/components/MobileHeader.tsx`, `web/components/Protected.tsx`, `web/components/SiteNav.tsx`, `web/components/ToastProvider.tsx`, `web/lib/api.ts`, `web/lib/catalog.ts`, `web/lib/types.ts`
- **Imported or linked from:** None statically identified. Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `web/app/portal/notifications/page.tsx`

Defines the /portal/notifications page for the customer and janitor PWA.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `web/components/MobileHeader.tsx`, `web/components/Protected.tsx`, `web/components/SiteNav.tsx`, `web/components/ToastProvider.tsx`, `web/lib/api.ts`, `web/lib/push.ts`
- **Imported or linked from:** `web/app/janitor/notifications/page.tsx`, `web/app/portal/page.tsx` Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `web/app/portal/page.tsx`

Shows the customer home, available services, gift booking entry, and bookings.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `web/app/book/page.tsx`, `web/app/portal/notifications/page.tsx`, `web/app/portal/profile/page.tsx`, `web/components/AuthProvider.tsx`, `web/components/LoadingState.tsx`, `web/components/MobileHeader.tsx`, `web/components/Protected.tsx`, `web/components/SiteNav.tsx`, `web/components/ToastProvider.tsx`, `web/lib/api.ts`, `web/lib/catalog.ts`, `web/lib/types.ts`
- **Imported or linked from:** `web/app/offline/page.tsx`, `web/app/payment/callback/page.tsx`, `web/app/registration/page.tsx` Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `web/app/portal/profile/page.tsx`

Defines the /portal/profile page for the customer and janitor PWA.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `web/components/MobileHeader.tsx`, `web/components/ProfileScreen.tsx`, `web/components/Protected.tsx`, `web/components/SiteNav.tsx`
- **Imported or linked from:** `web/app/portal/page.tsx` Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `web/app/portal/rate/[id]/page.tsx`

Lets the booking customer rate a completed job after checking eligibility.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `web/components/AuthProvider.tsx`, `web/components/LoadingState.tsx`, `web/components/MobileHeader.tsx`, `web/components/Protected.tsx`, `web/components/SiteNav.tsx`, `web/components/ToastProvider.tsx`, `web/lib/api.ts`
- **Imported or linked from:** None statically identified. Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `web/app/price-estimate/page.tsx`

Defines the /price-estimate page for the customer and janitor PWA.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `web/components/MobileHeader.tsx`, `web/components/Protected.tsx`, `web/components/SiteNav.tsx`, `web/components/ToastProvider.tsx`, `web/lib/api.ts`, `web/lib/catalog.ts`, `web/lib/types.ts`
- **Imported or linked from:** None statically identified. Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `web/app/pricing/page.tsx`

Defines the /pricing page for the customer and janitor PWA.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `web/app/book/page.tsx`, `web/components/SiteNav.tsx`, `web/lib/api.ts`, `web/lib/catalog.ts`, `web/lib/types.ts`
- **Imported or linked from:** None statically identified. Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `web/app/registration/page.tsx`

Defines the /registration page for the customer and janitor PWA.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `web/app/portal/page.tsx`, `web/components/AuthProvider.tsx`, `web/components/MobileHeader.tsx`, `web/components/Protected.tsx`, `web/components/SiteNav.tsx`, `web/components/ToastProvider.tsx`, `web/lib/api.ts`, `web/lib/forms.ts`
- **Imported or linked from:** `web/app/login/page.tsx`, `web/components/Protected.tsx` Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `web/app/room-scan/page.tsx`

Defines the /room-scan page for the customer and janitor PWA.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `web/app/book/page.tsx`, `web/components/MobileHeader.tsx`, `web/components/Protected.tsx`, `web/components/SiteNav.tsx`, `web/components/ToastProvider.tsx`, `web/lib/api.ts`, `web/lib/types.ts`
- **Imported or linked from:** `web/components/LandingPage.tsx` Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `web/app/services/page.tsx`

Defines the /services page for the customer and janitor PWA.

- **Why:** It keeps business workflows separate from HTTP handlers.
- **Uses or links to:** `web/components/SiteNav.tsx`, `web/lib/api.ts`, `web/lib/catalog.ts`, `web/lib/types.ts`
- **Imported or linked from:** None statically identified. Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `web/app/update-password/page.tsx`

Defines the /update-password page for the customer and janitor PWA.

- **Why:** It makes this interface available through the application router.
- **Uses or links to:** `web/components/AuthProvider.tsx`, `web/components/MobileHeader.tsx`, `web/components/Protected.tsx`, `web/components/SiteNav.tsx`, `web/components/ToastProvider.tsx`, `web/lib/api.ts`
- **Imported or linked from:** `web/components/ProfileScreen.tsx` Framework-discovered Next.js entry point.
- **Documentation:** Source header and inventory.

### `web/components/ActionRow.tsx`

Provides the action row interface component for the customer and janitor PWA.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `web/app/book/_components/BookingSummary.tsx`, `web/app/janitor/page.tsx`, `web/app/janitor/verification/page.tsx`, `web/app/portal/jobs/[id]/page.tsx`, `web/components/ProfileScreen.tsx`
- **Documentation:** Source header and inventory.

### `web/components/AuthProvider.tsx`

Restores and shares authenticated session and profile state with PWA screens.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** `web/lib/api.ts`, `web/lib/offline.ts`, `web/lib/types.ts`
- **Imported or linked from:** `web/app/auth/callback/page.tsx`, `web/app/book/_hooks/useBooking.ts`, `web/app/janitor/profile/page.tsx`, `web/app/layout.tsx`, `web/app/login/page.tsx`, `web/app/portal/jobs/[id]/page.tsx`, `web/app/portal/page.tsx`, `web/app/portal/rate/[id]/page.tsx`, `web/app/registration/page.tsx`, `web/app/update-password/page.tsx`, `web/components/LegalDocument.tsx`, `web/components/MobileHeader.tsx`, `web/components/ProfileScreen.tsx`, `web/components/Protected.tsx`, `web/components/SiteNav.tsx`
- **Documentation:** Source header and inventory.

### `web/components/JanitorBottomNav.tsx`

Provides the janitor bottom nav interface component for the customer and janitor PWA.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `web/components/SiteNav.tsx`
- **Documentation:** Source header and inventory.

### `web/components/JanitorPreview.tsx`

Provides the janitor preview interface component for the customer and janitor PWA.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** `web/lib/api.ts`, `web/lib/types.ts`
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `web/components/LandingPage.tsx`

Renders the public JANCO landing page, service information, pricing, and waitlist entry points.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** `web/app/about/page.tsx`, `web/app/book/page.tsx`, `web/app/janitor/register/page.tsx`, `web/app/login/page.tsx`, `web/app/room-scan/page.tsx`, `web/components/MotionVacuum.tsx`, `web/components/WaitlistModal.tsx`, `web/lib/api.ts`, `web/lib/catalog.ts`, `web/lib/types.ts`, `web/public/janco-housekeeping-hero.png`, `web/public/logo.png`
- **Imported or linked from:** `web/app/page.tsx`
- **Documentation:** Source header and inventory.

### `web/components/LegalDocument.tsx`

Provides the legal document interface component for the customer and janitor PWA.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** `web/components/AuthProvider.tsx`, `web/components/LoadingState.tsx`, `web/components/MobileHeader.tsx`, `web/components/SiteNav.tsx`, `web/components/ToastProvider.tsx`, `web/lib/api.ts`
- **Imported or linked from:** `web/app/legal/privacy/page.tsx`, `web/app/legal/terms/page.tsx`
- **Documentation:** Source header and inventory.

### `web/components/LoadingState.tsx`

Provides the loading state interface component for the customer and janitor PWA.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `web/app/janitor/page.tsx`, `web/app/janitor/schedule/page.tsx`, `web/app/janitor/verification/page.tsx`, `web/app/portal/jobs/[id]/page.tsx`, `web/app/portal/page.tsx`, `web/app/portal/rate/[id]/page.tsx`, `web/components/LegalDocument.tsx`, `web/components/Protected.tsx`
- **Documentation:** Source header and inventory.

### `web/components/MobileHeader.tsx`

Renders the shared mobile title bar and role-aware back navigation.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** `web/components/AuthProvider.tsx`
- **Imported or linked from:** `web/app/book/page.tsx`, `web/app/janitor/page.tsx`, `web/app/janitor/profile/page.tsx`, `web/app/janitor/register/page.tsx`, `web/app/janitor/schedule/page.tsx`, `web/app/janitor/status/page.tsx`, `web/app/janitor/verification/page.tsx`, `web/app/nearby-janitors/page.tsx`, `web/app/payment/callback/page.tsx`, `web/app/portal/bookings/page.tsx`, `web/app/portal/chat/[jobId]/page.tsx`, `web/app/portal/jobs/[id]/page.tsx`, `web/app/portal/notifications/page.tsx`, `web/app/portal/page.tsx`, `web/app/portal/profile/page.tsx`, `web/app/portal/rate/[id]/page.tsx`, `web/app/price-estimate/page.tsx`, `web/app/registration/page.tsx`, `web/app/room-scan/page.tsx`, `web/app/update-password/page.tsx`, `web/components/LegalDocument.tsx`
- **Documentation:** Source header and inventory.

### `web/components/MotionVacuum.tsx`

Provides the motion vacuum interface component for the customer and janitor PWA.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `web/components/LandingPage.tsx`
- **Documentation:** Source header and inventory.

### `web/components/ProfileScreen.tsx`

Renders shared customer and janitor account details, editing, location, and account actions.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** `web/app/janitor/page.tsx`, `web/app/janitor/register/page.tsx`, `web/app/janitor/verification/page.tsx`, `web/app/legal/terms/page.tsx`, `web/app/login/page.tsx`, `web/app/portal/bookings/page.tsx`, `web/app/update-password/page.tsx`, `web/components/ActionRow.tsx`, `web/components/AuthProvider.tsx`, `web/components/ToastProvider.tsx`, `web/components/WebTheme.tsx`, `web/lib/api.ts`, `web/lib/types.ts`
- **Imported or linked from:** `web/app/janitor/profile/page.tsx`, `web/app/portal/profile/page.tsx`
- **Documentation:** Source header and inventory.

### `web/components/Protected.tsx`

Guards PWA routes during session restoration, registration, and role checks.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** `web/app/login/page.tsx`, `web/app/registration/page.tsx`, `web/components/AuthProvider.tsx`, `web/components/LoadingState.tsx`
- **Imported or linked from:** `web/app/book/page.tsx`, `web/app/janitor/page.tsx`, `web/app/janitor/profile/page.tsx`, `web/app/janitor/register/page.tsx`, `web/app/janitor/schedule/page.tsx`, `web/app/janitor/status/page.tsx`, `web/app/janitor/verification/page.tsx`, `web/app/nearby-janitors/page.tsx`, `web/app/portal/bookings/page.tsx`, `web/app/portal/chat/[jobId]/page.tsx`, `web/app/portal/jobs/[id]/page.tsx`, `web/app/portal/notifications/page.tsx`, `web/app/portal/page.tsx`, `web/app/portal/profile/page.tsx`, `web/app/portal/rate/[id]/page.tsx`, `web/app/price-estimate/page.tsx`, `web/app/registration/page.tsx`, `web/app/room-scan/page.tsx`, `web/app/update-password/page.tsx`
- **Documentation:** Source header and inventory.

### `web/components/PwaChrome.tsx`

Displays PWA network, install, and update controls and starts offline queue replay.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** `web/components/ToastProvider.tsx`, `web/lib/api.ts`, `web/lib/offline.ts`
- **Imported or linked from:** `web/app/layout.tsx`
- **Documentation:** Source header and inventory.

### `web/components/ServiceWorkerRegister.tsx`

Provides the service worker register interface component for the customer and janitor PWA.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `web/app/layout.tsx`
- **Documentation:** Source header and inventory.

### `web/components/SiteNav.tsx`

Provides the site nav interface component for the customer and janitor PWA.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** `web/app/book/page.tsx`, `web/app/login/page.tsx`, `web/components/AuthProvider.tsx`, `web/components/JanitorBottomNav.tsx`
- **Imported or linked from:** `web/app/about/page.tsx`, `web/app/book/page.tsx`, `web/app/forgot-password/page.tsx`, `web/app/janitor/page.tsx`, `web/app/janitor/profile/page.tsx`, `web/app/janitor/register/page.tsx`, `web/app/janitor/schedule/page.tsx`, `web/app/janitor/status/page.tsx`, `web/app/janitor/verification/page.tsx`, `web/app/login/page.tsx`, `web/app/nearby-janitors/page.tsx`, `web/app/portal/bookings/page.tsx`, `web/app/portal/chat/[jobId]/page.tsx`, `web/app/portal/jobs/[id]/page.tsx`, `web/app/portal/notifications/page.tsx`, `web/app/portal/page.tsx`, `web/app/portal/profile/page.tsx`, `web/app/portal/rate/[id]/page.tsx`, `web/app/price-estimate/page.tsx`, `web/app/pricing/page.tsx`, `web/app/registration/page.tsx`, `web/app/room-scan/page.tsx`, `web/app/services/page.tsx`, `web/app/update-password/page.tsx`, `web/components/LegalDocument.tsx`
- **Documentation:** Source header and inventory.

### `web/components/ToastProvider.tsx`

Displays dismissible, accessible success, error, and information toasts across the PWA.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `web/app/book/_components/BookingSummary.tsx`, `web/app/forgot-password/page.tsx`, `web/app/janitor/page.tsx`, `web/app/janitor/register/page.tsx`, `web/app/janitor/schedule/page.tsx`, `web/app/janitor/verification/page.tsx`, `web/app/layout.tsx`, `web/app/login/page.tsx`, `web/app/portal/chat/[jobId]/page.tsx`, `web/app/portal/jobs/[id]/page.tsx`, `web/app/portal/notifications/page.tsx`, `web/app/portal/page.tsx`, `web/app/portal/rate/[id]/page.tsx`, `web/app/price-estimate/page.tsx`, `web/app/registration/page.tsx`, `web/app/room-scan/page.tsx`, `web/app/update-password/page.tsx`, `web/components/LegalDocument.tsx`, `web/components/ProfileScreen.tsx`, `web/components/PwaChrome.tsx`, `web/tests/booking-components.test.mjs`
- **Documentation:** Source header and inventory.

### `web/components/WaitlistModal.tsx`

Provides the waitlist modal interface component for the customer and janitor PWA.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** `web/lib/api.ts`
- **Imported or linked from:** `web/components/LandingPage.tsx`
- **Documentation:** Source header and inventory.

### `web/components/WebTheme.tsx`

Provides the web theme interface component for the customer and janitor PWA.

- **Why:** It keeps shared interface behavior reusable and consistent.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `web/app/layout.tsx`, `web/components/ProfileScreen.tsx`
- **Documentation:** Source header and inventory.

### `web/eslint.config.mjs`

Configures or provides eslint config functionality for the customer and janitor PWA.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `web/lib/api.ts`

Provides authenticated browser requests, session refresh, error messages, and PWA API contracts.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** `web/lib/catalog.ts`, `web/lib/offline.ts`, `web/lib/security.ts`, `web/lib/types.ts`
- **Imported or linked from:** `web/app/book/_hooks/useBooking.ts`, `web/app/forgot-password/page.tsx`, `web/app/janitor/page.tsx`, `web/app/janitor/profile/page.tsx`, `web/app/janitor/register/page.tsx`, `web/app/janitor/schedule/page.tsx`, `web/app/janitor/verification/page.tsx`, `web/app/login/page.tsx`, `web/app/nearby-janitors/page.tsx`, `web/app/payment/callback/page.tsx`, `web/app/portal/bookings/page.tsx`, `web/app/portal/chat/[jobId]/page.tsx`, `web/app/portal/jobs/[id]/page.tsx`, `web/app/portal/notifications/page.tsx`, `web/app/portal/page.tsx`, `web/app/portal/rate/[id]/page.tsx`, `web/app/price-estimate/page.tsx`, `web/app/pricing/page.tsx`, `web/app/registration/page.tsx`, `web/app/room-scan/page.tsx`, `web/app/services/page.tsx`, `web/app/update-password/page.tsx`, `web/components/AuthProvider.tsx`, `web/components/JanitorPreview.tsx`, `web/components/LandingPage.tsx`, `web/components/LegalDocument.tsx`, `web/components/ProfileScreen.tsx`, `web/components/PwaChrome.tsx`, `web/components/WaitlistModal.tsx`, `web/lib/push.ts`
- **Backend API routes:** `backend/app/routes/auth_routes.py`, `backend/app/routes/booking_routes.py`, `backend/app/routes/chat_routes.py`, `backend/app/routes/janitor_routes.py`, `backend/app/routes/location_routes.py`, `backend/app/routes/payment_routes.py`, `backend/app/routes/pricing_routes.py`, `backend/app/routes/rating_routes.py`, `backend/app/routes/recurring_routes.py`, `backend/app/routes/room_scan_routes.py`, `backend/app/routes/service_routes.py`, `backend/app/routes/verification_routes.py`.
- **Documentation:** Source header and inventory.

### `web/lib/catalog.ts`

Defines PWA catalog display fallbacks, service lookup, and currency formatting.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** `web/lib/types.ts`
- **Imported or linked from:** `web/app/book/_components/BookingSummary.tsx`, `web/app/book/_components/ServiceStep.tsx`, `web/app/book/_components/SpaceStep.tsx`, `web/app/book/_hooks/useBooking.ts`, `web/app/janitor/page.tsx`, `web/app/janitor/schedule/page.tsx`, `web/app/portal/bookings/page.tsx`, `web/app/portal/jobs/[id]/page.tsx`, `web/app/portal/page.tsx`, `web/app/price-estimate/page.tsx`, `web/app/pricing/page.tsx`, `web/app/services/page.tsx`, `web/components/LandingPage.tsx`, `web/lib/api.ts`
- **Documentation:** Source header and inventory.

### `web/lib/forms.ts`

Provides forms integration and shared functionality for the customer and janitor PWA.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `web/app/book/_hooks/useBooking.ts`, `web/app/janitor/register/page.tsx`, `web/app/portal/chat/[jobId]/page.tsx`, `web/app/registration/page.tsx`
- **Documentation:** Source header and inventory.

### `web/lib/offline.ts`

Manages subject-scoped offline reads and replay of permitted queued chat mutations.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** `web/lib/security.ts`
- **Imported or linked from:** `web/app/portal/chat/[jobId]/page.tsx`, `web/components/AuthProvider.tsx`, `web/components/PwaChrome.tsx`, `web/lib/api.ts`
- **Documentation:** Source header and inventory.

### `web/lib/push.ts`

Provides push integration and shared functionality for the customer and janitor PWA.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** `web/lib/api.ts`
- **Imported or linked from:** `web/app/portal/notifications/page.tsx`
- **Documentation:** Source header and inventory.

### `web/lib/security.ts`

Validates navigation and Paystack URLs and provides browser security helpers.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `web/app/book/_hooks/useBooking.ts`, `web/lib/api.ts`, `web/lib/offline.ts`
- **Documentation:** Source header and inventory.

### `web/lib/types.ts`

Defines TypeScript contracts for profiles, bookings, quotes, janitors, chat, and PWA services.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `web/app/book/_hooks/useBooking.ts`, `web/app/janitor/page.tsx`, `web/app/janitor/profile/page.tsx`, `web/app/janitor/schedule/page.tsx`, `web/app/nearby-janitors/page.tsx`, `web/app/portal/bookings/page.tsx`, `web/app/portal/chat/[jobId]/page.tsx`, `web/app/portal/jobs/[id]/page.tsx`, `web/app/portal/page.tsx`, `web/app/price-estimate/page.tsx`, `web/app/pricing/page.tsx`, `web/app/room-scan/page.tsx`, `web/app/services/page.tsx`, `web/components/AuthProvider.tsx`, `web/components/JanitorPreview.tsx`, `web/components/LandingPage.tsx`, `web/components/ProfileScreen.tsx`, `web/lib/api.ts`, `web/lib/catalog.ts`
- **Documentation:** Source header and inventory.

### `web/next.config.ts`

Configures or provides next config functionality for the customer and janitor PWA.

- **Why:** It groups this functionality for reuse or execution within the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Source header and inventory.

### `web/package-lock.json`

Locks installed package versions for the web project.

- **Why:** It provides structured configuration or data to project tooling or the application.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `web/package.json`

Defines package configuration or structured data.

- **Why:** It provides structured configuration or data to project tooling or the application.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `web/public/fonts/Chewy-Regular.ttf`

Font asset providing chewy regular typography.

- **Why:** It supplies a bundled font for consistent typography.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `web/app/globals.css`
- **Documentation:** Inventory only; file format or existing document is preserved.

### `web/public/fonts/Quicksand-Bold.ttf`

Font asset providing quicksand bold typography.

- **Why:** It supplies a bundled font for consistent typography.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `web/app/globals.css`
- **Documentation:** Inventory only; file format or existing document is preserved.

### `web/public/fonts/Quicksand-Medium.ttf`

Font asset providing quicksand medium typography.

- **Why:** It supplies a bundled font for consistent typography.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `web/app/globals.css`
- **Documentation:** Inventory only; file format or existing document is preserved.

### `web/public/fonts/Quicksand-Regular.ttf`

Font asset providing quicksand regular typography.

- **Why:** It supplies a bundled font for consistent typography.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `web/app/globals.css`
- **Documentation:** Inventory only; file format or existing document is preserved.

### `web/public/icon.svg`

Visual asset used for icon.

- **Why:** It supplies a visual asset for the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `web/public/janco-housekeeping-hero.png`

Visual asset used for janco housekeeping hero.

- **Why:** It supplies a visual asset for the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `web/components/LandingPage.tsx`
- **Documentation:** Inventory only; file format or existing document is preserved.

### `web/public/logo.png`

Visual asset used for logo.

- **Why:** It supplies a visual asset for the project.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** `web/app/forgot-password/page.tsx`, `web/app/login/page.tsx`, `web/components/LandingPage.tsx`
- **Documentation:** Inventory only; file format or existing document is preserved.

### `web/public/sw.js`

Provides the PWA service worker for offline assets, updates, and browser notifications.

- **Why:** It supports the installable application when network or notification events occur.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified. Browser service worker entry point.
- **Documentation:** Source header and inventory.

### `web/tests/booking-components.test.mjs`

Exercises booking step and quote rendering with representative inputs.

- **Why:** Protects booking presentation while workflow and UI components evolve.
- **Uses or links to:** The booking components, shared toast provider, React server rendering, and the TypeScript compiler.
- **Imported or linked from:** The `npm test` script in `web/package.json`.
- **Documentation:** Source header and inventory.

### `web/tsconfig.json`

Defines tsconfig configuration or structured data.

- **Why:** It provides structured configuration or data to project tooling or the application.
- **Uses or links to:** None statically identified.
- **Imported or linked from:** None statically identified.
- **Documentation:** Inventory only; file format or existing document is preserved.

### `docs/file-inventory.md`

Maintains the workspace file and direct-dependency inventory.

- **Uses:** Repository source and configuration metadata.
- **Direct dependents:** `README.md`; maintainers reviewing or updating file documentation.
- **Documentation:** This inventory entry.
