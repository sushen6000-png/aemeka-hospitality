// Apply the schema. Safe to run repeatedly.
import fs from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { initDb, exec, closeDb, query } from '../src/db.js';

const here = path.dirname(fileURLToPath(import.meta.url));

export async function migrate() {
  const sql = await fs.readFile(path.join(here, 'schema.sql'), 'utf8');
  await query(`create table if not exists schema_migrations (version text primary key, applied_at timestamptz not null default now())`);
  const done = await query("select version from schema_migrations where version = '001'");
  if (done.length) return { applied: false };
  await exec(sql);
  await query("insert into schema_migrations (version) values ('001') on conflict do nothing");
  return { applied: true };
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const target = await initDb();
  const result = await migrate();
  console.log(result.applied ? 'schema applied' : 'schema already up to date', target.driver);
  await closeDb();
}
