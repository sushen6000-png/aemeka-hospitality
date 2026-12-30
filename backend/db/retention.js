# Retention report: list the cases whose retention date has passed.
# Nothing is deleted. A person decides what happens next.
#   npm run retention
import { initDb, query, closeDb } from '../src/db.js';

await initDb();
const due = await query(
  `select c.id, c.ref, c.status, c.closed_at, c.retention_until, p.full_name
     from cases c join patients p on p.id = c.patient_id
    where c.retention_until is not null and c.retention_until <= current_date
    order by c.retention_until asc`,
);
const soon = await query(
  `select count(*)::int as n from cases
    where retention_until is not null and retention_until > current_date
      and retention_until <= current_date + interval '90 days'`,
);

if (!due.length) {
  console.log('Nothing is past its retention date.');
} else {
  console.log(`${due.length} case(s) past retention:\n`);
  for (const row of due) {
    console.log(`  ${row.ref}  closed ${row.closed_at ? String(row.closed_at).slice(0, 10) : '—'}  retention ${String(row.retention_until).slice(0, 10)}  ${row.status}`);
  }
  console.log('\nReview each one, then delete or extend it in the admin panel.');
}
console.log(`${soon[0].n} more case(s) reach their retention date in the next 90 days.`);

await closeDb();
