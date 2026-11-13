# JANCO

JANCO is a cleaning-services platform with an Expo mobile app, a customer and
janitor progressive web app (PWA), a separate admin dashboard, and a shared
FastAPI backend. The backend owns booking, pricing, payment, and authorization
rules; the web and mobile clients are separate user interfaces.

## Repository layout

| Directory        | Purpose                                                                      |
| ---------------- | ---------------------------------------------------------------------------- |
| `backend/`     | FastAPI API, PostgreSQL repositories, business logic, migrations, and tests  |
| `frontend/`    | Expo / React Native mobile application                                       |
| `web/`         | Next.js customer and janitor PWA and public landing page                     |
| `janco-admin/` | Separate Next.js admin dashboard                                             |
| `docs/`        | Project documentation, including the [file inventory](docs/file-inventory.md) |

The PWA has a service catalog, booking and gift-booking flows, price quotes,
room-scan entry points, job history, chat, customer profiles, and janitor
workflows. Provider-backed features such as payments, identity verification,
notifications, and geocoding require their own configuration and testing.

## Prerequisites

- Node.js and npm compatible with the versions in each app's `package.json`
  and lockfile.
- Python and pip for the backend, and an accessible PostgreSQL database.
- Redis is optional for local development. Docker Compose runs Redis alongside
  the API but does **not** provide PostgreSQL.
- A separate set of development credentials for external providers when testing
  integrations. Never commit actual credentials or identity data.

## Run locally

Use separate terminals for the API and each client you need.
The copy commands below are for first-time setup; do not overwrite an existing
environment file containing your configuration.

### 1. Backend API

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
cp .env.example .env
uvicorn app.main:app --reload
```

Edit `backend/.env` before starting: at minimum provide `DATABASE_URL`
and a strong, unique `JWT_SECRET`. Generate a secret with
`python -c "import secrets; print(secrets.token_hex(32))"`. The example
database URL and keys are placeholders. Add the exact browser origins you use
to `CORS_ORIGINS` (for example, `http://localhost:3001` for the PWA).
The suggested `.venv` directory is not currently covered by the backend's
ignore rules; keep it out of commits or configure a local Git exclusion.

The API normally runs at `http://127.0.0.1:8000`. Interactive API
documentation is at `/docs`, and `/health` is a basic health endpoint.
On startup the API connects to PostgreSQL and runs its schema initialization
and migrations; use a dedicated development database and review
[`backend/app/db/migrations.py`](backend/app/db/migrations.py) before pointing
it at an existing database.

To use Docker instead, configure `backend/.env` and run
`docker compose up --build` from the repository root. The Compose stack uses
the configured external PostgreSQL database and provides its own Redis.

### 2. Customer and janitor PWA

```bash
cd web
npm ci
cp .env.example .env.local
```

Set `NEXT_PUBLIC_API_URL=http://localhost:8000/v1` in
`web/.env.local` for the local API; the example file contains a placeholder
production URL. Set `NEXT_PUBLIC_VAPID_PUBLIC_KEY` only when browser push is
configured.

```bash
npm run dev -- -p 3001
```

Open `http://localhost:3001`. The public landing page is at `/`;
authenticated customer and janitor routes include `/portal` and `/janitor`.
See [web/README.md](web/README.md) for PWA details.

The booking route is composed in [`web/app/book/page.tsx`](web/app/book/page.tsx).
Its `_components/` directory contains the individual steps, progress, and quote
summary; `_hooks/useBooking.ts` manages the booking workflow and `_lib/` holds
shared step constants. Pricing totals come from backend quotes.

### 3. Expo mobile app

```bash
cd frontend
npm ci
EXPO_PUBLIC_API_URL=http://YOUR_REACHABLE_HOST:8000/v1 \
EXPO_PUBLIC_WS_URL=ws://YOUR_REACHABLE_HOST:8000/v1 \
npm start
```

Replace `YOUR_REACHABLE_HOST` with a host the device or emulator can reach.
For a physical phone, start the backend on a reachable interface
(`uvicorn app.main:app --host 0.0.0.0 --reload`) and use the development
machine's LAN address. The Expo `npm run dev` shortcut uses macOS
`ipconfig getifaddr en0`; use the explicit variables above on other setups.
Use HTTPS/WSS for deployed environments.

### 4. Admin dashboard

```bash
cd janco-admin
npm ci
NEXT_PUBLIC_API_URL=http://localhost:8000 API_URL=http://localhost:8000 
npm run dev
```

The admin client expects the backend origin **without** `/v1`; it adds the
API paths itself. Its default port is 3000. Admin access requires an authorized
account. 

## Configuration and integrations

Use [`backend/.env.example`](backend/.env.example) and
[`web/.env.example`](web/.env.example) as configuration references.
Never put backend secrets in `NEXT_PUBLIC_*` or `EXPO_PUBLIC_*` variables:
these values are included in client bundles.

- **Database and sessions:** configure PostgreSQL, JWT signing, CORS, and the
  browser refresh-cookie settings for the deployment's origins and HTTPS setup.
- **Payments:** configure Paystack keys, webhook verification, and callback
  origins. Test payment initialization and recovery with test credentials.
- **Verification:** configure Dojah for provider-backed NIN/BVN and selfie
  verification; see the template for mock and environment settings. Validate
  provider and webhook behavior in staging before production.
- **Notifications and location:** configure VAPID keys for browser push,
  Expo/Termii settings as applicable, and geocoding credentials when required.
- **Operations:** Redis supports shared rate limiting, caching, and pub/sub;
  Sentry is optional and requires its SDK to be installed if enabled.

## Tests and checks

Run commands in the indicated directories:

```bash
# Backend
cd backend
python -m pytest -q
```

```bash
# PWA
cd web
npm test
npm run typecheck
npm run lint
npm run build
```

```bash
# Admin
cd janco-admin
npm run lint
npm run build
```

Some integration tests and end-to-end workflows require a configured database,
external services, or a browser. A successful build alone does not verify
Paystack, identity verification, offline recovery, accessibility, or a
production deployment.

## Release and security

The API, PWA, and admin are deployed separately with environment-specific settings,
HTTPS, restricted CORS origins, monitored health checks, and a tested rollback.
Before push to production verify database migrations and backups, role permissions, payment and webhook recovery, verification-provider behavior, PWA installability and
offline behavior, and staging end-to-end flows. Do not assume a feature is production-ready solely because its route or UI exists

Additional deployment notes are in [RENDER_BLUEPRINT.md](RENDER_BLUEPRINT.md).
File purposes and dependency relationships are documented in
[docs/file-inventory.md](docs/file-inventory.md).

## Existing project notes

The notes below are retained for follow-up;  Do not use or share credentials
recorded in repository documentation.

todo

* **Backend envs** : set `DOJAH_MOCK=false` and populate [DOJAH_APP_ID](<vscode-file://vscode-app/Applications/Visual%20Studio%20Code.app/Contents/Resources/app/out/vs/code/electron-browser/workbench/workbench.html>) / [DOJAH_SECRET](<vscode-file://vscode-app/Applications/Visual%20Studio%20Code.app/Contents/Resources/app/out/vs/code/electron-browser/workbench/workbench.html>) / [DOJAH_BASE_URL](<vscode-file://vscode-app/Applications/Visual%20Studio%20Code.app/Contents/Resources/app/out/vs/code/electron-browser/workbench/workbench.html>) (see [.env.example](<vscode-file://vscode-app/Applications/Visual%20Studio%20Code.app/Contents/Resources/app/out/vs/code/electron-browser/workbench/workbench.html>)).
* **Webhook security** : verify Dojah webhook signatures or restrict inbound IPs; currently [/v1/verification/webhook](<vscode-file://vscode-app/Applications/Visual%20Studio%20Code.app/Contents/Resources/app/out/vs/code/electron-browser/workbench/workbench.html>) is unauthenticated.
* **Secrets handling** : ensure mobile never embeds secrets; server must sign or proxy sensitive calls.
* **Network & error handling** : add retries, timeouts, and clear user-facing error messages for lookup/liveness flows.
* **Image handling** : validate/compress selfie images client-side (base64 size, upload timeouts). See [verificationApi.js](<vscode-file://vscode-app/Applications/Visual%20Studio%20Code.app/Contents/Resources/app/out/vs/code/electron-browser/workbench/workbench.html>).
* **Privacy & storage** : confirm app does not store raw NIN/BVN; only store Dojah references/status (backend already follows this, verify mobile mirrors policy).
* **End-to-end tests** : add integration tests exercising initiate → liveness → webhook flows (mock and sandbox).
* **Monitoring & alerts** : add logging/metrics for Dojah failures and webhook processing.
* **App-store release readiness** : set up production build config ([eas.json](<vscode-file://vscode-app/Applications/Visual%20Studio%20Code.app/Contents/Resources/app/out/vs/code/electron-browser/workbench/workbench.html>) / App store credentials), privacy policy link, and review required permissions.
* **Pen-test / compliance** : ensure PCI/PII handling meets your legal requirements for identity verification in target markets.
