// Agent portal: a source-market agent sees the cases they referred, their
// status, and nothing clinical. No documents, no estimate amounts, no hospital
// pricing — an agent is paid a referral fee, not a share of the treatment bill.
import express from 'express';
import { CASE_STATUSES } from '../config.js';
import { query, one } from '../db.js';
import { requireAuth, csrfProtect } from '../auth.js';
import { findCaseForUser } from '../lib/access.js';
import { loadBundle, addNote, createCase } from '../lib/casework.js';
import { audit } from '../lib/audit.js';
import { notifyStaff } from '../lib/notify.js';
import * as V from '../lib/validate.js';
import { getSetting } from '../lib/settings.js';
import { caseListPage, caseDetailPage, referralPage, errorPage } from '../views/pages.js';

export const agentRouter = express.Router();

const MSG = { note: 'Note added.', created: 'Referral received. Our team will contact the patient.' };
const msg = (req) => MSG[String(req.query.m || '')] || '';
const notFound = (res) => res.status(404).type('html').send(errorPage({ code: 404, message: 'No such case, or it is not one of your referrals.' }));

agentRouter.use(requireAuth('agent'));

agentRouter.get('/', async (req, res) => {
  const filters = { status: CASE_STATUSES.includes(String(req.query.status || '')) ? String(req.query.status) : '', q: String(req.query.q || '').slice(0, 80).trim() };
  const where = ['c.agent_org_id = $1'];
  const params = [req.user.orgId];
  if (filters.status) {
    params.push(filters.status);
    where.push(`c.status = $${params.length}`);
  }
  if (filters.q) {
    params.push(`%${filters.q}%`);
    where.push(`(c.ref ilike $${params.length} or p.full_name ilike $${params.length})`);
  }
  const clause = where.join(' and ');
  const rows = await query(
    `select c.id, c.ref, c.status, c.created_at, c.updated_at, c.treatment_interest, c.enquiry_kind,
            p.full_name, p.country, p.city
       from cases c join patients p on p.id = c.patient_id
      where ${clause} order by c.updated_at desc limit 100`,
    params,
  );
  const total = await one(`select count(*)::int as n from cases c join patients p on p.id = c.patient_id where ${clause}`, params);
  res.type('html').send(caseListPage({ user: req.user, csrf: req.session.csrf, rows, filters, orgs: [], total: total.n, base: '/agent' }));
});

agentRouter.get('/cases/new', (req, res) => {
  res.type('html').send(referralPage({ user: req.user, csrf: req.session.csrf }));
});

agentRouter.post('/cases', csrfProtect, async (req, res) => {
  try {
    if (!V.bool(req.body.consent)) {
      throw new V.ValidationError({ consent: 'The patient must agree to be contacted before you send their details.' });
    }
    const data = {
      full_name: V.str(req.body.full_name, { field: 'full_name', max: V.LIMITS.name, required: true }),
      country: V.str(req.body.country, { field: 'country', max: V.LIMITS.country }),
      email: V.email(req.body.email, { field: 'email' }),
      phone: V.phone(req.body.phone, { field: 'phone' }),
      whatsapp: V.phone(req.body.phone, { field: 'whatsapp' }),
      enquiry_kind: 'patient',
      source: 'agent',
      treatment_interest: V.str(req.body.treatment_interest, { field: 'treatment_interest', max: V.LIMITS.treatment }),
      travel_window: V.str(req.body.travel_window, { field: 'travel_window', max: V.LIMITS.window }),
      message: V.str(req.body.message, { field: 'message', max: V.LIMITS.message }),
      agent_org_id: req.user.orgId,
      consent_version: await getSetting('consent_version'),
      consent_at: new Date(),
    };
    const row = await createCase(data, { actor: req.user, actorLabel: `agent:${req.user.email}` });
    await audit(req, 'case.create', { entity: 'case', entityId: row.id, meta: { as: 'agent', ref: row.ref } });
    await notifyStaff('case.referred', { ref: row.ref, agent: req.user.email, country: data.country });
    res.redirect(`/agent/cases/${row.id}?m=created`);
  } catch (err) {
    if (err instanceof V.ValidationError) {
      return res.status(400).type('html').send(referralPage({ user: req.user, csrf: req.session.csrf, errors: err.errors, values: req.body }));
    }
    throw err;
  }
});

agentRouter.get('/cases/:id', async (req, res) => {
  const c = await findCaseForUser(req.user, req.params.id);
  if (!c) return notFound(res);
  const bundle = await loadBundle(req.user, c);
  await audit(req, 'case.view', { entity: 'case', entityId: c.id, meta: { as: 'agent', ref: c.ref } });
  res.type('html').send(caseDetailPage({ user: req.user, csrf: req.session.csrf, c, ...bundle, staff: [], orgs: [], message: msg(req) }));
});

agentRouter.post('/cases/:id/note', csrfProtect, async (req, res) => {
  const c = await findCaseForUser(req.user, req.params.id);
  if (!c) return notFound(res);
  const body = String(req.body.body || '').slice(0, 4000).trim();
  if (body) {
    await addNote(c.id, { body, visibility: 'agent', user: req.user });
    await audit(req, 'case.note', { entity: 'case', entityId: c.id, meta: { as: 'agent' } });
  }
  res.redirect(`/agent/cases/${c.id}?m=note`);
});
