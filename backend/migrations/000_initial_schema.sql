-- JANCO FILE DOCUMENTATION
-- Purpose: Defines the PostgreSQL schema and migration statements used to initialise JANCO data.
-- Why: It establishes the persistent structures needed by application workflows.
-- Uses or links to: None identified by static analysis; framework, runtime, or external consumers may exist.
-- Imported or linked from: None identified by static analysis; framework, runtime, or external consumers may exist.

-- =============================================================================
-- JANCO Initial Schema
-- Run this once on a fresh database BEFORE any other migrations.
-- =============================================================================

-- ---------------------------------------------------------------------------
-- profiles  (all users: customers + janitors + admins)
-- ---------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS profiles (
    id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email           TEXT NOT NULL UNIQUE,
    password_hash   TEXT,                           -- nullable until 001 migration
    full_name       TEXT,
    phone           TEXT,
    avatar_url      TEXT,
    role            TEXT NOT NULL DEFAULT 'customer'
                        CHECK (role IN ('customer', 'janitor', 'admin')),
    address         TEXT,
    landmark        TEXT,
    lat             DOUBLE PRECISION,
    lng             DOUBLE PRECISION,
    push_token      TEXT,
    notification_preferences JSONB NOT NULL DEFAULT '{"booking": true, "assignment": true, "status": true, "chat": true, "payment": true, "reminders": true}',
    is_registered   BOOLEAN NOT NULL DEFAULT FALSE,
    created_at      TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    deleted_at      TIMESTAMPTZ,
    deletion_requested_at TIMESTAMPTZ,
    deletion_reason TEXT,
    anonymized_at   TIMESTAMPTZ
);

CREATE INDEX IF NOT EXISTS idx_profiles_email ON profiles(email);
CREATE INDEX IF NOT EXISTS idx_profiles_role  ON profiles(role);

CREATE TABLE IF NOT EXISTS web_push_subscriptions (
    id          UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id     UUID NOT NULL REFERENCES profiles(id) ON DELETE CASCADE,
    endpoint    TEXT NOT NULL,
    p256dh      TEXT NOT NULL,
    auth        TEXT NOT NULL,
    user_agent  TEXT,
    active      BOOLEAN NOT NULL DEFAULT TRUE,
    last_seen_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    created_at  TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    UNIQUE (user_id, endpoint)
);
CREATE INDEX IF NOT EXISTS idx_web_push_subscriptions_user_active
  ON web_push_subscriptions (user_id, active);

-- ---------------------------------------------------------------------------
-- janitors  (extra profile data for users with role = 'janitor')
-- ---------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS janitors (
    id              UUID PRIMARY KEY REFERENCES profiles(id) ON DELETE CASCADE,
    phone           TEXT,
    address         TEXT,
    service_types   TEXT[]      NOT NULL DEFAULT '{}',
    experience      TEXT,
    bio             TEXT,
    availability    BOOLEAN     NOT NULL DEFAULT FALSE,
    is_verified     BOOLEAN     NOT NULL DEFAULT FALSE,
    verified_at     TIMESTAMPTZ,
    trust_score     DOUBLE PRECISION NOT NULL DEFAULT 0.0,
    trust_tier      TEXT        NOT NULL DEFAULT 'Pending',
    avg_rating      DOUBLE PRECISION NOT NULL DEFAULT 0.0,
    punctuality_rate DOUBLE PRECISION NOT NULL DEFAULT 0.0,
    approval_status TEXT        NOT NULL DEFAULT 'pending'
                        CHECK (approval_status IN ('pending', 'approved', 'rejected')),
    latitude        DOUBLE PRECISION,
    longitude       DOUBLE PRECISION,
    created_at      TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_janitors_availability ON janitors(availability);
CREATE INDEX IF NOT EXISTS idx_janitors_is_verified  ON janitors(is_verified);

CREATE TABLE IF NOT EXISTS recurring_booking_series (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES profiles(id) ON DELETE CASCADE,
    service_type TEXT NOT NULL,
    frequency TEXT NOT NULL CHECK (frequency IN ('weekly','biweekly','monthly')),
    start_date DATE NOT NULL,
    end_date DATE,
    occurrence_limit INTEGER NOT NULL DEFAULT 4 CHECK (occurrence_limit BETWEEN 2 AND 52),
    status TEXT NOT NULL DEFAULT 'active' CHECK (status IN ('active','paused','cancelled','completed')),
    timezone TEXT NOT NULL DEFAULT 'Africa/Lagos',
    address TEXT NOT NULL,
    landmark TEXT,
    notes TEXT,
    rooms INTEGER NOT NULL DEFAULT 1,
    toilets INTEGER NOT NULL DEFAULT 0,
    clothes_count INTEGER NOT NULL DEFAULT 0,
    extras JSONB NOT NULL DEFAULT '{}',
    janitor_id UUID REFERENCES janitors(id),
    generated_count INTEGER NOT NULL DEFAULT 0,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE INDEX IF NOT EXISTS idx_recurring_series_user_status
  ON recurring_booking_series (user_id, status, created_at DESC);

-- ---------------------------------------------------------------------------
-- jobs  (service requests / bookings)
-- ---------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS jobs (
    id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id         UUID NOT NULL REFERENCES profiles(id),
    janitor_id      UUID REFERENCES janitors(id),
    service_type    TEXT NOT NULL,
    status          TEXT NOT NULL DEFAULT 'pending'
                        CHECK (status IN ('pending','confirmed','in_progress','completed','cancelled')),
    payment_status  TEXT NOT NULL DEFAULT 'unpaid'
                        CHECK (payment_status IN ('unpaid','pending','paid','refunded')),
    scheduled_date  TEXT,
    scheduled_time  TEXT,
    frequency       TEXT NOT NULL DEFAULT 'once',
    address         TEXT,
    landmark        TEXT,
    latitude        DOUBLE PRECISION,
    longitude       DOUBLE PRECISION,
    rooms           INTEGER NOT NULL DEFAULT 1,
    toilets         INTEGER NOT NULL DEFAULT 0,
    extras          JSONB,
    notes           TEXT,
    scan_id         UUID,
    series_id       UUID REFERENCES recurring_booking_series(id) ON DELETE SET NULL,
    occurrence_index INTEGER,
    payment_due_at  TIMESTAMPTZ,
    price           INTEGER,                        -- in kobo / smallest currency unit
    area_m2         DOUBLE PRECISION,
    duration_hours  DOUBLE PRECISION,
    worker_count    INTEGER NOT NULL DEFAULT 1,
    payment_reference TEXT,
    payment_authorization_url TEXT,
    janitor_latitude DOUBLE PRECISION,
    janitor_longitude DOUBLE PRECISION,
    janitor_location_updated_at TIMESTAMPTZ,
    completed_at    TIMESTAMPTZ,
    is_gift         BOOLEAN NOT NULL DEFAULT FALSE,
    gift_recipient_name TEXT,
    gift_recipient_phone TEXT,
    created_at      TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

ALTER TABLE jobs ADD COLUMN IF NOT EXISTS series_id UUID REFERENCES recurring_booking_series(id) ON DELETE SET NULL;
ALTER TABLE jobs ADD COLUMN IF NOT EXISTS scan_id UUID;
ALTER TABLE jobs ADD COLUMN IF NOT EXISTS occurrence_index INTEGER;
ALTER TABLE jobs ADD COLUMN IF NOT EXISTS payment_due_at TIMESTAMPTZ;
ALTER TABLE jobs ADD COLUMN IF NOT EXISTS is_gift BOOLEAN NOT NULL DEFAULT FALSE;
ALTER TABLE jobs ADD COLUMN IF NOT EXISTS gift_recipient_name TEXT;
ALTER TABLE jobs ADD COLUMN IF NOT EXISTS gift_recipient_phone TEXT;
CREATE INDEX IF NOT EXISTS idx_jobs_completed_chat_retention
  ON jobs (completed_at) WHERE status = 'completed' AND completed_at IS NOT NULL;

CREATE TABLE IF NOT EXISTS booking_idempotency (
    idempotency_key TEXT PRIMARY KEY,
    user_id UUID NOT NULL REFERENCES profiles(id) ON DELETE CASCADE,
    job_id UUID REFERENCES jobs(id) ON DELETE CASCADE,
    response_json JSONB,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_jobs_user_id    ON jobs(user_id);
CREATE INDEX IF NOT EXISTS idx_jobs_janitor_id ON jobs(janitor_id);
CREATE INDEX IF NOT EXISTS idx_jobs_status     ON jobs(status);
CREATE INDEX IF NOT EXISTS idx_jobs_created_at ON jobs(created_at DESC);
CREATE INDEX IF NOT EXISTS idx_jobs_janitor_earnings
  ON jobs (janitor_id, status, payment_status, completed_at);
CREATE UNIQUE INDEX IF NOT EXISTS idx_jobs_series_occurrence
  ON jobs (series_id, occurrence_index)
  WHERE series_id IS NOT NULL AND occurrence_index IS NOT NULL;

CREATE TABLE IF NOT EXISTS scan_sessions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES profiles(id) ON DELETE CASCADE,
    service_type TEXT NOT NULL,
    room_label TEXT,
    capture_mode TEXT NOT NULL DEFAULT 'live',
    client TEXT NOT NULL DEFAULT 'web',
    status TEXT NOT NULL DEFAULT 'active' CHECK (status IN ('active','finalized','cancelled','expired')),
    expires_at TIMESTAMPTZ NOT NULL,
    finalized_at TIMESTAMPTZ,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE INDEX IF NOT EXISTS idx_scan_sessions_user_status
  ON scan_sessions (user_id, status, created_at DESC);

CREATE TABLE IF NOT EXISTS room_scans (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES profiles(id),
    job_id UUID REFERENCES jobs(id),
    session_id UUID REFERENCES scan_sessions(id) ON DELETE SET NULL,
    estimated_area DOUBLE PRECISION NOT NULL,
    room_size TEXT NOT NULL,
    clutter_level TEXT NOT NULL,
    clutter_score DOUBLE PRECISION NOT NULL,
    price_modifier DOUBLE PRECISION NOT NULL,
    confidence DOUBLE PRECISION NOT NULL,
    analysis_mode TEXT NOT NULL DEFAULT 'heuristic',
    model_version TEXT,
    warnings JSONB NOT NULL DEFAULT '[]',
    expires_at TIMESTAMPTZ,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE INDEX IF NOT EXISTS idx_room_scans_user_id ON room_scans(user_id);
CREATE INDEX IF NOT EXISTS idx_room_scans_session_id ON room_scans(session_id);

-- ---------------------------------------------------------------------------
-- messages  (in-app chat per job)
-- ---------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS messages (
    id          UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    job_id      UUID NOT NULL REFERENCES jobs(id) ON DELETE CASCADE,
    sender_id   UUID NOT NULL REFERENCES profiles(id),
    content     TEXT NOT NULL,
    read_at     TIMESTAMPTZ,
    created_at  TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_messages_job_id     ON messages(job_id);
CREATE INDEX IF NOT EXISTS idx_messages_created_at ON messages(job_id, created_at DESC);

-- ---------------------------------------------------------------------------
-- ratings  (customer reviews of completed jobs)
-- ---------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS ratings (
    id          UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    job_id      UUID NOT NULL REFERENCES jobs(id),
    janitor_id  UUID NOT NULL REFERENCES janitors(id),
    user_id     UUID NOT NULL REFERENCES profiles(id),
    score       INTEGER NOT NULL CHECK (score >= 1 AND score <= 5),
    comment     TEXT NOT NULL DEFAULT '',
    created_at  TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    UNIQUE (job_id, user_id)                        -- one rating per job per customer
);

CREATE INDEX IF NOT EXISTS idx_ratings_janitor_id ON ratings(janitor_id);

-- ---------------------------------------------------------------------------
-- verifications  (janitor identity verification state via Dojah)
-- ---------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS verifications (
    janitor_id  UUID PRIMARY KEY REFERENCES janitors(id) ON DELETE CASCADE,
    id_type     TEXT,                               -- 'nin' or 'bvn'
    dojah_ref   TEXT,
    status      TEXT NOT NULL DEFAULT 'not_started'
                    CHECK (status IN ('not_started','id_verified','id_failed','liveness_failed','verified')),
    retry_count INTEGER NOT NULL DEFAULT 0,
    verified_at TIMESTAMPTZ,
    created_at  TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- ---------------------------------------------------------------------------
-- refresh_tokens  (created by migration 002 — included here for fresh installs)
-- ---------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS refresh_tokens (
    id          UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id     UUID NOT NULL REFERENCES profiles(id) ON DELETE CASCADE,
    token_hash  TEXT NOT NULL UNIQUE,
    family_id   UUID NOT NULL,
    issued_at   TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    expires_at  TIMESTAMPTZ NOT NULL,
    revoked_at  TIMESTAMPTZ,
    user_agent  TEXT,
    ip_address  INET
);

CREATE INDEX IF NOT EXISTS idx_refresh_tokens_user_id   ON refresh_tokens(user_id);
CREATE INDEX IF NOT EXISTS idx_refresh_tokens_family_id ON refresh_tokens(family_id);
