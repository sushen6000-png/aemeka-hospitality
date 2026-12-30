// Test harness: a throwaway PGlite database and a real HTTP server per file.
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';

export async function boot() {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'aemeka-test-'));
  process.env.PGLITE_DIR = path.join(dir, 'db');
  process.env.DATA_DIR = path.join(dir, 'data');
  process.env.NODE_ENV = 'test';
  process.env.PUBLIC_SITE_ORIGINS = 'https://site.example';

  const { initDb, closeDb } = await import('../src/db.js');
  const { migrate } = await import('../db/migrate.js');
  const { createApp } = await import('../src/app.js');

  await initDb();
  await migrate();
  const app = createApp();
  const server = app.listen(0, '127.0.0.1');
  await new Promise((resolve) => server.once('listening', resolve));
  const base = `http://127.0.0.1:${server.address().port}`;

  return {
    base,
    dir,
    async close() {
      await new Promise((resolve) => server.close(resolve));
      await closeDb();
      fs.rmSync(dir, { recursive: true, force: true });
    },
  };
}

export class Client {
  constructor(base) {
    this.base = base;
    this.cookies = new Map();
    this.csrf = null;
  }

  cookieHeader() {
    return [...this.cookies.entries()].map(([k, v]) => `${k}=${v}`).join('; ');
  }

  absorb(res) {
    const list = typeof res.headers.getSetCookie === 'function' ? res.headers.getSetCookie() : [];
    for (const raw of list) {
      const pair = raw.split(';')[0];
      const i = pair.indexOf('=');
      if (i > 0) this.cookies.set(pair.slice(0, i), pair.slice(i + 1));
    }
  }

  async raw(pathname, options = {}) {
    const headers = { ...(options.headers || {}) };
    if (this.cookies.size) headers.cookie = this.cookieHeader();
    const res = await fetch(`${this.base}${pathname}`, { ...options, headers, redirect: 'manual' });
    this.absorb(res);
    return res;
  }

  async get(pathname) {
    const res = await this.raw(pathname);
    const html = await res.text();
    const m = html.match(/name="_csrf" value="([^"]+)"/);
    if (m) this.csrf = m[1];
    return { res, html };
  }

  async postForm(pathname, form = {}) {
    const body = new URLSearchParams({ ...(this.csrf ? { _csrf: this.csrf } : {}), ...form });
    const res = await this.raw(pathname, {
      method: 'POST',
      headers: { 'content-type': 'application/x-www-form-urlencoded' },
      body: body.toString(),
    });
    return { res, html: await res.text() };
  }

  async login(email, password, ip = null) {
    const headers = { 'content-type': 'application/x-www-form-urlencoded' };
    if (ip) headers['x-forwarded-for'] = ip;
    const res = await this.raw('/login', {
      method: 'POST',
      headers,
      body: new URLSearchParams({ email, password }).toString(),
    });
    return res;
  }
}

export async function makeUser({ email, name = 'Test User', role = 'staff', orgId = null, password = 'correct-horse-battery' }) {
  const { query } = await import('../src/db.js');
  const { hashPassword } = await import('../src/auth.js');
  const rows = await query(
    `insert into users (email, name, role, org_id, password_hash, must_change_password)
     values ($1,$2,$3,$4,$5,false) returning id`,
    [email, name, role, orgId, hashPassword(password)],
  );
  return { id: Number(rows[0].id), email, password };
}

export async function makeOrg(kind, name) {
  const { query } = await import('../src/db.js');
  const rows = await query(`insert into orgs (kind, name, status) values ($1,$2,'active') returning id`, [kind, name]);
  return Number(rows[0].id);
}
