# AEMEKA case desk — backend

The backend for the AEMEKA Hospitality website: patient enquiries become case
records in a real database, staff work them in an admin panel, and hospitals and
agents get their own portals. It is a plain Node.js service with a Postgres
database. No framework build step, no SPA, no external services.

The public site in this repo stays static on GitHub Pages. This service runs
somewhere else and the site's enquiry form posts to it.

---

## What is built

**Patient intake.** `POST /api/intake` saves the enquiry to the database — the
patient, the case, the consent version and time, the retention date, and any
reports attached (up to 3 files, PDF/JPG/PNG/WebP/HEIC, 8 MB each). The visitor
gets a reference like `AEM-2026-0001` on screen. Nothing is composed into an
email.

**Admin panel** (`/admin`). Dashboard with counts and cases that have gone quiet,
searchable case list, and a case page with the patient, the enquiry, documents,
estimates, a status pipeline, assignment to a case owner and a partner hospital,
and a timeline. Notes can be internal or shared with the partner or the agent.

**Partner portal** (`/partner`). A hospital sees only the cases assigned to its
own organisation: patient summary, treatment, diagnosis, reports, its own
estimates. It can move a case through four statuses, upload documents and submit
an estimate. It cannot see another hospital's cases, staff-only notes or another
hospital's pricing.

**Agent portal** (`/agent`). A source-market agent sees the cases they referred,
their status, and can add a note. No clinical detail, no documents, no hospital
pricing — an agent is paid a referral fee, not a share of the treatment bill.

**Access and audit.** Sessions in the database, HttpOnly cookies, scrypt password
hashes, CSRF tokens on every form, rate limits on sign-in and intake, account
lockout, role scoping enforced in SQL. Every sign-in, case view, download and
change writes an audit row.

**Data handling.** Consent version and timestamp recorded per case; a retention
date set from the policy (default 730 days after closure); `npm run retention`
lists what is due for deletion. Nothing is deleted automatically.

---

## Run it locally

Node 20 or newer. No Postgres server needed for development: it uses PGlite
(Postgres compiled to WebAssembly) in a directory.

```bash
cd backend
npm install
npm run migrate            # create the schema
npm run seed:demo          # fake data and four accounts, prints their password
npm run dev                # http://localhost:8080
```

Then open `http://localhost:8080/login` and sign in with one of the demo
accounts printed by the seed.

Run the tests (they use a throwaway PGlite database and a real HTTP server):

```bash
npm test
```

32 tests: intake validation, consent, honeypot, rate limits, CORS, sign-in,
lockout, CSRF, password change, role scoping across two hospitals and two
agents, document upload and download permissions, the full case workflow, and
the audit log.

---

## Put it live

Two things are needed, both from you:

1. **A Postgres database.** Neon, Supabase or Railway all have a free tier that
   is enough to start. Copy the connection string.
2. **A host for the service.** Render's free plan is enough: it sleeps after 15
   minutes idle (first visit afterwards takes 30-60 seconds), and because it has
   no persistent disk, uploaded files are stored in the database instead
   (`UPLOAD_STORE=db`, the default). A paid instance with a volume is only needed
   once the file volume outgrows the free database.

### Render, in order

1. Push this repo (already done).
2. Create a Postgres database at Neon, copy its connection string.
3. In Render: **New → Blueprint**, point it at this repo. It reads
   `backend/render.yaml`.
4. Set `DATABASE_URL` to the Neon string. `PUBLIC_SITE_ORIGINS` is already the
   GitHub Pages origin, and `UPLOAD_STORE=db` is set for you.
5. Deploy. The build runs `npm ci --omit=dev`; the start command is
   `node src/server.js`.
6. Open the Render shell and run:
   ```bash
   npm run migrate
   npm run create-admin -- --email you@example.com --name "Your Name"
   ```
   It prints a one-time password. Sign in and set your own.
7. In `main.js` at the repo root, set `API_BASE` to the Render URL, rebuild the
   site (`python3 build.py --out .`) and push. The enquiry form now saves to the
   database instead of opening a mail app.

### Any Docker host

```bash
docker build -t aemeka-case-desk backend
docker run -p 8080:8080 \
  -e DATABASE_URL='postgres://…' \
  -e PUBLIC_SITE_ORIGINS='https://sushen6000-png.github.io' \
  -e DATA_DIR=/data -v aemeka-data:/data \
  aemeka-case-desk
```

### Environment

| Variable | What it is |
| --- | --- |
| `DATABASE_URL` | Postgres connection string. Required in production. |
| `PGLITE_DIR` | Local development only: use PGlite in this directory instead of Postgres. |
| `PORT` | Default 8080. |
| `PUBLIC_SITE_ORIGINS` | Comma-separated origins allowed to POST to `/api/*`. |
| `UPLOAD_STORE` | `db` (default) keeps uploaded files in Postgres, so a host with no disk still keeps them. `disk` writes them under `DATA_DIR` and needs a persistent volume. |
| `DATA_DIR` | Only with `UPLOAD_STORE=disk`: where uploaded documents are written. Must be persistent and private. |
| `CONSENT_VERSION` | Stored with every submission. Change it when the privacy text changes. |
| `SESSION_HOURS`, `SESSION_IDLE_MINUTES` | Session lifetime and idle timeout. |
| `NOTIFY_WEBHOOK_URL` | Optional. A JSON POST to this URL on every new case (Slack, WhatsApp Cloud API, a mail relay). Carries the reference and the kind of enquiry, never medical detail. |
| `SITE_EMAIL` | Shown in a few places in the panel. |

---

## What is deliberately not built yet

- **Email to the patient or the hospital.** A new case lands in the admin
  dashboard; nobody is emailed. The webhook is the hook for that. Real email
  needs a sending domain and a relay account.
- **Payments and settlement.** The hospital bills the patient directly. There is
  an estimate table, not a ledger.
- **Automatic deletion.** `npm run retention` lists cases past their retention
  date; a person decides. Automating it before the policy is signed off would be
  the wrong way round.
- **Patient-facing case status.** Patients are updated by a person. A patient
  login needs its own consent and access design.
- **Real patient data.** Everything here has been tested with fake records only.
  Do not enter a real patient's details until the consent text, the retention
  period and who-can-see-what have been reviewed.

## Security notes

- Uploaded files are written outside the web root, served only through an
  authenticated route, and checked against a short mime allowlist. The stored
  filename is random; the original is kept as a label.
- Every case read and change is written to `audit_log` with the user, the IP and
  the action.
- Passwords are scrypt hashes. Sessions are stored as SHA-256 of a random token,
  so a database dump does not hand over live sessions.
- The public API can create a case and nothing else. It cannot read one.
- Sign-in is limited to 5 attempts per account per 15 minutes, 30 per IP, and an
  account locks for 15 minutes after 5 failures.
