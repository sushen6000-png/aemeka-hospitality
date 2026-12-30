// Authentication: password hashing, sessions, cookies, CSRF.
import crypto from 'node:crypto';
import { config } from './config.js';
import { one, query } from './db.js';
import { randomToken, sha256, timingSafeEqual } from './lib/refs.js';
import { audit, clientIp } from './lib/audit.js';

const SCRYPT = { N: 16384, r: 8, p: 1, keylen: 64 };
const DUMMY_HASH = 'scrypt$16384$8$1$' + '0'.repeat(32) + '$' + '0'.repeat(128);

export function hashPassword(password) {
  const salt = crypto.randomBytes(16);
  const hash = crypto.scryptSync(password, salt, SCRYPT.keylen, {
    N: SCRYPT.N, r: SCRYPT.r, p: SCRYPT.p, maxmem: 96 * 1024 * 1024,
  });
  return `scrypt$${SCRYPT.N}$${SCRYPT.r}$${SCRYPT.p}$${salt.toString('hex')}$${hash.toString('hex')}`;
}

export function verifyPassword(stored, password) {
  try {
    const [scheme, N, r, p, saltHex, hashHex] = String(stored).split('$');
    if (scheme !== 'scrypt') return false;
    const expected = Buffer.from(hashHex, 'hex');
    const actual = crypto.scryptSync(String(password), Buffer.from(saltHex, 'hex'), expected.length, {
      N: Number(N), r: Number(r), p: Number(p), maxmem: 96 * 1024 * 1024,
    });
    return crypto.timingSafeEqual(actual, expected);
  } catch {
    return false;
  }
}

export function passwordProblems(password) {
  if (typeof password !== 'string' || password.length < 12) return 'Use at least 12 characters.';
  if (password.length > 200) return 'That password is too long.';
  if (!/[A-Za-z]/.test(password) || !/\d/.test(password)) return 'Mix letters and numbers.';
  return null;
}

export function generatePassword() {
  // Readable but random: 5 groups of 4 from an unambiguous alphabet.
  const alphabet = 'abcdefghijkmnpqrstuvwxyzABCDEFGHJKLMNPQRSTUVWXYZ23456789';
  let out = '';
  for (let i = 0; i < 20; i += 1) out += alphabet[crypto.randomInt(alphabet.length)];
  return `${out.slice(0, 4)}-${out.slice(4, 8)}-${out.slice(8, 12)}-${out.slice(12, 16)}-${out.slice(16, 20)}`;
}

// ------------------------------------------------------------------ cookies
function parseCookies(header) {
  const out = {};
  String(header || '')
    .split(';')
    .forEach((part) => {
      const i = part.indexOf('=');
      if (i > 0) out[part.slice(0, i).trim()] = decodeURIComponent(part.slice(i + 1).trim());
    });
  return out;
}

function cookieAttributes(maxAgeSeconds) {
  const attrs = ['Path=/', 'HttpOnly', 'SameSite=Lax', `Max-Age=${maxAgeSeconds}`];
  if (config.isProd) attrs.push('Secure');
  return attrs.join('; ');
}

export function readSessionToken(req) {
  return parseCookies(req.headers.cookie)[config.cookieName] || null;
}

function setCookie(res, value, maxAgeSeconds) {
  res.append('Set-Cookie', `${config.cookieName}=${encodeURIComponent(value)}; ${cookieAttributes(maxAgeSeconds)}`);
}

// ----------------------------------------------------------------- sessions
export async function createSession(user, req, res) {
  const token = randomToken(32);
  const csrf = randomToken(24);
  const hours = config.sessionHours;
  await query(
    `insert into sessions (id_hash, user_id, csrf_token, ip, user_agent, expires_at)
     values ($1,$2,$3,$4,$5, now() + make_interval(hours => $6))`,
    [sha256(token), user.id, csrf, clientIp(req), String(req.get('user-agent') || '').slice(0, 200), hours],
  );
  setCookie(res, token, hours * 3600);
  return { token, csrf };
}

export async function loadSession(req) {
  const token = readSessionToken(req);
  if (!token) return null;
  const row = await one(
    `select s.id_hash, s.user_id, s.csrf_token, s.expires_at, s.last_seen_at, s.revoked_at,
            u.id, u.email, u.name, u.role, u.org_id, u.status, u.must_change_password
       from sessions s join users u on u.id = s.user_id
      where s.id_hash = $1`,
    [sha256(token)],
  );
  if (!row || row.revoked_at) return null;
  const now = Date.now();
  if (new Date(row.expires_at).getTime() < now) return null;
  const idleMs = config.sessionIdleMinutes * 60_000;
  if (now - new Date(row.last_seen_at).getTime() > idleMs) {
    await query('update sessions set revoked_at = now() where id_hash = $1', [row.id_hash]);
    return null;
  }
  if (row.status !== 'active') return null;
  await query('update sessions set last_seen_at = now() where id_hash = $1', [row.id_hash]);
  return {
    session: { idHash: row.id_hash, csrf: row.csrf_token, expiresAt: row.expires_at },
    user: {
      id: Number(row.id),
      email: row.email,
      name: row.name,
      role: row.role,
      orgId: row.org_id === null ? null : Number(row.org_id),
      mustChangePassword: row.must_change_password,
    },
  };
}

export async function revokeSession(req, res) {
  const token = readSessionToken(req);
  if (token) await query('update sessions set revoked_at = now() where id_hash = $1', [sha256(token)]);
  setCookie(res, '', 0);
}

// -------------------------------------------------------------------- login
export async function authenticate(emailInput, passwordInput, req) {
  const email = String(emailInput || '').trim().toLowerCase();
  const row = await one('select * from users where email = $1', [email]);
  if (!row) {
    verifyPassword(DUMMY_HASH, passwordInput); // same cost as a real check
    return { error: 'Email or password is not correct.' };
  }
  if (row.locked_until && new Date(row.locked_until).getTime() > Date.now()) {
    return { error: 'Too many attempts. Try again in 15 minutes.' };
  }
  if (!verifyPassword(row.password_hash, passwordInput)) {
    const failed = Number(row.failed_logins) + 1;
    await query(
      `update users set failed_logins = $2,
         locked_until = case when $2 >= 5 then now() + interval '15 minutes' else locked_until end
       where id = $1`,
      [row.id, failed],
    );
    await audit(req, 'login.fail', { entity: 'user', entityId: row.id, actor: { id: row.id, role: row.role, email: row.email } });
    return { error: 'Email or password is not correct.' };
  }
  if (row.status !== 'active') return { error: 'This account is suspended.' };
  await query('update users set failed_logins = 0, locked_until = null, last_login_at = now() where id = $1', [row.id]);
  return {
    user: {
      id: Number(row.id),
      email: row.email,
      name: row.name,
      role: row.role,
      orgId: row.org_id === null ? null : Number(row.org_id),
      mustChangePassword: row.must_change_password,
    },
  };
}

// -------------------------------------------------------------- middleware
export function wantsJson(req) {
  return req.path.startsWith('/api/') || (req.get('accept') || '').includes('application/json');
}

export function requireAuth(...roles) {
  return async (req, res, next) => {
    const loaded = await loadSession(req);
    if (!loaded) {
      if (wantsJson(req)) return res.status(401).json({ error: 'Sign in required.' });
      return res.redirect(`/login?next=${encodeURIComponent(req.originalUrl)}`);
    }
    if (roles.length && !roles.includes(loaded.user.role)) {
      await audit(req, 'auth.forbidden', { entity: 'user', entityId: loaded.user.id, actor: loaded.user, meta: { path: req.path } });
      return res.status(403).type('html').send('<h1>403</h1><p>Your account does not have access to this page.</p>');
    }
    req.user = loaded.user;
    req.session = loaded.session;
    res.locals.user = loaded.user;
    res.locals.csrf = loaded.session.csrf;
    // A one-time password must be replaced before anything else is reachable.
    if (loaded.user.mustChangePassword && req.path !== '/account/password') {
      if (wantsJson(req)) return res.status(403).json({ error: 'Set a new password first.' });
      return res.redirect('/account/password');
    }
    next();
  };
}

export function csrfProtect(req, res, next) {
  if (['GET', 'HEAD', 'OPTIONS'].includes(req.method)) return next();
  const sent = req.get('x-csrf-token') || (req.body && req.body._csrf) || '';
  if (!req.session || !timingSafeEqual(sent, req.session.csrf)) {
    return res.status(403).type('html').send('<h1>403</h1><p>That form expired. Reload the page and try again.</p>');
  }
  next();
}

export const ROLE_HOME = {
  admin: '/admin',
  staff: '/admin',
  partner: '/partner',
  agent: '/agent',
};
