// Sign-in, sign-out and password change.
import express from 'express';
import { authenticate, createSession, revokeSession, loadSession, requireAuth, csrfProtect, ROLE_HOME, passwordProblems, hashPassword, verifyPassword } from '../auth.js';
import { query, one } from '../db.js';
import { hit } from '../lib/ratelimit.js';
import { audit, clientIp } from '../lib/audit.js';
import { loginPage, passwordPage } from '../views/pages.js';

export const authRouter = express.Router();

const safeNext = (value) => {
  const s = String(value || '');
  return s.startsWith('/') && !s.startsWith('//') ? s : null;
};

authRouter.get('/', async (req, res) => {
  const loaded = await loadSession(req);
  if (!loaded) return res.redirect('/login');
  if (loaded.user.mustChangePassword) return res.redirect('/account/password');
  return res.redirect(ROLE_HOME[loaded.user.role] || '/login');
});

authRouter.get('/login', async (req, res) => {
  const loaded = await loadSession(req);
  if (loaded) return res.redirect(ROLE_HOME[loaded.user.role] || '/');
  res.type('html').send(loginPage({ next: safeNext(req.query.next) || '' }));
});

authRouter.post('/login', async (req, res) => {
  const email = String(req.body.email || '').slice(0, 200);
  const password = String(req.body.password || '').slice(0, 200);
  const next = safeNext(req.body.next);

  const byIp = await hit(`login:ip:${clientIp(req)}`, 30, 900);
  const byAccount = await hit(`login:email:${email.toLowerCase()}`, 5, 900);
  if (!byIp.allowed || !byAccount.allowed) {
    await audit(req, 'login.ratelimited', { meta: { email } });
    return res.status(429).type('html').send(loginPage({ error: 'Too many attempts. Try again in 15 minutes.', next: next || '' }));
  }

  const result = await authenticate(email, password, req);
  if (result.error) {
    return res.status(401).type('html').send(loginPage({ error: result.error, next: next || '' }));
  }
  await createSession(result.user, req, res);
  await audit(req, 'login.success', { entity: 'user', entityId: result.user.id, actor: result.user });
  if (result.user.mustChangePassword) return res.redirect('/account/password');
  return res.redirect(next || ROLE_HOME[result.user.role] || '/');
});

authRouter.post('/logout', requireAuth(), csrfProtect, async (req, res) => {
  await audit(req, 'logout');
  await revokeSession(req, res);
  res.redirect('/login');
});

authRouter.get('/account/password', requireAuth(), async (req, res) => {
  res.type('html').send(passwordPage({ user: req.user, csrf: req.session.csrf }));
});

authRouter.post('/account/password', requireAuth(), csrfProtect, async (req, res) => {
  const current = String(req.body.current || '');
  const next = String(req.body.next || '');
  const confirm = String(req.body.confirm || '');
  const render = (error, notice) =>
    res.status(400).type('html').send(passwordPage({ user: req.user, csrf: req.session.csrf, error, notice }));

  if (next !== confirm) return render('The two new passwords do not match.');
  const problem = passwordProblems(next);
  if (problem) return render(problem);

  const row = await one('select password_hash from users where id = $1', [req.user.id]);
  if (!row || !verifyPassword(row.password_hash, current)) return render('Your current password is not correct.');

  await query('update users set password_hash = $2, must_change_password = false where id = $1', [req.user.id, hashPassword(next)]);
  // Every other session for this account is signed out.
  await query('update sessions set revoked_at = now() where user_id = $1 and id_hash <> $2', [req.user.id, req.session.idHash]);
  await audit(req, 'password.changed', { entity: 'user', entityId: req.user.id });
  return res.redirect(ROLE_HOME[req.user.role] || '/');
});
