import test from 'node:test';
import assert from 'node:assert/strict';
import { boot, Client, makeUser, makeOrg } from './helpers.js';

let env;
test.before(async () => {
  env = await boot();
});
test.after(async () => {
  await env.close();
});

test('a signed-out visitor is sent to the login page', async () => {
  const c = new Client(env.base);
  const res = await c.raw('/admin');
  assert.equal(res.status, 302);
  assert.match(res.headers.get('location'), /^\/login/);
});

test('a wrong password is refused without saying which part was wrong', async () => {
  await makeUser({ email: 'staff@example.com', role: 'staff', password: 'a-very-long-password1' });
  const c = new Client(env.base);
  const res = await c.login('staff@example.com', 'wrong-password-123');
  assert.equal(res.status, 401);
  const html = await res.text();
  assert.match(html, /Email or password is not correct/);
  assert.doesNotMatch(html, /no such user|unknown email/i);
});

test('sign-in works, the session cookie is HttpOnly and the dashboard loads', async () => {
  const user = await makeUser({ email: 'staff2@example.com', role: 'staff', password: 'a-very-long-password1' });
  const c = new Client(env.base);
  const res = await c.login(user.email, user.password);
  assert.equal(res.status, 302);
  assert.equal(res.headers.get('location'), '/admin');
  const setCookie = res.headers.getSetCookie().join(';');
  assert.match(setCookie, /HttpOnly/);
  assert.match(setCookie, /SameSite=Lax/);

  const page = await c.get('/admin');
  assert.equal(page.res.status, 200);
  assert.match(page.html, /Case desk/);
});

test('a one-time password must be changed before the desk opens', async () => {
  const { query } = await import('../src/db.js');
  const { hashPassword } = await import('../src/auth.js');
  await query(
    `insert into users (email, name, role, password_hash, must_change_password) values ($1,'New Staff','staff',$2,true)`,
    ['newstaff@example.com', hashPassword('temporary-password1')],
  );
  const c = new Client(env.base);
  const res = await c.login('newstaff@example.com', 'temporary-password1');
  assert.equal(res.headers.get('location'), '/account/password');

  const blocked = await c.raw('/admin');
  assert.equal(blocked.status, 302);
  assert.equal(blocked.headers.get('location'), '/account/password');

  const form = await c.get('/account/password');
  assert.equal(form.res.status, 200);
  const change = await c.postForm('/account/password', {
    current: 'temporary-password1',
    next: 'a-brand-new-password2',
    confirm: 'a-brand-new-password2',
  });
  assert.equal(change.res.status, 302);
  assert.equal(change.res.headers.get('location'), '/admin');

  const after = await c.get('/admin');
  assert.equal(after.res.status, 200);
});

test('a form post without the CSRF token is refused', async () => {
  const user = await makeUser({ email: 'staff3@example.com', role: 'staff', password: 'a-very-long-password1' });
  const c = new Client(env.base);
  await c.login(user.email, user.password);
  const res = await c.raw('/admin/orgs', {
    method: 'POST',
    headers: { 'content-type': 'application/x-www-form-urlencoded' },
    body: new URLSearchParams({ name: 'Sneaky Hospital', kind: 'hospital' }).toString(),
  });
  assert.equal(res.status, 403);
});

test('a partner account cannot open the staff desk', async () => {
  const orgId = await makeOrg('hospital', 'Access Test Hospital');
  const user = await makeUser({ email: 'partner.access@example.com', role: 'partner', orgId, password: 'a-very-long-password1' });
  const c = new Client(env.base);
  await c.login(user.email, user.password);
  const res = await c.raw('/admin');
  assert.equal(res.status, 403);
});

test('signing out revokes the session', async () => {
  const user = await makeUser({ email: 'staff4@example.com', role: 'staff', password: 'a-very-long-password1' });
  const c = new Client(env.base);
  await c.login(user.email, user.password);
  await c.get('/admin');
  const out = await c.postForm('/logout');
  assert.equal(out.res.status, 302);
  const after = await c.raw('/admin');
  assert.equal(after.status, 302);
  assert.match(after.headers.get('location'), /^\/login/);
});

test('five wrong passwords lock the account, and no session is created', async () => {
  const user = await makeUser({ email: 'lockme@example.com', role: 'staff', password: 'a-very-long-password1' });
  const c = new Client(env.base);
  for (let i = 0; i < 5; i += 1) await c.login(user.email, `wrong-${i}-password`, '198.51.100.200');

  const { one } = await import('../src/db.js');
  const row = await one('select failed_logins, locked_until from users where email = $1', [user.email]);
  assert.ok(Number(row.failed_logins) >= 5, 'failed attempts counted');
  assert.ok(row.locked_until, 'account locked');

  const res = await c.login(user.email, user.password);
  assert.ok([401, 429].includes(res.status), `expected a refusal, got ${res.status}`);

  const sessions = await one(
    'select 1 from sessions s join users u on u.id = s.user_id where u.email = $1 and s.revoked_at is null',
    [user.email],
  );
  assert.equal(sessions, null, 'no session issued');
});
