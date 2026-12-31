import test from 'node:test';
import assert from 'node:assert/strict';
import { boot, Client } from './helpers.js';

let env;
let client;

test.before(async () => {
  env = await boot();
  client = new Client(env.base);
});
test.after(async () => {
  await env.close();
});

const valid = {
  name: 'Test Patient',
  country: 'Bangladesh',
  email: 'patient@example.com',
  phone: '+880 1700 000000',
  kind: 'patient',
  treatment: 'Cardiac surgery',
  when: 'Within a month',
  message: 'Angiography done, bypass advised.',
  consent: 'yes',
};

async function post(body, ip = '203.0.113.10') {
  const res = await client.raw('/api/intake', {
    method: 'POST',
    headers: { 'content-type': 'application/json', 'x-forwarded-for': ip },
    body: JSON.stringify(body),
  });
  return { res, json: await res.json() };
}

test('a patient enquiry is stored as a case, with consent and a reference', async () => {
  const { res, json } = await post(valid);
  assert.equal(res.status, 201);
  assert.equal(json.ok, true);
  assert.match(json.ref, /^AEM-\d{4}-\d{4}$/);

  const { query } = await import('../src/db.js');
  const rows = await query(
    `select c.id, c.ref, c.status, c.enquiry_kind, c.consent_version, c.consent_at, c.retention_until,
            p.full_name, p.email, p.country
       from cases c join patients p on p.id = c.patient_id where c.ref = $1`,
    [json.ref],
  );
  assert.equal(rows.length, 1);
  assert.equal(rows[0].status, 'new');
  assert.equal(rows[0].enquiry_kind, 'patient');
  assert.equal(rows[0].full_name, 'Test Patient');
  assert.equal(rows[0].email, 'patient@example.com');
  assert.ok(rows[0].consent_version, 'consent version recorded');
  assert.ok(rows[0].consent_at, 'consent time recorded');
  assert.ok(rows[0].retention_until, 'retention date set');

  const events = await query("select kind, visibility from case_events where case_id = $1", [rows[0].id]);
  assert.equal(events.length, 1);
  assert.equal(events[0].kind, 'created');
});

test('a retried submission with the same key returns the original case', async () => {
  const body = { ...valid, name: 'Retry Test Patient', email: 'retry-test@example.com', idempotency_key: 'form-test-retry-key-01' };
  const [first, replay] = await Promise.all([
    post(body, '203.0.113.21'),
    post(body, '203.0.113.22'),
  ]);
  assert.equal(first.res.status, 201);
  assert.equal(replay.res.status, 201);
  assert.equal(replay.json.ref, first.json.ref);

  const { query } = await import('../src/db.js');
  const rows = await query(
    `select c.id, p.id as patient_id from cases c join patients p on p.id = c.patient_id
      where p.email = $1`,
    [body.email],
  );
  assert.equal(rows.length, 1);
  const events = await query("select meta->>'idempotency_key' as key from case_events where case_id = $1 and kind = 'created'", [rows[0].id]);
  assert.equal(events[0].key, body.idempotency_key);
});

test('the same enquiry without consent is refused and stores nothing', async () => {
  const { res, json } = await post({ ...valid, email: 'noconsent@example.com', consent: '' }, '203.0.113.11');
  assert.equal(res.status, 400);
  assert.ok(json.errors.consent);
  const { query } = await import('../src/db.js');
  const rows = await query("select 1 from patients where email = 'noconsent@example.com'");
  assert.equal(rows.length, 0);
});

test('a malformed email is refused', async () => {
  const { res, json } = await post({ ...valid, email: 'not-an-email' }, '203.0.113.12');
  assert.equal(res.status, 400);
  assert.ok(json.errors.email);
});

test('the honeypot field silently drops a bot submission', async () => {
  const { res, json } = await post({ ...valid, email: 'bot@example.com', website: 'http://spam.example' }, '203.0.113.13');
  assert.equal(res.status, 200);
  assert.equal(json.ref, null);
  const { query } = await import('../src/db.js');
  const rows = await query("select 1 from patients where email = 'bot@example.com'");
  assert.equal(rows.length, 0);
});

test('a partner enquiry is stored with its own kind', async () => {
  const { res, json } = await post(
    { name: 'Demo Hospital', country: 'India', email: 'partner@example.com', kind: 'hospital', message: 'We want a service agreement.', consent: 'yes' },
    '203.0.113.14',
  );
  assert.equal(res.status, 201);
  const { query } = await import('../src/db.js');
  const rows = await query('select enquiry_kind from cases where ref = $1', [json.ref]);
  assert.equal(rows[0].enquiry_kind, 'hospital');
});

test('one connection cannot flood the intake', async () => {
  const ip = '198.51.100.77';
  const results = [];
  for (let i = 0; i < 7; i += 1) {
    results.push((await post({ ...valid, email: `flood${i}@example.com` }, ip)).res.status);
  }
  assert.deepEqual(results.slice(0, 6), [201, 201, 201, 201, 201, 201]);
  assert.equal(results[6], 429);
});

test('CORS allows the configured website and refuses another origin', async () => {
  const ok = await client.raw('/api/health', { headers: { origin: 'https://site.example' } });
  assert.equal(ok.headers.get('access-control-allow-origin'), 'https://site.example');

  const no = await client.raw('/api/health', { headers: { origin: 'https://evil.example' } });
  assert.equal(no.headers.get('access-control-allow-origin'), null);
});

test('the public surface exposes no case data', async () => {
  const res = await client.raw('/api/health');
  assert.equal(res.status, 200);
  const body = await res.json();
  assert.deepEqual(Object.keys(body).sort(), ['ok', 'service', 'time']);
});
