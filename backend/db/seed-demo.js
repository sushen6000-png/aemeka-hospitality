// Demo data for trying the system. Every record here is fake.
//   npm run seed:demo
import { initDb, query, one, closeDb } from '../src/db.js';
import { migrate } from './migrate.js';
import { hashPassword, generatePassword } from '../src/auth.js';
import { createCase, addNote, setStatus, addEstimate } from '../src/lib/casework.js';

await initDb();
await migrate();

const password = generatePassword();
const hash = hashPassword(password);

async function org(kind, name, city, country) {
  const existing = await one('select id from orgs where name = $1', [name]);
  if (existing) return existing.id;
  const rows = await query(
    `insert into orgs (kind, name, city, country, status) values ($1,$2,$3,$4,'active') returning id`,
    [kind, name, city, country],
  );
  return rows[0].id;
}

async function user(email, name, role, orgId = null) {
  const existing = await one('select id from users where email = $1', [email]);
  if (existing) return existing.id;
  const rows = await query(
    `insert into users (email, name, role, org_id, password_hash, must_change_password)
     values ($1,$2,$3,$4,$5,false) returning id`,
    [email, name, role, orgId, hash],
  );
  return rows[0].id;
}

const hospital = await org('hospital', 'Demo Multispecialty Hospital', 'New Delhi', 'India');
const heart = await org('hospital', 'Demo Heart Institute', 'Mumbai', 'India');
const agentOrg = await org('agent', 'Demo Agent Partners', 'Dhaka', 'Bangladesh');

const adminId = await user('admin@example.com', 'Demo Admin', 'admin');
const staffId = await user('staff@example.com', 'Demo Case Manager', 'staff');
await user('hospital@example.com', 'Demo Hospital Coordinator', 'partner', hospital);
await user('agent@example.com', 'Demo Source-Market Agent', 'agent', agentOrg);

const existingCases = await query('select count(*)::int as n from cases');
if (Number(existingCases[0].n) === 0) {
  const patients = [
    { full_name: 'Demo Patient A', country: 'Bangladesh', city: 'Dhaka', email: 'patient.a@example.com', phone: '+880 1700 000001', sex: 'male', date_of_birth: '1968-04-12', treatment_interest: 'Cardiac surgery', message: 'Chest pain on exertion, angiography done, advised bypass.', travel_window: 'Within a month', enquiry_kind: 'patient', source: 'website', consent_version: '2026-12-29', consent_at: new Date() },
    { full_name: 'Demo Patient B', country: 'Iraq', city: 'Baghdad', email: 'patient.b@example.com', phone: '+964 770 000 0002', sex: 'female', date_of_birth: '1979-11-02', treatment_interest: 'Oncology', message: 'Breast lump, biopsy report available, needs surgery.', travel_window: 'As soon as possible', enquiry_kind: 'patient', source: 'website', consent_version: '2026-12-29', consent_at: new Date() },
    { full_name: 'Demo Patient C', country: 'Kenya', city: 'Nairobi', email: 'patient.c@example.com', phone: '+254 700 000003', sex: 'male', date_of_birth: '1990-02-20', treatment_interest: 'Orthopaedics — knee, hip or spine', message: 'Knee replacement advised after injury.', travel_window: 'In 1–3 months', enquiry_kind: 'patient', source: 'agent', agent_org_id: agentOrg, consent_version: '2026-12-29', consent_at: new Date() },
    { full_name: 'Demo Partner Enquiry', country: 'India', city: 'Chennai', email: 'partner.demo@example.com', treatment_interest: 'Hospital partnership', message: 'We run a 200-bed hospital and want to discuss a service agreement.', enquiry_kind: 'hospital', source: 'website', consent_version: '2026-12-29', consent_at: new Date() },
  ];

  const made = [];
  for (const p of patients) made.push(await createCase(p, { actor: { id: adminId, email: 'admin@example.com' }, actorLabel: 'seed' }));

  await query('update cases set hospital_org_id = $2, owner_user_id = $3 where id = $1', [made[0].id, hospital, staffId]);
  await setStatus(made[0].id, { from: 'new', to: 'estimate_requested', note: 'Estimate requested from the hospital.', user: { id: staffId, email: 'staff@example.com' } });
  await addNote(made[0].id, { body: 'Estimate request sent to the hospital coordinator.', visibility: 'partner', user: { id: staffId, email: 'staff@example.com' } });
  await addEstimate(made[0].id, { orgId: hospital, user: { id: staffId, email: 'staff@example.com' }, amount: 6500, currency: 'USD', includes: 'Surgery, ICU, 8 days ward, consumables', excludes: 'Travel, hotel, visa fees', stayDays: 18, validUntil: null });

  await query('update cases set hospital_org_id = $2 where id = $1', [made[1].id, heart]);
  await setStatus(made[1].id, { from: 'new', to: 'contacted', user: { id: staffId, email: 'staff@example.com' } });
  await setStatus(made[2].id, { from: 'new', to: 'triaged', user: { id: staffId, email: 'staff@example.com' } });
  await setStatus(made[3].id, { from: 'new', to: 'contacted', user: { id: staffId, email: 'staff@example.com' } });
}

console.log('\nDemo data ready. All of it is fake.\n');
console.log('  admin@example.com     admin');
console.log('  staff@example.com     staff');
console.log('  hospital@example.com  partner (Demo Multispecialty Hospital)');
console.log('  agent@example.com     agent (Demo Agent Partners)\n');
console.log(`Password for all four: ${password}\n`);
console.log('Run the app with: npm run dev\n');

await closeDb();
