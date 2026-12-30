import test from 'node:test';
import assert from 'node:assert/strict';
import { boot, Client, makeUser, makeOrg } from './helpers.js';

let env;
let admin;
let partner;
let hospitalId;
let caseId;
let ref;

test.before(async () => {
  env = await boot();
  hospitalId = await makeOrg('hospital', 'Workflow Hospital');
  admin = await makeUser({ email: 'admin@workflow.example', role: 'admin', password: 'a-very-long-password1' });
  partner = await makeUser({ email: 'partner@workflow.example', role: 'partner', orgId: hospitalId, password: 'a-very-long-password1' });

  const c = new Client(env.base);
  const res = await c.raw('/api/intake', {
    method: 'POST',
    headers: { 'content-type': 'application/json', 'x-forwarded-for': '203.0.113.90' },
    body: JSON.stringify({
      name: 'Workflow Patient', country: 'Kenya', email: 'workflow@example.com',
      treatment: 'Orthopaedics', when: 'In 1–3 months', message: 'Knee replacement advised.', consent: 'yes',
    }),
  });
  const json = await res.json();
  ref = json.ref;
  const { one } = await import('../src/db.js');
  caseId = Number((await one('select id from cases where ref = $1', [ref])).id);
});

test.after(async () => {
  await env.close();
});

test('staff assign the case, move it, and share a note with the hospital', async () => {
  const c = new Client(env.base);
  await c.login(admin.email, admin.password);
  await c.get(`/admin/cases/${caseId}`);

  const assign = await c.postForm(`/admin/cases/${caseId}/assign`, {
    owner_user_id: String(admin.id),
    priority: 'high',
    hospital_org_id: String(hospitalId),
    agent_org_id: '',
  });
  assert.equal(assign.res.status, 302);

  const status = await c.postForm(`/admin/cases/${caseId}/status`, {
    status: 'estimate_requested',
    note: 'Estimate requested from the hospital.',
  });
  assert.equal(status.res.status, 302);

  await c.get(`/admin/cases/${caseId}`);
  const note = await c.postForm(`/admin/cases/${caseId}/note`, {
    body: 'Please confirm ICU availability for this patient.',
    visibility: 'partner',
  });
  assert.equal(note.res.status, 302);

  const detail = await c.get(`/admin/cases/${caseId}`);
  assert.match(detail.html, /Estimate requested from the hospital/);

  const { one } = await import('../src/db.js');
  const row = await one('select status, priority, hospital_org_id, owner_user_id from cases where id = $1', [caseId]);
  assert.equal(row.status, 'estimate_requested');
  assert.equal(row.priority, 'high');
  assert.equal(Number(row.hospital_org_id), hospitalId);
  assert.equal(Number(row.owner_user_id), admin.id);
});

test('the partner sees the shared note and records an estimate', async () => {
  const c = new Client(env.base);
  await c.login(partner.email, partner.password);
  const detail = await c.get(`/partner/cases/${caseId}`);
  assert.match(detail.html, /Please confirm ICU availability/);

  const { res } = await c.postForm(`/partner/cases/${caseId}/estimates`, {
    amount: '5300',
    currency: 'USD',
    stay_days: '18',
    valid_until: '2027-03-31',
    includes: 'Surgery, ICU, ward stay',
    excludes: 'Travel and hotel',
  });
  assert.equal(res.status, 302);

  const { query } = await import('../src/db.js');
  const rows = await query('select amount, currency, org_id from estimates where case_id = $1', [caseId]);
  assert.equal(rows.length, 1);
  assert.equal(Number(rows[0].amount), 5300);
  assert.equal(rows[0].currency, 'USD');
  assert.equal(Number(rows[0].org_id), hospitalId);
});

test('closing a case sets the retention date from the policy', async () => {
  const c = new Client(env.base);
  await c.login(admin.email, admin.password);
  await c.get(`/admin/cases/${caseId}`);
  await c.postForm(`/admin/cases/${caseId}/status`, { status: 'closed', note: '' });

  const { one } = await import('../src/db.js');
  const row = await one('select status, closed_at, retention_until from cases where id = $1', [caseId]);
  assert.equal(row.status, 'closed');
  assert.ok(row.closed_at);
  const days = Math.round((new Date(row.retention_until) - Date.now()) / 86_400_000);
  assert.ok(days > 700 && days < 740, `retention about 730 days out, got ${days}`);
});

test('every case view and change is in the audit log', async () => {
  const { query } = await import('../src/db.js');
  const rows = await query('select action from audit_log');
  const actions = rows.map((r) => r.action);
  for (const expected of ['login.success', 'case.view', 'case.assign', 'case.status', 'case.note', 'estimate.add']) {
    assert.ok(actions.includes(expected), `missing ${expected}`);
  }
});

test('the settings page changes consent version and retention', async () => {
  const c = new Client(env.base);
  await c.login(admin.email, admin.password);
  await c.get('/admin/settings');
  const { res } = await c.postForm('/admin/settings', { consent_version: '2027-01-15', retention_days: '1095' });
  assert.equal(res.status, 302);

  const { one } = await import('../src/db.js');
  const row = await one("select value from settings where key = 'retention_days'");
  assert.equal(row.value, '1095');
});
