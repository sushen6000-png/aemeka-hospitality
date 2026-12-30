// Audit log. Every login, every case read and every change writes a row.
// No medical detail and no contact detail goes into meta — ids and counts only.
import { query } from '../db.js';

export async function audit(req, action, { entity = null, entityId = null, meta = {}, actor = null } = {}) {
  const user = actor || (req && req.user) || null;
  const ip = req ? clientIp(req) : null;
  const ua = req ? String(req.get('user-agent') || '').slice(0, 200) : null;
  try {
    await query(
      `insert into audit_log (actor_user_id, actor_role, actor_label, action, entity, entity_id, ip, user_agent, meta)
       values ($1,$2,$3,$4,$5,$6,$7,$8,$9)`,
      [
        user ? user.id : null,
        user ? user.role : null,
        user ? user.email : 'anonymous',
        action,
        entity,
        entityId === null ? null : String(entityId),
        ip,
        ua,
        JSON.stringify(meta || {}),
      ],
    );
  } catch (err) {
    // An audit failure must never take the request down, but it must be loud.
    console.error('audit write failed', action, err.message);
  }
}

export function clientIp(req) {
  const fwd = req.headers['x-forwarded-for'];
  const raw = (Array.isArray(fwd) ? fwd[0] : fwd || '').split(',')[0].trim() || req.ip || '';
  return raw.replace(/^::ffff:/, '').slice(0, 60);
}
