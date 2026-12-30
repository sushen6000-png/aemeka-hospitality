// Runtime settings stored in the database, so they can change without a deploy.
import { query, one } from '../db.js';

const DEFAULTS = {
  consent_version: process.env.CONSENT_VERSION || '2026-12-29',
  retention_days: '730',
};

export async function getSetting(key) {
  const row = await one('select value from settings where key = $1', [key]);
  return row ? row.value : DEFAULTS[key] ?? null;
}

export async function setSetting(key, value) {
  await query(
    `insert into settings (key, value, updated_at) values ($1,$2, now())
     on conflict (key) do update set value = excluded.value, updated_at = now()`,
    [key, String(value)],
  );
}

export async function allSettings() {
  const rows = await query('select key, value from settings');
  const out = { ...DEFAULTS };
  for (const r of rows) out[r.key] = r.value;
  return out;
}
