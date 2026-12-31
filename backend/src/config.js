// Configuration, read once at boot from the environment.
import path from 'node:path';

const int = (v, d) => {
  const n = Number.parseInt(v ?? '', 10);
  return Number.isFinite(n) ? n : d;
};

const env = process.env.NODE_ENV || 'development';

export const config = {
  env,
  isProd: env === 'production',
  port: int(process.env.PORT, 8080),

  databaseUrl: process.env.DATABASE_URL || '',
  pgliteDir: process.env.PGLITE_DIR || '',

  dataDir: path.resolve(process.env.DATA_DIR || './data'),
  // 'db' keeps uploaded files in Postgres (works on a host with no disk);
  // 'disk' writes them under DATA_DIR/uploads (needs a persistent volume).
  uploadStore: (process.env.UPLOAD_STORE || 'db').toLowerCase() === 'disk' ? 'disk' : 'db',
  uploadsDir: path.resolve(process.env.DATA_DIR || './data', 'uploads'),

  allowedOrigins: (process.env.PUBLIC_SITE_ORIGINS || '')
    .split(',')
    .map((s) => s.trim().replace(/\/$/, ''))
    .filter(Boolean),

  consentVersion: process.env.CONSENT_VERSION || '2026-12-29',
  sessionHours: int(process.env.SESSION_HOURS, 12),
  sessionIdleMinutes: int(process.env.SESSION_IDLE_MINUTES, 60),

  cookieName: 'aemeka_session',
  uploadMaxBytes: 8 * 1024 * 1024,
  uploadMaxFiles: 3,
  uploadTypes: ['application/pdf', 'image/jpeg', 'image/png', 'image/heic', 'image/webp'],
  bodyLimit: '256kb',

  brand: {
    name: 'AEMEKA Hospitality',
    email: process.env.SITE_EMAIL || 'sushen6000@gmail.com',
  },
};

export const CASE_STATUSES = [
  'new', 'triaged', 'contacted', 'records_received', 'estimate_requested',
  'estimate_received', 'confirmed', 'visa', 'travelling', 'treated', 'aftercare',
  'closed', 'lost',
];

export const STATUS_LABELS = {
  new: 'New',
  triaged: 'Triaged',
  contacted: 'Contacted',
  records_received: 'Records received',
  estimate_requested: 'Estimate requested',
  estimate_received: 'Estimate received',
  confirmed: 'Confirmed',
  visa: 'Visa',
  travelling: 'Travelling',
  treated: 'Treated',
  aftercare: 'Aftercare',
  closed: 'Closed',
  lost: 'Lost',
};

// Which statuses a partner (hospital) may move a case into, and which an agent may.
export const PARTNER_STATUSES = ['estimate_requested', 'estimate_received', 'confirmed', 'treated'];
export const AGENT_STATUSES = [];
