// Input validation. Every public field is length-capped and type-checked here;
// nothing from a request reaches SQL without passing through a parameter.
export const LIMITS = {
  name: 120,
  email: 200,
  phone: 40,
  country: 80,
  city: 80,
  language: 60,
  treatment: 160,
  window: 80,
  message: 4000,
  note: 4000,
  ref: 40,
};

const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
const PHONE_RE = /^[+()\-\s\d]{6,40}$/;

export class ValidationError extends Error {
  constructor(errors) {
    super('Validation failed');
    this.name = 'ValidationError';
    this.errors = errors; // { field: message }
  }
}

export function str(value, { field, max = 200, required = false, min = 0 } = {}) {
  const raw = typeof value === 'string' ? value : value === undefined || value === null ? '' : String(value);
  const trimmed = raw.replace(/\u0000/g, '').trim();
  if (required && !trimmed) throw new ValidationError({ [field]: `${field} is required.` });
  if (trimmed.length > max) throw new ValidationError({ [field]: `${field} is too long (max ${max}).` });
  if (trimmed && trimmed.length < min) throw new ValidationError({ [field]: `${field} is too short.` });
  return trimmed || null;
}

export function email(value, { field = 'email', required = false } = {}) {
  const s = str(value, { field, max: LIMITS.email, required });
  if (!s) return null;
  const lower = s.toLowerCase();
  if (!EMAIL_RE.test(lower)) throw new ValidationError({ [field]: 'That email address does not look right.' });
  return lower;
}

export function phone(value, { field = 'phone' } = {}) {
  const s = str(value, { field, max: LIMITS.phone });
  if (!s) return null;
  if (!PHONE_RE.test(s)) throw new ValidationError({ [field]: 'Use digits, spaces, + ( ) or - only.' });
  return s;
}

export function oneOf(value, allowed, { field, required = false, fallback = null } = {}) {
  const s = str(value, { field, max: 60 });
  if (!s) {
    if (required) throw new ValidationError({ [field]: `${field} is required.` });
    return fallback;
  }
  if (!allowed.includes(s)) throw new ValidationError({ [field]: `${field} is not a valid choice.` });
  return s;
}

export function isoDate(value, { field = 'date' } = {}) {
  const s = str(value, { field, max: 10 });
  if (!s) return null;
  if (!/^\d{4}-\d{2}-\d{2}$/.test(s)) throw new ValidationError({ [field]: `${field} must be YYYY-MM-DD.` });
  const d = new Date(`${s}T00:00:00Z`);
  if (Number.isNaN(d.getTime())) throw new ValidationError({ [field]: `${field} is not a real date.` });
  return s;
}

export function int(value, { field = 'value', min = 0, max = 1_000_000 } = {}) {
  const n = Number.parseInt(value, 10);
  if (!Number.isFinite(n)) throw new ValidationError({ [field]: `${field} must be a number.` });
  if (n < min || n > max) throw new ValidationError({ [field]: `${field} is out of range.` });
  return n;
}

export function decimal(value, { field = 'amount', min = 0.01, max = 100_000_000 } = {}) {
  const n = Number(String(value ?? '').replace(/,/g, ''));
  if (!Number.isFinite(n)) throw new ValidationError({ [field]: `${field} must be a number.` });
  if (n < min || n > max) throw new ValidationError({ [field]: `${field} is out of range.` });
  return Math.round(n * 100) / 100;
}

export function bool(value) {
  return value === true || value === 'true' || value === 'on' || value === '1' || value === 'yes';
}

// Collect a whole form in one pass so the user sees every problem at once.
export function collect(fn) {
  try {
    return { ok: true, value: fn() };
  } catch (err) {
    if (err instanceof ValidationError) return { ok: false, errors: err.errors };
    throw err;
  }
}
