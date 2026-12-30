// Partner portal: a hospital sees only the cases assigned to its own
// organisation, can update a limited set of statuses, upload documents and
// record its own estimate.
import express from 'express';
import { PARTNER_STATUSES, CASE_STATUSES } from '../config.js';
import { query, one } from '../db.js';
import { requireAuth, csrfProtect } from '../auth.js';
import { findCaseForUser } from '../lib/access.js';
import { loadBundle, addNote, setStatus, addEstimate, saveDocuments } from '../lib/casework.js';
import { upload } from '../lib/upload.js';
import { sendDocument } from '../lib/documents.js';
import { audit } from '../lib/audit.js';
import * as V from '../lib/validate.js';
import { caseListPage, caseDetailPage, errorPage } from '../views/pages.js';

export const partnerRouter = express.Router();

const MSG = { status: 'Status updated.', note: 'Note added.', estimate: 'Estimate recorded.', doc: 'Document uploaded.' };
const msg = (req) => MSG[String(req.query.m || '')] || '';
const notFound = (res) => res.status(404).type('html').send(errorPage({ code: 404, message: 'No such case, or it is not assigned to you.' }));

partnerRouter.use(requireAuth('partner'));

partnerRouter.get('/', async (req, res) => {
  const filters = { status: CASE_STATUSES.includes(String(req.query.status || '')) ? String(req.query.status) : '', q: String(req.query.q || '').slice(0, 80).trim() };
  const where = ['c.hospital_org_id = $1'];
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
  res.type('html').send(caseListPage({ user: req.user, csrf: req.session.csrf, rows, filters, orgs: [], total: total.n, base: '/partner' }));
});

partnerRouter.get('/cases/:id', async (req, res) => {
  const c = await findCaseForUser(req.user, req.params.id);
  if (!c) return notFound(res);
  const bundle = await loadBundle(req.user, c);
  await audit(req, 'case.view', { entity: 'case', entityId: c.id, meta: { as: 'partner', ref: c.ref } });
  res.type('html').send(caseDetailPage({ user: req.user, csrf: req.session.csrf, c, ...bundle, staff: [], orgs: [], message: msg(req) }));
});

partnerRouter.post('/cases/:id/status', csrfProtect, async (req, res) => {
  const c = await findCaseForUser(req.user, req.params.id);
  if (!c) return notFound(res);
  const status = String(req.body.status || '');
  if (!PARTNER_STATUSES.includes(status)) return res.redirect(`/partner/cases/${c.id}`);
  const note = String(req.body.note || '').slice(0, 2000).trim() || null;
  await setStatus(c.id, { from: c.status, to: status, note, user: req.user });
  await audit(req, 'case.status', { entity: 'case', entityId: c.id, meta: { from: c.status, to: status, as: 'partner' } });
  res.redirect(`/partner/cases/${c.id}?m=status`);
});

partnerRouter.post('/cases/:id/note', csrfProtect, async (req, res) => {
  const c = await findCaseForUser(req.user, req.params.id);
  if (!c) return notFound(res);
  const body = String(req.body.body || '').slice(0, 4000).trim();
  if (body) {
    await addNote(c.id, { body, visibility: 'partner', user: req.user });
    await audit(req, 'case.note', { entity: 'case', entityId: c.id, meta: { as: 'partner' } });
  }
  res.redirect(`/partner/cases/${c.id}?m=note`);
});

partnerRouter.post('/cases/:id/estimates', csrfProtect, async (req, res) => {
  const c = await findCaseForUser(req.user, req.params.id);
  if (!c) return notFound(res);
  try {
    const amount = V.decimal(req.body.amount, { field: 'amount' });
    const currency = String(req.body.currency || 'USD').toUpperCase().slice(0, 3);
    if (!/^[A-Z]{3}$/.test(currency)) throw new V.ValidationError({ currency: 'Use a three-letter currency code.' });
    await addEstimate(c.id, {
      orgId: req.user.orgId,
      user: req.user,
      amount,
      currency,
      includes: V.str(req.body.includes, { field: 'includes', max: 2000 }),
      excludes: V.str(req.body.excludes, { field: 'excludes', max: 2000 }),
      stayDays: req.body.stay_days ? V.int(req.body.stay_days, { field: 'stay_days', min: 0, max: 365 }) : null,
      validUntil: V.isoDate(req.body.valid_until, { field: 'valid_until' }),
    });
    await audit(req, 'estimate.add', { entity: 'case', entityId: c.id, meta: { as: 'partner', amount, currency } });
  } catch (err) {
    if (err instanceof V.ValidationError) {
      return res.status(400).type('html').send(errorPage({ user: req.user, csrf: req.session.csrf, code: 400, message: Object.values(err.errors).join(' ') }));
    }
    throw err;
  }
  res.redirect(`/partner/cases/${c.id}?m=estimate`);
});

partnerRouter.post('/cases/:id/documents', csrfProtect, (req, res, next) => {
  upload.array('file', 1)(req, res, (err) => {
    if (err) return res.status(400).type('html').send(errorPage({ user: req.user, csrf: req.session.csrf, code: 400, message: 'That file was not accepted. Use a PDF or image under 8 MB.' }));
    next();
  });
}, async (req, res) => {
  const c = await findCaseForUser(req.user, req.params.id);
  if (!c) return notFound(res);
  const kind = ['medical_report', 'imaging', 'estimate', 'invoice', 'other'].includes(req.body.kind) ? req.body.kind : 'estimate';
  if (req.files && req.files.length) {
    await saveDocuments(c.id, req.files, { user: req.user, kind, uploadedByKind: 'partner' });
    await audit(req, 'document.upload', { entity: 'case', entityId: c.id, meta: { as: 'partner', kind } });
  }
  res.redirect(`/partner/cases/${c.id}?m=doc`);
});

partnerRouter.get('/cases/:id/documents/:docId', async (req, res) => {
  const c = await findCaseForUser(req.user, req.params.id);
  if (!c) return notFound(res);
  const doc = await one('select * from documents where id = $1 and case_id = $2 and deleted_at is null', [req.params.docId, c.id]);
  if (!doc) return notFound(res);
  return sendDocument(req, res, doc);
});
