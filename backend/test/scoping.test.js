import test from 'node:test';
import assert from 'node:assert/strict';
import { boot, Client, makeUser, makeOrg } from './helpers.js';

let env;
let hospitalA;
let hospitalB;
let partnerA;
let partnerB;
let agentOne;
let agentTwo;
let caseId;

test.before(async () => {
  env = await boot();
  hospitalA = await makeOrg('hospital', 'Hospital A');
  hospitalB = await makeOrg('hospital', 'Hospital B');
  const agentOrgA = await makeOrg('agent', 'Agent Org One');
  const agentOrgB = await makeOrg('agent', 'Agent Org Two');

  partnerA = await makeUser({ email: 'a@hospital.example', role: 'partner', orgId: hospitalA, password: 'a-very-long-password1' });
  partnerB = await makeUser({ email: 'b@hospital.example', role: 'partner', orgId: hospitalB, password: 'a-very-long-password1' });
  agentOne = await makeUser({ email: 'one@agent.example', role: 'agent', orgId: agentOrgA, password: 'a-very-long-password1' });
  agentTwo = await makeUser({ email: 'two@agent.example', role: 'agent', orgId: agentOrgB, password: 'a-very-long-password1' });

  const c = new Client(env.base);
  const res = await c.raw('/api/intake', {
    method: 'POST',
    headers: { 'content-type': 'application/json', 'x-forwarded-for': '203.0.113.50' },
    body: JSON.stringify({
      name: 'Scoped Patient', country: 'Iraq', email: 'scoped@example.com',
      treatment: 'Oncology', message: 'Needs surgery.', consent: 'yes',
    }),
  });
  const json = await res.json();

  const { query, one } = await import('../src/db.js');
  const row = await one('select id from cases where ref = $1', [json.ref]);
  caseId = Number(row.id);
  await query('update cases set hospital_org_id = $2, agent_org_id = $3 where id = $1', [caseId, hospitalA, agentOrgA]);
  await query(
    `insert into case_events (case_id, kind, visibility, body, actor_label)
     values ($1,'note','internal','Internal only: patient is anxious, handle carefully.','staff'),
            ($1,'note','partner','Please confirm ICU availability.','staff'),
            ($1,'note','agent','Referral fee confirmed.','staff')`,
    [caseId],
  );
  await query(
    `insert into estimates (case_id, org_id, amount, currency) values ($1,$2,7500,'USD')`,
    [caseId, hospitalA],
  );
});

test.after(async () => {
  await env.close();
});

test('a partner sees a case assigned to its own hospital', async () => {
  const c = new Client(env.base);
  await c.login(partnerA.email, partnerA.password);
  const list = await c.get('/partner');
  assert.equal(list.res.status, 200);
  assert.match(list.html, /Scoped Patient/);

  const detail = await c.get(`/partner/cases/${caseId}`);
  assert.equal(detail.res.status, 200);
  assert.match(detail.html, /Please confirm ICU availability/);
});

test('a partner cannot open another hospital\'s case', async () => {
  const c = new Client(env.base);
  await c.login(partnerB.email, partnerB.password);
  const list = await c.get('/partner');
  assert.doesNotMatch(list.html, /Scoped Patient/);
  const detail = await c.raw(`/partner/cases/${caseId}`);
  assert.equal(detail.status, 404);
});

test('a partner never sees staff-only notes', async () => {
  const c = new Client(env.base);
  await c.login(partnerA.email, partnerA.password);
  const detail = await c.get(`/partner/cases/${caseId}`);
  assert.doesNotMatch(detail.html, /Internal only/);
});

test('an agent sees only their own referral and no clinical or pricing detail', async () => {
  const other = new Client(env.base);
  await other.login(agentTwo.email, agentTwo.password);
  const otherList = await other.get('/agent');
  assert.doesNotMatch(otherList.html, /Scoped Patient/);
  assert.equal((await other.raw(`/agent/cases/${caseId}`)).status, 404);

  const c = new Client(env.base);
  await c.login(agentOne.email, agentOne.password);
  const detail = await c.get(`/agent/cases/${caseId}`);
  assert.equal(detail.res.status, 200);
  assert.match(detail.html, /Scoped Patient/);
  assert.doesNotMatch(detail.html, /7,500/, 'no estimate amount for an agent');
  assert.doesNotMatch(detail.html, /Documents/, 'no document section for an agent');
  assert.doesNotMatch(detail.html, /Internal only/);
});

test('a partner sees the estimate but not the other hospital\'s estimate', async () => {
  const { query } = await import('../src/db.js');
  await query(`insert into estimates (case_id, org_id, amount, currency) values ($1,$2,9900,'USD')`, [caseId, hospitalB]);

  const c = new Client(env.base);
  await c.login(partnerA.email, partnerA.password);
  const detail = await c.get(`/partner/cases/${caseId}`);
  assert.match(detail.html, /7,500/);
  assert.doesNotMatch(detail.html, /9,900/);
});

test('an unauthenticated request to any portal is redirected to login', async () => {
  const c = new Client(env.base);
  for (const path of ['/partner', `/partner/cases/${caseId}`, '/agent']) {
    const res = await c.raw(path);
    assert.equal(res.status, 302, path);
    assert.match(res.headers.get('location'), /^\/login/);
  }
});
