// Case work: one place that creates cases and loads a case with everything
// attached, so staff, partner and agent routes cannot drift apart on access.
import { query, one, withTx } from '../db.js';
import { nextCaseRef } from './refs.js';
import { getSetting } from './settings.js';
import { storageKeyFor } from './upload.js';

export async function createCase(data, { actor = null, actorLabel = null, run = null } = {}) {
  // Read the retention policy before opening a transaction: a settings read
  // from inside it would queue behind the open transaction on a single
  // connection and wait forever.
  const retentionDays = Number(await getSetting('retention_days')) || 730;

  const idempotencyKey = data.idempotency_key || null;
  const exec = async (q) => {
    if (idempotencyKey) {
      // Serialize requests sharing a key, then return the first committed case.
      // The transaction lock makes a replay safe even if the original response
      // was lost after the database commit.
      await q('select pg_advisory_xact_lock(hashtext($1))', [idempotencyKey]);
      const existing = await q(
        `select c.* from cases c
           join case_events e on e.case_id = c.id
          where e.kind = 'created' and e.meta->>'idempotency_key' = $1
          limit 1`,
        [idempotencyKey],
      );
      if (existing.length) return { ...existing[0], idempotencyReplay: true };
    }

    const ref = await nextCaseRef(q);
    const patient = await q(
      `insert into patients (full_name, date_of_birth, sex, nationality, country, city, email, phone, whatsapp, preferred_language)
       values ($1,$2,$3,$4,$5,$6,$7,$8,$9,$10) returning id`,
      [
        data.full_name, data.date_of_birth || null, data.sex || null, data.nationality || null,
        data.country || null, data.city || null, data.email || null, data.phone || null,
        data.whatsapp || null, data.preferred_language || null,
      ],
    );
    const created = await q(
      `insert into cases (ref, patient_id, status, priority, enquiry_kind, source, treatment_interest,
                          treatment_detail, diagnosis_summary, travel_window, budget_note, message,
                          hospital_org_id, agent_org_id, owner_user_id, consent_version, consent_at, retention_until)
       values ($1,$2,'new','normal',$3,$4,$5,$6,$7,$8,$9,$10,$11,$12,$13,$14,$15, current_date + make_interval(days => $16))
       returning *`,
      [
        ref, patient[0].id, data.enquiry_kind || 'patient', data.source || 'website',
        data.treatment_interest || null, data.treatment_detail || null, data.diagnosis_summary || null,
        data.travel_window || null, data.budget_note || null, data.message || null,
        data.hospital_org_id || null, data.agent_org_id || null, data.owner_user_id || null,
        data.consent_version || null, data.consent_at || null, retentionDays,
      ],
    );
    const row = created[0];
    await q(
      `insert into case_events (case_id, kind, actor_user_id, actor_label, visibility, body, meta)
       values ($1,'created',$2,$3,'internal',$4,$5)`,
      [
        row.id, actor ? actor.id : null, actorLabel || (actor ? actor.email : 'website'),
        `Case ${ref} created from ${data.source || 'website'}.`,
        JSON.stringify({
          kind: data.enquiry_kind || 'patient',
          consent: data.consent_version || null,
          ...(idempotencyKey ? { idempotency_key: idempotencyKey } : {}),
        }),
      ],
    );
    return row;
  };

  if (run) return exec(run);
  return withTx(exec);
}

export async function loadBundle(user, caseRow) {
  const [events, docs, estimates] = await Promise.all([
    query(
      `select e.*, u.name as actor_name from case_events e
         left join users u on u.id = e.actor_user_id
        where e.case_id = $1 order by e.created_at desc, e.id desc limit 200`,
      [caseRow.id],
    ),
    query(
      `select id, filename, mime_type, byte_size, kind, created_at from documents
        where case_id = $1 and deleted_at is null order by created_at desc`,
      [caseRow.id],
    ),
    query(
      `select e.*, o.name as org_name from estimates e join orgs o on o.id = e.org_id
        where e.case_id = $1 order by e.created_at desc`,
      [caseRow.id],
    ),
  ]);

  const isStaff = user.role === 'admin' || user.role === 'staff';
  const visible = isStaff
    ? events
    : events.filter((e) => {
        if (e.kind === 'status' || e.kind === 'created') return true;
        return user.role === 'partner' ? e.visibility === 'partner' : e.visibility === 'agent';
      });

  return {
    events: visible,
    docs: user.role === 'agent' ? [] : docs,
    estimates: user.role === 'agent' ? [] : user.role === 'partner' ? estimates.filter((e) => Number(e.org_id) === Number(user.orgId)) : estimates,
  };
}

export async function addNote(caseId, { body, visibility, user }) {
  await query(
    `insert into case_events (case_id, kind, actor_user_id, actor_label, visibility, body)
     values ($1,'note',$2,$3,$4,$5)`,
    [caseId, user ? user.id : null, user ? user.email : 'system', visibility, body],
  );
  await query('update cases set updated_at = now() where id = $1', [caseId]);
}

export async function setStatus(caseId, { from, to, note, user }) {
  await query('update cases set status = $2, updated_at = now() where id = $1', [caseId, to]);
  await query(
    `insert into case_events (case_id, kind, actor_user_id, actor_label, visibility, body, meta)
     values ($1,'status',$2,$3,'internal',$4,$5)`,
    [caseId, user ? user.id : null, user ? user.email : 'system', `Status: ${from} → ${to}`, JSON.stringify({ from, to, note: note || null })],
  );
  if (note) await addNote(caseId, { body: note, visibility: 'internal', user });
}

export async function addEstimate(caseId, { orgId, user, amount, currency, includes, excludes, stayDays, validUntil }) {
  const rows = await query(
    `insert into estimates (case_id, org_id, created_by_user_id, amount, currency, includes, excludes, stay_days, valid_until)
     values ($1,$2,$3,$4,$5,$6,$7,$8,$9) returning *`,
    [caseId, orgId, user ? user.id : null, amount, currency, includes || null, excludes || null, stayDays || null, validUntil || null],
  );
  await query(
    `insert into case_events (case_id, kind, actor_user_id, actor_label, visibility, body, meta)
     values ($1,'estimate',$2,$3,'internal',$4,$5)`,
    [caseId, user ? user.id : null, user ? user.email : 'system', `Estimate ${currency} ${amount}`, JSON.stringify({ estimate_id: rows[0].id })],
  );
  return rows[0];
}

export async function saveDocuments(caseId, files, { user, kind = 'medical_report', uploadedByKind = 'staff' }) {
  const saved = [];
  for (const f of files) {
    const rows = await query(
      `insert into documents (case_id, filename, mime_type, byte_size, storage_key, kind, uploaded_by_user_id, uploaded_by_kind)
       values ($1,$2,$3,$4,$5,$6,$7,$8) returning id`,
      [caseId, f.originalname, f.mimetype, f.size, storageKeyFor(f), kind, user ? user.id : null, uploadedByKind],
    );
    if (storageKeyFor(f) === 'db' && f.buffer) {
      await query('insert into document_blobs (document_id, bytes) values ($1,$2)', [rows[0].id, f.buffer]);
    }
    saved.push(rows[0].id);
    await query(
      `insert into case_events (case_id, kind, actor_user_id, actor_label, visibility, body)
       values ($1,'document',$2,$3,$4,$5)`,
      [caseId, user ? user.id : null, user ? user.email : 'website', uploadedByKind === 'partner' ? 'partner' : 'internal', `Uploaded ${f.originalname}`],
    );
  }
  await query('update cases set updated_at = now() where id = $1', [caseId]);
  return saved;
}

export async function caseStats() {
  const rows = await query(
    `select status, count(*)::int as n from cases group by status`,
  );
  const byStatus = Object.fromEntries(rows.map((r) => [r.status, Number(r.n)]));
  const totals = await one(
    `select count(*)::int as all_cases,
            count(*) filter (where created_at > now() - interval '7 days')::int as week,
            count(*) filter (where status not in ('closed','lost'))::int as open,
            count(*) filter (where owner_user_id is null and status not in ('closed','lost'))::int as unassigned
       from cases`,
  );
  return {
    byStatus,
    new: byStatus.new || 0,
    open: Number(totals.open),
    week: Number(totals.week),
    unassigned: Number(totals.unassigned),
    estimate_requested: byStatus.estimate_requested || 0,
    confirmed: byStatus.confirmed || 0,
    treated: byStatus.treated || 0,
  };
}
