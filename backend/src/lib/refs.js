// Identifiers: case references, session tokens, checksums.
import crypto from 'node:crypto';

export function randomToken(bytes = 32) {
  return crypto.randomBytes(bytes).toString('base64url');
}

export function sha256(value) {
  return crypto.createHash('sha256').update(String(value)).digest('hex');
}

export function checksum(buffer) {
  return crypto.createHash('sha256').update(buffer).digest('hex').slice(0, 32);
}

export function timingSafeEqual(a, b) {
  const ba = Buffer.from(String(a ?? ''));
  const bb = Buffer.from(String(b ?? ''));
  if (ba.length !== bb.length) return false;
  return crypto.timingSafeEqual(ba, bb);
}

// AEM-2026-0001 — readable on the phone, unique, no personal data in it.
export async function nextCaseRef(run) {
  const rows = await run("select nextval('case_ref_seq') as n");
  const n = Number(rows[0].n);
  const year = new Date().getUTCFullYear();
  return `AEM-${year}-${String(n).padStart(4, '0')}`;
}
