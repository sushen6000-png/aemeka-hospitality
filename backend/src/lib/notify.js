// Outbound notification hook. Nothing is sent unless NOTIFY_WEBHOOK_URL is set
// (Slack, WhatsApp Cloud API, Make, n8n, a mail relay — anything that takes a
// JSON POST). The payload carries a case reference, never medical detail.
import { config } from '../config.js';

export async function notifyStaff(event, payload) {
  const url = process.env.NOTIFY_WEBHOOK_URL;
  if (!url) return { skipped: true };
  try {
    const res = await fetch(url, {
      method: 'POST',
      headers: { 'content-type': 'application/json' },
      body: JSON.stringify({
        source: 'aemeka-backend',
        env: config.env,
        event,
        at: new Date().toISOString(),
        ...payload,
      }),
      signal: AbortSignal.timeout(5000),
    });
    return { ok: res.ok, status: res.status };
  } catch (err) {
    console.error('notify failed', event, err.message);
    return { ok: false, error: err.message };
  }
}
