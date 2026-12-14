# JANCO FILE DOCUMENTATION
# Purpose: Defines and runs the startup schema and configuration migrations.
# Why: It groups this functionality for reuse or execution within the project.
# Uses or links to: backend/app/db/pool.py.
# Imported or linked from: backend/app/main.py.

"""
Auto-migration runner.

Executes CREATE TABLE IF NOT EXISTS for every table on startup.
Safe to run on every boot — IF NOT EXISTS is a no-op when tables exist.
"""

from app.db.pool import get_pool

_SCHEMA = """
CREATE TABLE IF NOT EXISTS profiles (
    id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email           TEXT NOT NULL UNIQUE,
    password_hash   TEXT,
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

-- Account-deletion fields for databases created before they were added above.
ALTER TABLE profiles ADD COLUMN IF NOT EXISTS deleted_at TIMESTAMPTZ;
ALTER TABLE profiles ADD COLUMN IF NOT EXISTS deletion_requested_at TIMESTAMPTZ;
ALTER TABLE profiles ADD COLUMN IF NOT EXISTS deletion_reason TEXT;
ALTER TABLE profiles ADD COLUMN IF NOT EXISTS anonymized_at TIMESTAMPTZ;
ALTER TABLE profiles ADD COLUMN IF NOT EXISTS notification_preferences JSONB NOT NULL DEFAULT '{"booking": true, "assignment": true, "status": true, "chat": true, "payment": true, "reminders": true}';

CREATE INDEX IF NOT EXISTS idx_profiles_email      ON profiles(email);
CREATE INDEX IF NOT EXISTS idx_profiles_role       ON profiles(role);
-- Composite index for admin stats: role + created_at for monthly new-customer counts
CREATE INDEX IF NOT EXISTS idx_profiles_role_created
  ON profiles (role, created_at DESC);

-- Public landing-page waitlist submissions.  Keep this separate from
-- authenticated janitor registration so the launch funnel can be opened
-- before accounts are created.
CREATE TABLE IF NOT EXISTS waitlist_entries (
    entry_id            UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    entry_type          TEXT NOT NULL CHECK (entry_type IN ('customer','janitor')),
    first_name          TEXT NOT NULL,
    last_name           TEXT NOT NULL,
    email               TEXT NOT NULL,
    phone               TEXT NOT NULL,
    state_of_origin     TEXT NOT NULL,
    lga                 TEXT NOT NULL,
    residential_address TEXT NOT NULL,
    service_types       TEXT[] NOT NULL DEFAULT '{}',
    experience_range    TEXT,
    bio                 TEXT,
    has_own_equipment   BOOLEAN,
    consent             BOOLEAN NOT NULL DEFAULT FALSE,
    consent_version     TEXT NOT NULL,
    source              TEXT NOT NULL DEFAULT 'landing_page',
    status              TEXT NOT NULL DEFAULT 'new'
                        CHECK (status IN ('new','contacted','converted','archived')),
    idempotency_key     TEXT UNIQUE,
    created_at          TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at          TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE INDEX IF NOT EXISTS idx_waitlist_email ON waitlist_entries (lower(email));
CREATE INDEX IF NOT EXISTS idx_waitlist_phone ON waitlist_entries (phone);
CREATE INDEX IF NOT EXISTS idx_waitlist_type_status ON waitlist_entries (entry_type, status);
CREATE INDEX IF NOT EXISTS idx_waitlist_created ON waitlist_entries (created_at DESC);
CREATE UNIQUE INDEX IF NOT EXISTS idx_waitlist_type_email_unique ON waitlist_entries (entry_type, lower(email));
CREATE UNIQUE INDEX IF NOT EXISTS idx_waitlist_type_phone_unique ON waitlist_entries (entry_type, phone);

-- Browser Push API subscriptions. A user may have several browsers/devices.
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

ALTER TABLE janitors ADD COLUMN IF NOT EXISTS metadata JSONB DEFAULT '{}';

CREATE INDEX IF NOT EXISTS idx_janitors_availability ON janitors(availability);
CREATE INDEX IF NOT EXISTS idx_janitors_is_verified  ON janitors(is_verified);
CREATE INDEX IF NOT EXISTS idx_janitors_approval     ON janitors(approval_status);

-- Composite index for the dispatch query: covers availability + verification + service filter
CREATE INDEX IF NOT EXISTS idx_janitors_dispatch
  ON janitors (availability, is_verified, approval_status);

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
    price           INTEGER,
    completed_at    TIMESTAMPTZ,
    is_gift         BOOLEAN NOT NULL DEFAULT FALSE,
    gift_recipient_name TEXT,
    gift_recipient_phone TEXT,
    created_at      TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

ALTER TABLE jobs ADD COLUMN IF NOT EXISTS landmark TEXT;
ALTER TABLE jobs ADD COLUMN IF NOT EXISTS scan_id UUID;
ALTER TABLE jobs ADD COLUMN IF NOT EXISTS series_id UUID REFERENCES recurring_booking_series(id) ON DELETE SET NULL;
ALTER TABLE jobs ADD COLUMN IF NOT EXISTS occurrence_index INTEGER;
ALTER TABLE jobs ADD COLUMN IF NOT EXISTS payment_due_at TIMESTAMPTZ;
ALTER TABLE jobs ADD COLUMN IF NOT EXISTS is_gift BOOLEAN NOT NULL DEFAULT FALSE;
ALTER TABLE jobs ADD COLUMN IF NOT EXISTS gift_recipient_name TEXT;
ALTER TABLE jobs ADD COLUMN IF NOT EXISTS gift_recipient_phone TEXT;

CREATE INDEX IF NOT EXISTS idx_jobs_user_id    ON jobs(user_id);
CREATE INDEX IF NOT EXISTS idx_jobs_janitor_id ON jobs(janitor_id);
CREATE INDEX IF NOT EXISTS idx_jobs_status     ON jobs(status);
CREATE INDEX IF NOT EXISTS idx_jobs_created_at ON jobs(created_at DESC);

-- Composite indexes for paginated queries with status filter + ordering
CREATE INDEX IF NOT EXISTS idx_jobs_user_status_date
  ON jobs (user_id, status, created_at DESC);
CREATE INDEX IF NOT EXISTS idx_jobs_janitor_status_date
  ON jobs (janitor_id, status, created_at DESC);
CREATE INDEX IF NOT EXISTS idx_jobs_janitor_earnings
  ON jobs (janitor_id, status, payment_status, completed_at);
CREATE INDEX IF NOT EXISTS idx_jobs_completed_chat_retention
  ON jobs (completed_at) WHERE status = 'completed' AND completed_at IS NOT NULL;
CREATE INDEX IF NOT EXISTS idx_jobs_status_created
  ON jobs (status, created_at DESC);
CREATE UNIQUE INDEX IF NOT EXISTS idx_jobs_series_occurrence
  ON jobs (series_id, occurrence_index)
  WHERE series_id IS NOT NULL AND occurrence_index IS NOT NULL;

CREATE TABLE IF NOT EXISTS booking_idempotency (
    idempotency_key TEXT PRIMARY KEY,
    user_id UUID NOT NULL REFERENCES profiles(id) ON DELETE CASCADE,
    job_id UUID REFERENCES jobs(id) ON DELETE CASCADE,
    response_json JSONB,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE INDEX IF NOT EXISTS idx_booking_idempotency_user
  ON booking_idempotency (user_id, created_at DESC);

-- Double-booking prevention: a janitor can have at most ONE active job.
-- "Active" = confirmed or in_progress. Multiple pending assignments are
-- allowed (janitor reviews queue); only one can be confirmed at a time.
CREATE UNIQUE INDEX IF NOT EXISTS idx_jobs_janitor_one_active
  ON jobs (janitor_id)
  WHERE janitor_id IS NOT NULL
    AND status IN ('confirmed', 'in_progress');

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
CREATE INDEX IF NOT EXISTS idx_messages_sender_id  ON messages(sender_id);

CREATE TABLE IF NOT EXISTS ratings (
    id          UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    job_id      UUID NOT NULL REFERENCES jobs(id),
    janitor_id  UUID NOT NULL REFERENCES janitors(id),
    user_id     UUID NOT NULL REFERENCES profiles(id),
    score       INTEGER NOT NULL CHECK (score >= 1 AND score <= 5),
    comment     TEXT NOT NULL DEFAULT '',
    created_at  TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    UNIQUE (job_id, user_id)
);

CREATE INDEX IF NOT EXISTS idx_ratings_janitor_id ON ratings(janitor_id);
CREATE INDEX IF NOT EXISTS idx_ratings_user_id    ON ratings(user_id);

CREATE TABLE IF NOT EXISTS verifications (
    janitor_id  UUID PRIMARY KEY REFERENCES janitors(id) ON DELETE CASCADE,
    id_type     TEXT,
    dojah_ref   TEXT,
    status      TEXT NOT NULL DEFAULT 'not_started'
                    CHECK (status IN ('not_started','id_verified','id_failed','liveness_failed','verified')),
    retry_count INTEGER NOT NULL DEFAULT 0,
    verified_at TIMESTAMPTZ,
    created_at  TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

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
    id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id         UUID NOT NULL REFERENCES profiles(id),
    job_id          UUID REFERENCES jobs(id),
    session_id      UUID REFERENCES scan_sessions(id) ON DELETE SET NULL,
    estimated_area  DOUBLE PRECISION NOT NULL,
    room_size       TEXT NOT NULL
                        CHECK (room_size IN ('small','medium','large','xl')),
    clutter_level   TEXT NOT NULL
                        CHECK (clutter_level IN ('minimal','moderate','heavy','extreme')),
    clutter_score   DOUBLE PRECISION NOT NULL,
    price_modifier  DOUBLE PRECISION NOT NULL,
    confidence      DOUBLE PRECISION NOT NULL,
    analysis_mode   TEXT NOT NULL DEFAULT 'heuristic'
                        CHECK (analysis_mode IN ('heuristic','heuristic_fallback','photo_estimate','ai','dimensions','live_sampled_verified')),
    model_version   TEXT,
    warnings        JSONB NOT NULL DEFAULT '[]',
    expires_at      TIMESTAMPTZ,
    created_at      TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

ALTER TABLE room_scans ADD COLUMN IF NOT EXISTS session_id UUID REFERENCES scan_sessions(id) ON DELETE SET NULL;
ALTER TABLE room_scans ADD COLUMN IF NOT EXISTS model_version TEXT;
ALTER TABLE room_scans ADD COLUMN IF NOT EXISTS warnings JSONB NOT NULL DEFAULT '[]';
ALTER TABLE room_scans ADD COLUMN IF NOT EXISTS expires_at TIMESTAMPTZ;
ALTER TABLE room_scans DROP CONSTRAINT IF EXISTS room_scans_analysis_mode_check;
ALTER TABLE room_scans ADD CONSTRAINT room_scans_analysis_mode_check
    CHECK (analysis_mode IN ('heuristic','heuristic_fallback','photo_estimate','ai','dimensions','live_sampled_verified'));

ALTER TABLE jobs ADD COLUMN IF NOT EXISTS transport_fee INTEGER NOT NULL DEFAULT 0;
ALTER TABLE jobs ADD COLUMN IF NOT EXISTS frequency TEXT NOT NULL DEFAULT 'once';
ALTER TABLE jobs ADD COLUMN IF NOT EXISTS area_m2 DOUBLE PRECISION;
ALTER TABLE jobs ADD COLUMN IF NOT EXISTS duration_hours DOUBLE PRECISION;
ALTER TABLE jobs ADD COLUMN IF NOT EXISTS worker_count INTEGER NOT NULL DEFAULT 1;
ALTER TABLE jobs ADD COLUMN IF NOT EXISTS payment_reference TEXT;
ALTER TABLE jobs ADD COLUMN IF NOT EXISTS payment_authorization_url TEXT;
ALTER TABLE jobs ADD COLUMN IF NOT EXISTS janitor_latitude DOUBLE PRECISION;
ALTER TABLE jobs ADD COLUMN IF NOT EXISTS janitor_longitude DOUBLE PRECISION;
ALTER TABLE jobs ADD COLUMN IF NOT EXISTS janitor_location_updated_at TIMESTAMPTZ;

-- Account suspension support (added in account-management feature)
ALTER TABLE profiles ADD COLUMN IF NOT EXISTS is_active BOOLEAN NOT NULL DEFAULT TRUE;
CREATE INDEX IF NOT EXISTS idx_profiles_inactive ON profiles (id) WHERE is_active = FALSE;

-- Tiered admin authorization: super_admin / admin / viewer (NULL for non-admins).
-- role stays 'admin' for all three tiers so existing role checks keep working.
ALTER TABLE profiles ADD COLUMN IF NOT EXISTS admin_level TEXT
    CHECK (admin_level IN ('super_admin','admin','viewer'));
-- Bootstrap: promote any pre-existing admin lacking a level to super_admin
-- so the first/legacy admin retains full access after this migration.
UPDATE profiles SET admin_level = 'super_admin'
    WHERE role = 'admin' AND admin_level IS NULL;

-- Legal acceptance (Terms & Privacy) captured at signup
ALTER TABLE profiles ADD COLUMN IF NOT EXISTS terms_accepted_at TIMESTAMPTZ;
ALTER TABLE profiles ADD COLUMN IF NOT EXISTS terms_version TEXT;

-- Broadcast messaging log (admin → users/janitors email + push) for audit/transparency
CREATE TABLE IF NOT EXISTS broadcasts (
    id          UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    channel     TEXT NOT NULL CHECK (channel IN ('email','push','both')),
    audience    TEXT NOT NULL,           -- all_customers | all_janitors | all_users | specific_user
    target_id   UUID,                    -- set when audience = specific_user
    subject     TEXT,                    -- email subject / push title
    body        TEXT NOT NULL,
    sent_count  INTEGER NOT NULL DEFAULT 0,
    sent_by     UUID NOT NULL REFERENCES profiles(id),
    created_at  TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE INDEX IF NOT EXISTS idx_broadcasts_created ON broadcasts (created_at DESC);

-- Manual expense ledger for the financial dashboard (janitor payouts are auto-derived,
-- not stored here — this tracks non-payout costs: marketing, salary, operations, etc.)
CREATE TABLE IF NOT EXISTS expenses (
    id           UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    category     TEXT NOT NULL CHECK (category IN ('marketing','salary','operations','refund','other')),
    description  TEXT NOT NULL,
    amount       INTEGER NOT NULL,        -- Naira, same unit as jobs.price
    incurred_on  DATE NOT NULL DEFAULT CURRENT_DATE,
    recorded_by  UUID NOT NULL REFERENCES profiles(id),
    created_at   TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE INDEX IF NOT EXISTS idx_expenses_incurred ON expenses (incurred_on DESC);

CREATE TABLE IF NOT EXISTS pricing_config (
    key         TEXT PRIMARY KEY,
    value       NUMERIC NOT NULL,
    description TEXT,
    updated_at  TIMESTAMPTZ DEFAULT NOW()
);

INSERT INTO pricing_config (key, value, description)
SELECT * FROM (VALUES
    ('room_rate',               1000,  'Standard cleaning: ₦ per room'),
    ('toilet_rate',              500,  'Standard cleaning: ₦ per toilet'),
    ('deep_cleaning_room_rate', 3000,  'Deep cleaning: ₦ per room'),
    ('post_construction_room_rate', 4500, 'Post-construction cleaning: ₦ per room'),
    ('kitchen_extra',           2000,  'Add-on: kitchen'),
    ('living_room_extra',       1500,  'Add-on: living room'),
    ('window_cleaning_extra',   1000,  'Add-on: window cleaning'),
    ('ceiling_fan_extra',        500,  'Add-on: ceiling fan'),
    ('carpet_cleaning_extra',   2000,  'Add-on: carpet cleaning'),
    ('refrigerator_extra',      2500,  'Add-on: refrigerator cleaning'),
    ('oven_extra',              2500,  'Add-on: oven cleaning'),
    ('balcony_extra',           1500,  'Add-on: balcony cleaning'),
    ('exterior_windows_extra',  2000,  'Add-on: exterior windows'),
    ('wall_cleaning_extra',     2000,  'Add-on: wall cleaning'),
    ('post_renovation_dust_extra', 3000, 'Add-on: post-renovation dust'),
    ('interior_windows_extra',  1500,  'Add-on: interior windows'),
    ('paint_speck_removal_extra', 3000, 'Add-on: paint-speck removal'),
    ('cabinet_interiors_extra', 1500,  'Add-on: cabinet interiors'),
    ('express_turnaround_extra', 1000, 'Add-on: express turnaround'),
    ('wardrobe_organization_extra', 2500, 'Add-on: wardrobe organization'),
    ('laundry_per_item',         300,  'Laundry: ₦ per item'),
    ('laundry_ironing',          500,  'Laundry: ₦ per ironing item'),
    ('laundry_delicates',        100,  'Laundry: delicates surcharge per item'),
    ('fumigation_flat',        10000,  'Fumigation: flat rate'),
    ('scan_rate_per_sqm',        100,  'Scan mode: ₦ per m² of room area'),
    ('transport_threshold_km',     5,  'Distance (km) before transport fee kicks in'),
    ('transport_band_km',          5,  'km interval per transport band'),
    ('transport_band_fee',      1000,  '₦ added per transport band'),
    ('surge_peak',               1.2,  'Surge multiplier: weekends/evenings'),
    ('surge_holiday',            1.5,  'Surge multiplier: public holidays'),
    ('price_floor',             5000,  'Minimum charge (set to 0 to disable)'),
    ('price_ceiling',         200000,  'Maximum charge')
) AS t(key, value, description)
WHERE NOT EXISTS (SELECT 1 FROM pricing_config LIMIT 1);

-- Platform commission rate (added with the financial dashboard). Inserted
-- idempotently so it lands even when pricing_config was seeded earlier.
INSERT INTO pricing_config (key, value, description)
VALUES ('platform_commission_rate', 0.20,
        'Platform commission on completed jobs (0.20 = 20%; janitor keeps the rest)')
ON CONFLICT (key) DO NOTHING;

INSERT INTO pricing_config (key, value, description) VALUES
    ('ceiling_fan_extra', 500, 'Add-on: ceiling fan'),
    ('carpet_cleaning_extra', 2000, 'Add-on: carpet cleaning'),
    ('refrigerator_extra', 2500, 'Add-on: refrigerator cleaning'),
    ('oven_extra', 2500, 'Add-on: oven cleaning'),
    ('balcony_extra', 1500, 'Add-on: balcony cleaning'),
    ('exterior_windows_extra', 2000, 'Add-on: exterior windows'),
    ('wall_cleaning_extra', 2000, 'Add-on: wall cleaning'),
    ('post_renovation_dust_extra', 3000, 'Add-on: post-renovation dust'),
    ('interior_windows_extra', 1500, 'Add-on: interior windows'),
    ('paint_speck_removal_extra', 3000, 'Add-on: paint-speck removal'),
    ('cabinet_interiors_extra', 1500, 'Add-on: cabinet interiors'),
    ('express_turnaround_extra', 1000, 'Add-on: express turnaround'),
    ('wardrobe_organization_extra', 2500, 'Add-on: wardrobe organization')
ON CONFLICT (key) DO NOTHING;

CREATE INDEX IF NOT EXISTS idx_room_scans_user_id ON room_scans(user_id);
CREATE INDEX IF NOT EXISTS idx_room_scans_job_id  ON room_scans(job_id);
CREATE INDEX IF NOT EXISTS idx_room_scans_session_id ON room_scans(session_id);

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

CREATE TABLE IF NOT EXISTS password_resets (
    id          UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id     UUID NOT NULL REFERENCES profiles(id) ON DELETE CASCADE,
    token_hash  TEXT NOT NULL,
    expires_at  TIMESTAMPTZ NOT NULL,
    used_at     TIMESTAMPTZ,
    created_at  TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_password_resets_user_id ON password_resets(user_id);

-- Scheduled-reminder idempotency log. The UNIQUE(job_id, kind) constraint lets
-- the reminder loop "claim" a slot atomically (INSERT ... ON CONFLICT DO NOTHING)
-- so each reminder is sent exactly once, even across multiple worker processes.
CREATE TABLE IF NOT EXISTS notification_log (
    id        UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    job_id    UUID NOT NULL REFERENCES jobs(id) ON DELETE CASCADE,
    kind      TEXT NOT NULL,              -- '24h' | 'same_day_morning' | 'same_day_soon'
    sent_at   TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    UNIQUE (job_id, kind)
);
CREATE INDEX IF NOT EXISTS idx_notification_log_job ON notification_log(job_id);
"""


# Arbitrary constant identifying the migration advisory lock.
_MIGRATION_LOCK_ID = 918273645


async def run_migrations() -> None:
    """Run CREATE TABLE IF NOT EXISTS for all tables. Safe to call on every startup.

    Wrapped in a Postgres advisory lock so that when the server runs multiple
    uvicorn workers, they don't execute the DDL concurrently (which can race on
    index/constraint creation). Workers serialise here; the second one onward
    just re-runs the idempotent IF NOT EXISTS statements as fast no-ops.
    """
    pool = get_pool()
    async with pool.acquire() as conn:
        await conn.execute("SELECT pg_advisory_lock($1)", _MIGRATION_LOCK_ID)
        try:
            await conn.execute(_SCHEMA)
        finally:
            await conn.execute("SELECT pg_advisory_unlock($1)", _MIGRATION_LOCK_ID)
