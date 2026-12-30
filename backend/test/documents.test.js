import test from 'node:test';
import assert from 'node:assert/strict';
import { boot, Client, makeUser, makeOrg } from './helpers.js';

let env;
let caseId;
let docId;
let admin;
let partner;
let otherPartner;

const PDF = Buffer.from('%PDF-1.4\n1 0 obj<</Type/Catalog>>endobj\ntrailer<</Root 1 0 R>>\n%%EOF\n');

test.before(async () => {
  env = await boot();
  const hospitalId = await makeOrg('hospital', 'Upload Hospital');
  const otherId = await makeOrg('hospital', 'Other Hospital');
  admin = await makeUser({ email: 'admin@upload.example', role: 'admin', password: 'a-very-long-password1' });
  partner = await makeUser({ email: 'partner@upload.example', role: 'partner', orgId: hospitalId, password: 'a-very-long-password1' });
  otherPartner = await makeUser({ email: 'other@upload.example', role: 'partner', orgId: otherId, password: 'a-very-long-password1' });

  const c = new Client(env.base);
  const form = new FormData();
  form.set('name', 'Upload Patient');
  form.set('country', 'Oman');
  form.set('email', 'upload@example.com');
  form.set('treatment', 'Cardiac surgery');
  form.set('message', 'Reports attached.');
  form.set('consent', 'yes');
  form.set('files', new Blob([PDF], { type: 'application/pdf' }), 'angiogram.pdf');

  const res = await c.raw('/api/intake', { method: 'POST', headers: { 'x-forwarded-for': '203.0.113.120' }, body: form });
  assert.equal(res.status, 201);
  const json = await res.json();

  const { one, query } = await import('../src/db.js');
  const row = await one('select id from cases where ref = $1', [json.ref]);
  caseId = Number(row.id);
  await query('update cases set hospital_org_id = $2 where id = $1', [caseId, hospitalId]);
  const docs = await query('select id, filename, mime_type, byte_size, uploaded_by_kind from documents where case_id = $1', [caseId]);
  assert.equal(docs.length, 1);
  docId = Number(docs[0].id);
});

test.after(async () => {
  await env.close();
});

test('the uploaded report is stored with metadata and attributed to the patient', async () => {
  const { one } = await import('../src/db.js');
  const doc = await one('select * from documents where id = $1', [docId]);
  assert.equal(doc.filename, 'angiogram.pdf');
  assert.equal(doc.mime_type, 'application/pdf');
  assert.equal(doc.uploaded_by_kind, 'patient');
  assert.ok(doc.byte_size > 0);
  assert.equal(doc.storage_key, 'db', 'stored in the database, not on disk');
});

test('the file bytes are kept in document_blobs', async () => {
  const { one } = await import('../src/db.js');
  const blob = await one('select bytes from document_blobs where document_id = $1', [docId]);
  assert.ok(blob, 'blob row exists');
  const bytes = Buffer.isBuffer(blob.bytes) ? blob.bytes : Buffer.from(blob.bytes);
  assert.equal(bytes.length, PDF.length);
});

test('staff can download the file and the response is not cacheable', async () => {
  const c = new Client(env.base);
  await c.login(admin.email, admin.password);
  const res = await c.raw(`/admin/cases/${caseId}/documents/${docId}`);
  assert.equal(res.status, 200);
  assert.equal(res.headers.get('content-type'), 'application/pdf');
  assert.match(res.headers.get('content-disposition'), /attachment/);
  assert.match(res.headers.get('cache-control'), /no-store/);
  const body = Buffer.from(await res.arrayBuffer());
  assert.equal(body.length, PDF.length);
});

test('the assigned hospital can download it, another hospital cannot', async () => {
  const ok = new Client(env.base);
  await ok.login(partner.email, partner.password);
  assert.equal((await ok.raw(`/partner/cases/${caseId}/documents/${docId}`)).status, 200);

  const no = new Client(env.base);
  await no.login(otherPartner.email, otherPartner.password);
  assert.equal((await no.raw(`/partner/cases/${caseId}/documents/${docId}`)).status, 404);
});

test('a signed-out request for the file is refused', async () => {
  const c = new Client(env.base);
  const res = await c.raw(`/admin/cases/${caseId}/documents/${docId}`);
  assert.equal(res.status, 302);
});

test('an unsupported file type is refused before it is stored', async () => {
  const c = new Client(env.base);
  const form = new FormData();
  form.set('name', 'Bad Upload');
  form.set('country', 'Kenya');
  form.set('email', 'bad@example.com');
  form.set('consent', 'yes');
  form.set('files', new Blob([Buffer.from('MZ')], { type: 'application/x-msdownload' }), 'virus.exe');
  const res = await c.raw('/api/intake', { method: 'POST', headers: { 'x-forwarded-for': '203.0.113.121' }, body: form });
  assert.equal(res.status, 400);
  const json = await res.json();
  assert.match(json.errors.files, /PDF, JPG, PNG/);
});
