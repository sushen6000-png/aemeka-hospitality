// Public API: the website's enquiry form and a health check. No cookies, no
// session, no read access — this surface can only create a case.
import express from 'express';
import { config } from '../config.js';
import { upload, removeUpload } from '../lib/upload.js';
import * as V from '../lib/validate.js';
import { createCase, saveDocuments } from '../lib/casework.js';
import { hit } from '../lib/ratelimit.js';
import { audit, clientIp } from '../lib/audit.js';
import { notifyStaff } from '../lib/notify.js';
import { getSetting } from '../lib/settings.js';
import { one } from '../db.js';

export const publicRouter = express.Router();

const KIND_FROM_IAM = {
  'a patient or family member': 'patient',
  'a hospital or clinic': 'hospital',
  'a hotel or serviced apartment': 'hotel',
  'a travel company or airline': 'travel',
  'an agent, insurer or employer': 'agent',
};
const KINDS = ['patient', 'hospital', 'hotel', 'travel', 'agent', 'other'];

// CORS: only the configured website origins may call this from a browser.
publicRouter.use((req, res, next) => {
  const origin = req.get('origin');
  if (origin && config.allowedOrigins.includes(origin.replace(/\/$/, ''))) {
    res.set('Access-Control-Allow-Origin', origin);
    res.set('Vary', 'Origin');
    res.set('Access-Control-Allow-Headers', 'content-type');
    res.set('Access-Control-Allow-Methods', 'POST, GET, OPTIONS');
    res.set('Access-Control-Max-Age', '600');
  }
  if (req.method === 'OPTIONS') return res.status(204).end();
  next();
});

publicRouter.get('/health', async (req, res) => {
  try {
    await one('select 1 as ok');
    res.json({ ok: true, service: 'aemeka-backend', time: new Date().toISOString() });
  } catch {
    res.status(503).json({ ok: false });
  }
});

function multerArray(req, res, next) {
  upload.array('files', config.uploadMaxFiles)(req, res, (err) => {
    if (!err) return next();
    const message =
      err.code === 'LIMIT_FILE_SIZE'
        ? `Each file must be under ${Math.round(config.uploadMaxBytes / (1024 * 1024))} MB.`
        : err.code === 'LIMIT_FILE_COUNT'
          ? `Up to ${config.uploadMaxFiles} files at a time.`
          : err.message === 'UNSUPPORTED_TYPE'
            ? 'Only PDF, JPG, PNG, WebP or HEIC files.'
            : 'The upload could not be read.';
    return res.status(400).json({ ok: false, errors: { files: message } });
  });
}

publicRouter.post('/intake', multerArray, async (req, res) => {
  const files = req.files || [];
  const cleanup = () => files.forEach((f) => removeUpload(f));
  const body = req.body || {};

  try {
    // Honeypot: a field no human sees. Filled in means a bot.
    if (String(body.website || '').trim()) {
      cleanup();
      await audit(req, 'intake.honeypot');
      return res.status(200).json({ ok: true, ref: null });
    }

    const ip = clientIp(req);
    const perIp = await hit(`intake:ip:${ip}`, 6, 3600);
    const global = await hit('intake:global', 300, 3600);
    if (!perIp.allowed || !global.allowed) {
      cleanup();
      await audit(req, 'intake.ratelimited', { meta: { count: perIp.count } });
      return res.status(429).json({ ok: false, errors: { form: 'Too many enquiries from this connection. Try again later, or email us directly.' } });
    }

    const kindInput = String(body.kind || '').toLowerCase();
    const kind = KINDS.includes(kindInput)
      ? kindInput
      : KIND_FROM_IAM[String(body.iam || '').toLowerCase()] || 'patient';

    const data = {
      full_name: V.str(body.name ?? body.full_name, { field: 'name', max: V.LIMITS.name, required: true }),
      email: V.email(body.email, { field: 'email', required: true }),
      country: V.str(body.country, { field: 'country', max: V.LIMITS.country, required: true }),
      phone: V.phone(body.phone, { field: 'phone' }),
      whatsapp: V.phone(body.whatsapp, { field: 'whatsapp' }),
      city: V.str(body.city, { field: 'city', max: V.LIMITS.city }),
      nationality: V.str(body.nationality, { field: 'nationality', max: V.LIMITS.country }),
      preferred_language: V.str(body.language, { field: 'language', max: V.LIMITS.language }),
      date_of_birth: V.isoDate(body.date_of_birth, { field: 'date_of_birth' }),
      sex: V.oneOf(body.sex, ['female', 'male', 'other', 'undisclosed'], { field: 'sex' }),
      enquiry_kind: kind,
      source: 'website',
      treatment_interest: V.str(body.treatment, { field: 'treatment', max: V.LIMITS.treatment }),
      treatment_detail: V.str(body.treatment_detail, { field: 'treatment_detail', max: 500 }),
      diagnosis_summary: V.str(body.diagnosis, { field: 'diagnosis', max: 2000 }),
      travel_window: V.str(body.when, { field: 'when', max: V.LIMITS.window }),
      budget_note: V.str(body.budget, { field: 'budget', max: 300 }),
      message: V.str(body.message, { field: 'message', max: V.LIMITS.message }),
      idempotency_key: V.str(body.idempotency_key, { field: 'idempotency_key', max: 120 }),
    };

    const consent = V.bool(body.consent);
    if (!consent) {
      cleanup();
      return res.status(400).json({ ok: false, errors: { consent: 'Please tick the box so we know we may reply and keep your details.' } });
    }
    data.consent_version = await getSetting('consent_version');
    data.consent_at = new Date();

    const row = await createCase(data, { actorLabel: 'website' });
    if (row.idempotencyReplay) {
      cleanup();
    } else {
      if (files.length) {
        await saveDocuments(row.id, files, { user: null, kind: 'medical_report', uploadedByKind: 'patient' });
      }
      await audit(req, 'intake.created', { entity: 'case', entityId: row.id, meta: { kind, files: files.length } });
      await notifyStaff('case.created', {
        ref: row.ref,
        kind,
        country: data.country,
        treatment: data.treatment_interest,
        files: files.length,
      });
    }

    return res.status(201).json({
      ok: true,
      ref: row.ref,
      message: 'Thank you. Your enquiry is with our team and we will reply within two working days.',
    });
  } catch (err) {
    cleanup();
    if (err instanceof V.ValidationError) {
      return res.status(400).json({ ok: false, errors: err.errors });
    }
    console.error('intake failed', err);
    return res.status(500).json({ ok: false, errors: { form: 'Something went wrong on our side. Please email us directly and we will pick it up.' } });
  }
});
