-- AEMEKA Hospitality — case management schema, version 1.
-- Postgres 13+. Idempotent: safe to run more than once.

create sequence if not exists case_ref_seq start 1;

-- ---------------------------------------------------------------- settings
create table if not exists settings (
  key         text primary key,
  value       text not null,
  updated_at  timestamptz not null default now()
);

-- ------------------------------------------------------------ organisations
-- Hospitals, hotels, travel companies, agents, insurers, employers.
create table if not exists orgs (
  id             bigserial primary key,
  kind           text not null check (kind in ('hospital','clinic','hotel','travel','agent','insurer','employer','internal')),
  name           text not null,
  country        text,
  city           text,
  contact_name   text,
  contact_email  text,
  contact_phone  text,
  status         text not null default 'prospect' check (status in ('prospect','active','suspended')),
  notes          text,
  created_at     timestamptz not null default now(),
  updated_at     timestamptz not null default now()
);
create index if not exists orgs_kind_idx on orgs (kind, status);

-- -------------------------------------------------------------------- users
-- admin: AEMEKA staff with full access. staff: AEMEKA case handler.
-- partner: a hospital/clinic user, scoped to their own org's cases.
-- agent: a source-market agent, scoped to the cases they referred.
create table if not exists users (
  id                    bigserial primary key,
  email                 text not null unique,
  name                  text not null,
  role                  text not null check (role in ('admin','staff','partner','agent')),
  org_id                bigint references orgs(id) on delete restrict,
  password_hash         text not null,
  status                text not null default 'active' check (status in ('active','suspended')),
  must_change_password  boolean not null default true,
  failed_logins         int not null default 0,
  locked_until          timestamptz,
  last_login_at         timestamptz,
  created_at            timestamptz not null default now(),
  constraint users_partner_org check (role in ('admin','staff') or org_id is not null)
);
create index if not exists users_org_idx on users (org_id);

-- ----------------------------------------------------------------- sessions
-- The cookie carries a random token; only its SHA-256 is stored here.
create table if not exists sessions (
  id_hash       text primary key,
  user_id       bigint not null references users(id) on delete cascade,
  csrf_token    text not null,
  ip            text,
  user_agent    text,
  created_at    timestamptz not null default now(),
  last_seen_at  timestamptz not null default now(),
  expires_at    timestamptz not null,
  revoked_at    timestamptz
);
create index if not exists sessions_user_idx on sessions (user_id);

-- ----------------------------------------------------------------- patients
create table if not exists patients (
  id                 bigserial primary key,
  full_name          text not null,
  date_of_birth      date,
  sex                text check (sex in ('female','male','other','undisclosed')),
  nationality        text,
  country            text,
  city               text,
  email              text,
  phone              text,
  whatsapp           text,
  preferred_language text,
  created_at         timestamptz not null default now(),
  updated_at         timestamptz not null default now()
);

-- -------------------------------------------------------------------- cases
create table if not exists cases (
  id                 bigserial primary key,
  ref                text not null unique,
  patient_id         bigint not null references patients(id) on delete restrict,
  status             text not null default 'new' check (status in (
                       'new','triaged','contacted','records_received','estimate_requested',
                       'estimate_received','confirmed','visa','travelling','treated',
                       'aftercare','closed','lost')),
  priority           text not null default 'normal' check (priority in ('low','normal','high')),
  enquiry_kind       text not null default 'patient' check (enquiry_kind in (
                       'patient','hospital','hotel','travel','agent','other')),
  source             text not null default 'website' check (source in (
                       'website','whatsapp','email','phone','agent','referral','event','other')),
  treatment_interest text,
  treatment_detail   text,
  diagnosis_summary  text,
  travel_window      text,
  budget_note        text,
  message            text,
  hospital_org_id    bigint references orgs(id) on delete set null,
  agent_org_id       bigint references orgs(id) on delete set null,
  owner_user_id      bigint references users(id) on delete set null,
  consent_version    text,
  consent_at         timestamptz,
  retention_until    date,
  closed_at          timestamptz,
  created_at         timestamptz not null default now(),
  updated_at         timestamptz not null default now()
);
create index if not exists cases_status_idx on cases (status, created_at desc);
create index if not exists cases_hospital_idx on cases (hospital_org_id, created_at desc);
create index if not exists cases_agent_idx on cases (agent_org_id, created_at desc);
create index if not exists cases_patient_idx on cases (patient_id);

-- ----------------------------------------------------------------- timeline
create table if not exists case_events (
  id             bigserial primary key,
  case_id        bigint not null references cases(id) on delete cascade,
  kind           text not null check (kind in (
                   'created','status','note','assign','document','estimate','consent','access','message')),
  actor_user_id  bigint references users(id) on delete set null,
  actor_label    text,
  visibility     text not null default 'internal' check (visibility in (
                   'internal','partner','agent','patient')),
  body           text,
  meta           jsonb not null default '{}'::jsonb,
  created_at     timestamptz not null default now()
);
create index if not exists case_events_case_idx on case_events (case_id, created_at desc);

-- ---------------------------------------------------------------- documents
-- Bytes live under DATA_DIR/uploads, never in the web root. The row holds the
-- metadata and the storage key; every read goes through an authenticated route.
create table if not exists documents (
  id                  bigserial primary key,
  case_id             bigint not null references cases(id) on delete cascade,
  filename            text not null,
  mime_type           text not null,
  byte_size           int not null check (byte_size >= 0),
  storage_key         text not null unique,
  kind                text not null default 'medical_report' check (kind in (
                        'medical_report','imaging','passport','visa','estimate','invoice','other')),
  uploaded_by_user_id bigint references users(id) on delete set null,
  uploaded_by_kind    text not null default 'staff' check (uploaded_by_kind in ('staff','partner','agent','patient')),
  checksum            text,
  deleted_at          timestamptz,
  created_at          timestamptz not null default now()
);
create index if not exists documents_case_idx on documents (case_id, created_at desc);

-- ---------------------------------------------------------------- estimates
create table if not exists estimates (
  id                  bigserial primary key,
  case_id             bigint not null references cases(id) on delete cascade,
  org_id              bigint not null references orgs(id) on delete restrict,
  created_by_user_id  bigint references users(id) on delete set null,
  amount              numeric(12,2) not null check (amount > 0),
  currency            text not null default 'USD' check (currency ~ '^[A-Z]{3}$'),
  includes            text,
  excludes            text,
  stay_days           int,
  valid_until         date,
  status              text not null default 'submitted' check (status in (
                        'submitted','accepted','declined','superseded')),
  created_at          timestamptz not null default now()
);
create index if not exists estimates_case_idx on estimates (case_id, created_at desc);

-- ---------------------------------------------------------------- audit log
create table if not exists audit_log (
  id             bigserial primary key,
  at             timestamptz not null default now(),
  actor_user_id  bigint,
  actor_role     text,
  actor_label    text,
  action         text not null,
  entity         text,
  entity_id      text,
  ip             text,
  user_agent     text,
  meta           jsonb not null default '{}'::jsonb
);
create index if not exists audit_log_at_idx on audit_log (at desc);
create index if not exists audit_log_entity_idx on audit_log (entity, entity_id);

-- -------------------------------------------------------------- rate limits
create table if not exists rate_limits (
  key           text primary key,
  window_start  timestamptz not null,
  count         int not null
);

-- ------------------------------------------------------------ file contents
-- Used when UPLOAD_STORE=db, so a host without a persistent disk keeps the
-- files it was sent. One row per document, at most 8 MB each.
create table if not exists document_blobs (
  document_id  bigint primary key references documents(id) on delete cascade,
  bytes        bytea not null
);
