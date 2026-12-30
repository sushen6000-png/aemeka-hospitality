// Staff case desk: dashboard, case list, case detail and every mutation.
import express from 'express';
import { CASE_STATUSES, PARTNER_STATUSES } from '../config.js';
import { query, one } from '../db.js';
import { requireAuth, csrfProtect, hashPassword, generatePassword, passwordProblems } from '../auth.js';
import { findCaseForUser, isStaff } from '../lib/access.js';
import { loadBundle, addNote, setStatus, addEstimate, saveDocuments, caseStats } from '../lib/casework.js';
import { upload } from '../lib/upload.js';
import { sendDocument } from '../lib/documents.js';
import { audit } from '../lib/audit.js';
import * as V from '../lib/validate.js';
import { getSetting, setSetting, allSettings } from '../lib/settings.js';
import { dashboardPage, caseListPage, caseDetailPage, orgsPage, usersPage, auditPage, settingsPage, errorPage } from '../views/pages.js';

export const adminRouter = express.Router();

const MSG = {
  status: 'Status updated.',
  assign: 'Assignment saved.',
  note: 'Note added.',
  doc: 'Document uploaded.',
  estimate: 'Estimate recorded.',
  org: 'Organisation added.',
  user: 'User created.',
  settings: 'Settings saved.',
};
const msg = (req) => MSG[String(req.query.m || '')] || '';
const notFound = (res) => res.status(404).type('html').send(errorPage({ code: 404, message: 'No such case, or it is not assigned to you.' }));

adminRouter.use(requireAuth('admin', 'staff'));

adminRouter.get('/', async (req, res) => {
  const stats = await caseStats();
  const recent = await query(
    `select c.id, c.ref, c.status, c.created_at, c.updated_at, c.treatment_interest, c.enquiry_kind,
            p.full_name, p.country, u.name as owner_name
       from cases c join patients p on p.id = c.patient_id
       left join users u on u.id = c.owner_user_id
      order by c.created_at desc limit 10`,
  );
  const overdue = await query(
    `select c.id, c.ref, c.status, c.updated_at, p.full_name
       from cases c join patients p on p.id = c.patient_id
      where c.status not in ('closed','lost') and c.updated_at < now() - interval '7 days'
      order by c.updated_at asc limit 6`,
  );
  res.type('html').send(dashboardPage({ user: req.user, csrf: req.session.csrf, stats, recent, overdue, message: msg(req) }));
});

function listFilters(req) {
  return {
    status: CASE_STATUSES.includes(String(req.query.status || '')) ? String(req.query.status) : '',
    q: String(req.query.q || '').slice(0, 80).trim(),
    org: String(req.query.org || '').slice(0, 12).trim(),
  };
}

adminRouter.get('/cases', async (req, res) => {
  const filters = listFilters(req);
  const where = [];
  const params = [];
  if (filters.status) {
    params.push(filters.status);
    where.push(`c.status = $${params.length}`);
  }
  if (filters.q) {
    params.push(`%${filters.q}%`);
    where.push(`(c.ref ilike $${params.length} or p.full_name ilike $${params.length} or p.email ilike $${params.length})`);
  }
  if (filters.org) {
    params.push(Number(filters.org) || 0);
    where.push(`(c.hospital_org_id = $${params.length} or c.agent_org_id = $${params.length})`);
  }
  const clause = where.length ? where.join(' and ') : 'true';

  const rows = await query(
    `select c.id, c.ref, c.status, c.created_at, c.updated_at, c.treatment_interest, c.enquiry_kind,
            p.full_name, p.country, p.city, h.name as hospital_name, u.name as owner_name
       from cases c join patients p on p.id = c.patient_id
       left join orgs h on h.id = c.hospital_org_id
       left join users u on u.id = c.owner_user_id
      where ${clause}
      order by c.created_at desc limit 100`,
    params,
  );
  const total = await one(
    `select count(*)::int as n from cases c join patients p on p.id = c.patient_id where ${clause}`,
    params,
  );
  const orgs = await query("select id, name, kind from orgs order by name");
  res.type('html').send(
    caseListPage({ user: req.user, csrf: req.session.csrf, rows, filters, orgs, total: total.n, base: '/admin/cases' }),
  );
});

adminRouter.get('/cases/:id', async (req, res) => {
  const c = await findCaseForUser(req.user, req.params.id);
  if (!c) return notFound(res);
  const bundle = await loadBundle(req.user, c);
  const staff = await query("select id, name from users where role in ('admin','staff') and status = 'active' order by name");
  const orgs = await query('select id, name, kind from orgs order by name');
  await audit(req, 'case.view', { entity: 'case', entityId: c.id, meta: { ref: c.ref } });
  res.type('html').send(
    caseDetailPage({ user: req.user, csrf: req.session.csrf, c, ...bundle, staff, orgs, message: msg(req) }),
  );
});

adminRouter.post('/cases/:id/status', csrfProtect, async (req, res) => {
  const c = await findCaseForUser(req.user, req.params.id);
  if (!c) return notFound(res);
  const status = String(req.body.status || '');
  if (!CASE_STATUSES.includes(status)) return res.redirect(`/admin/cases/${c.id}?m=status`);
  const note = String(req.body.note || '').slice(0, 2000).trim() || null;
  await setStatus(c.id, { from: c.status, to: status, note, user: req.user });
  if (status === 'closed' || status === 'lost') {
    const days = Number(await getSetting('retention_days')) || 730;
    await query(
      `update cases set closed_at = now(), retention_until = current_date + make_interval(days => $2) where id = $1`,
      [c.id, days],
    );
  }
  await audit(req, 'case.status', { entity: 'case', entityId: c.id, meta: { from: c.status, to: status } });
  res.redirect(`/admin/cases/${c.id}?m=status`);
});

adminRouter.post('/cases/:id/assign', csrfProtect, async (req, res) => {
  const c = await findCaseForUser(req.user, req.params.id);
  if (!c) return notFound(res);
  const owner = String(req.body.owner_user_id || '').trim();
  const priority = ['low', 'normal', 'high'].includes(req.body.priority) ? req.body.priority : c.priority;
  const hospital = String(req.body.hospital_org_id || '').trim();
  const agent = String(req.body.agent_org_id || '').trim();

  const ownerId = owner ? Number(owner) : null;
  const hospitalId = hospital ? Number(hospital) : null;
  const agentId = agent ? Number(agent) : null;

  if (ownerId && !(await one("select id from users where id = $1 and role in ('admin','staff') and status='active'", [ownerId]))) {
    return res.redirect(`/admin/cases/${c.id}?m=assign`);
  }
  await query(
    `update cases set owner_user_id = $2, priority = $3, hospital_org_id = $4, agent_org_id = $5, updated_at = now() where id = $1`,
    [c.id, ownerId, priority, hospitalId, agentId],
  );
  await query(
    `insert into case_events (case_id, kind, actor_user_id, actor_label, visibility, body, meta)
     values ($1,'assign',$2,$3,'internal',$4,$5)`,
    [c.id, req.user.id, req.user.email, 'Assignment updated', JSON.stringify({ owner_id: ownerId, hospital_id: hospitalId, agent_id: agentId, priority })],
  );
  await audit(req, 'case.assign', { entity: 'case', entityId: c.id, meta: { owner_id: ownerId, hospital_id: hospitalId, agent_id: agentId } });
  res.redirect(`/admin/cases/${c.id}?m=assign`);
});

adminRouter.post('/cases/:id/note', csrfProtect, async (req, res) => {
  const c = await findCaseForUser(req.user, req.params.id);
  if (!c) return notFound(res);
  const body = String(req.body.body || '').slice(0, 4000).trim();
  const visibility = ['internal', 'partner', 'agent'].includes(req.body.visibility) ? req.body.visibility : 'internal';
  if (body) {
    await addNote(c.id, { body, visibility, user: req.user });
    await audit(req, 'case.note', { entity: 'case', entityId: c.id, meta: { visibility } });
  }
  res.redirect(`/admin/cases/${c.id}?m=note`);
});

adminRouter.post('/cases/:id/documents', csrfProtect, (req, res, next) => {
  upload.array('file', 1)(req, res, (err) => {
    if (err) return res.status(400).type('html').send(errorPage({ user: req.user, csrf: req.session.csrf, code: 400, message: 'That file was not accepted. Use a PDF or image under 8 MB.' }));
    next();
  });
}, async (req, res) => {
  const c = await findCaseForUser(req.user, req.params.id);
  if (!c) return notFound(res);
  const kind = ['medical_report', 'imaging', 'passport', 'visa', 'estimate', 'invoice', 'other'].includes(req.body.kind)
    ? req.body.kind
    : 'medical_report';
  if (req.files && req.files.length) {
    await saveDocuments(c.id, req.files, { user: req.user, kind, uploadedByKind: 'staff' });
    await audit(req, 'document.upload', { entity: 'case', entityId: c.id, meta: { kind } });
  }
  res.redirect(`/admin/cases/${c.id}?m=doc`);
});

adminRouter.get('/cases/:id/documents/:docId', async (req, res) => {
  const c = await findCaseForUser(req.user, req.params.id);
  if (!c) return notFound(res);
  const doc = await one('select * from documents where id = $1 and case_id = $2 and deleted_at is null', [req.params.docId, c.id]);
  if (!doc) return notFound(res);
  return sendDocument(req, res, doc);
});

adminRouter.post('/cases/:id/estimates', csrfProtect, async (req, res) => {
  const c = await findCaseForUser(req.user, req.params.id);
  if (!c) return notFound(res);
  if (!c.hospital_org_id) {
    return res.status(400).type('html').send(errorPage({ user: req.user, csrf: req.session.csrf, code: 400, message: 'Assign a partner hospital first, then record its estimate.' }));
  }
  try {
    const amount = V.decimal(req.body.amount, { field: 'amount' });
    const currency = String(req.body.currency || 'USD').toUpperCase().slice(0, 3);
    if (!/^[A-Z]{3}$/.test(currency)) throw new V.ValidationError({ currency: 'Use a three-letter currency code.' });
    await addEstimate(c.id, {
      orgId: c.hospital_org_id,
      user: req.user,
      amount,
      currency,
      includes: V.str(req.body.includes, { field: 'includes', max: 2000 }),
      excludes: V.str(req.body.excludes, { field: 'excludes', max: 2000 }),
      stayDays: req.body.stay_days ? V.int(req.body.stay_days, { field: 'stay_days', min: 0, max: 365 }) : null,
      validUntil: V.isoDate(req.body.valid_until, { field: 'valid_until' }),
    });
    await audit(req, 'estimate.add', { entity: 'case', entityId: c.id, meta: { amount, currency } });
  } catch (err) {
    if (err instanceof V.ValidationError) {
      return res.status(400).type('html').send(errorPage({ user: req.user, csrf: req.session.csrf, code: 400, message: Object.values(err.errors).join(' ') }));
    }
    throw err;
  }
  res.redirect(`/admin/cases/${c.id}?m=estimate`);
});

// ------------------------------------------------------------------ partners
adminRouter.get('/orgs', async (req, res) => {
  const orgs = await query(
    `select o.*, (select count(*)::int from cases c where c.hospital_org_id = o.id or c.agent_org_id = o.id) as case_count
       from orgs o order by o.kind, o.name`,
  );
  res.type('html').send(orgsPage({ user: req.user, csrf: req.session.csrf, orgs, message: msg(req) }));
});

adminRouter.post('/orgs', csrfProtect, async (req, res) => {
  const kind = ['hospital', 'clinic', 'hotel', 'travel', 'agent', 'insurer', 'employer'].includes(req.body.kind) ? req.body.kind : 'hospital';
  try {
    const name = V.str(req.body.name, { field: 'name', max: 120, required: true });
    await query(
      `insert into orgs (kind, name, city, country, contact_name, contact_email, status)
       values ($1,$2,$3,$4,$5,$6,'active')`,
      [
        kind, name,
        V.str(req.body.city, { field: 'city', max: 80 }),
        V.str(req.body.country, { field: 'country', max: 80 }),
        V.str(req.body.contact_name, { field: 'contact_name', max: 120 }),
        V.email(req.body.contact_email, { field: 'contact_email' }),
      ],
    );
    await audit(req, 'org.create', { entity: 'org', meta: { kind } });
  } catch (err) {
    if (err instanceof V.ValidationError) {
      return res.status(400).type('html').send(errorPage({ user: req.user, csrf: req.session.csrf, code: 400, message: Object.values(err.errors).join(' ') }));
    }
    throw err;
  }
  res.redirect('/admin/orgs?m=org');
});

// --------------------------------------------------------------------- users
adminRouter.get('/users', async (req, res) => {
  const users = await query(
    `select u.id, u.name, u.email, u.role, u.status, u.last_login_at, o.name as org_name
       from users u left join orgs o on o.id = u.org_id order by u.role, u.name`,
  );
  const orgs = await query("select id, name, kind from orgs where kind in ('hospital','clinic','agent') order by name");
  const created = req.query.created
    ? { email: String(req.query.created_email || ''), password: String(req.query.created || '') }
    : null;
  res.type('html').send(usersPage({ user: req.user, csrf: req.session.csrf, users, orgs, created }));
});

adminRouter.post('/users', csrfProtect, async (req, res) => {
  const role = ['staff', 'partner', 'agent'].includes(req.body.role) ? req.body.role : 'staff';
  const orgId = String(req.body.org_id || '').trim() ? Number(req.body.org_id) : null;
  try {
    const name = V.str(req.body.name, { field: 'name', max: 120, required: true });
    const email = V.email(req.body.email, { field: 'email', required: true });
    if (role !== 'staff' && !orgId) throw new V.ValidationError({ org_id: 'A partner or agent user needs an organisation.' });
    if (orgId) {
      const org = await one('select id, kind from orgs where id = $1', [orgId]);
      if (!org) throw new V.ValidationError({ org_id: 'That organisation does not exist.' });
      if (role === 'partner' && !['hospital', 'clinic'].includes(org.kind)) throw new V.ValidationError({ org_id: 'Partner users belong to a hospital or clinic.' });
      if (role === 'agent' && org.kind !== 'agent') throw new V.ValidationError({ org_id: 'Agent users belong to an agent organisation.' });
    }
    const existing = await one('select id from users where email = $1', [email]);
    if (existing) throw new V.ValidationError({ email: 'That email already has an account.' });

    const password = generatePassword();
    if (passwordProblems(password)) throw new Error('generated password failed policy');
    await query(
      `insert into users (email, name, role, org_id, password_hash, must_change_password)
       values ($1,$2,$3,$4,$5,true)`,
      [email, name, role, orgId, hashPassword(password)],
    );
    await audit(req, 'user.create', { entity: 'user', meta: { role, org_id: orgId } });
    res.redirect(`/admin/users?created=${encodeURIComponent(password)}&created_email=${encodeURIComponent(email)}`);
  } catch (err) {
    if (err instanceof V.ValidationError) {
      return res.status(400).type('html').send(errorPage({ user: req.user, csrf: req.session.csrf, code: 400, message: Object.values(err.errors).join(' ') }));
    }
    throw err;
  }
});

// --------------------------------------------------------------------- audit
adminRouter.get('/audit', async (req, res) => {
  const rows = await query('select * from audit_log order by at desc limit 200');
  const total = await one('select count(*)::int as n from audit_log');
  res.type('html').send(auditPage({ user: req.user, csrf: req.session.csrf, rows, total: total.n }));
});

// ------------------------------------------------------------------ settings
adminRouter.get('/settings', async (req, res) => {
  const settings = await allSettings();
  res.type('html').send(settingsPage({ user: req.user, csrf: req.session.csrf, settings, message: msg(req) }));
});

adminRouter.post('/settings', csrfProtect, async (req, res) => {
  try {
    const consent = V.str(req.body.consent_version, { field: 'consent_version', max: 40, required: true });
    const days = V.int(req.body.retention_days, { field: 'retention_days', min: 30, max: 3650 });
    await setSetting('consent_version', consent);
    await setSetting('retention_days', days);
    await audit(req, 'settings.update', { meta: { consent_version: consent, retention_days: days } });
  } catch (err) {
    if (err instanceof V.ValidationError) {
      return res.status(400).type('html').send(errorPage({ user: req.user, csrf: req.session.csrf, code: 400, message: Object.values(err.errors).join(' ') }));
    }
    throw err;
  }
  res.redirect('/admin/settings?m=settings');
});
