// Database access. Production uses node-postgres against a real Postgres
// server; development and tests can use PGlite (Postgres in WebAssembly) with
// no server to install. Both accept the same SQL and $1 placeholders.
import { config } from './config.js';

let pool = null;
let pglite = null;

export async function initDb() {
  if (config.pgliteDir) {
    const { PGlite } = await import('@electric-sql/pglite');
    const { mkdirSync } = await import('node:fs');
    mkdirSync(config.pgliteDir, { recursive: true });
    pglite = await PGlite.create({ dataDir: config.pgliteDir });
    return { driver: 'pglite', target: config.pgliteDir };
  }
  if (!config.databaseUrl) {
    throw new Error('Set DATABASE_URL (production) or PGLITE_DIR (local development).');
  }
  const { default: pg } = await import('pg');
  pool = new pg.Pool({
    connectionString: config.databaseUrl,
    max: 10,
    idleTimeoutMillis: 30_000,
    connectionTimeoutMillis: 10_000,
    ssl: /sslmode=(require|verify)/.test(config.databaseUrl) ? { rejectUnauthorized: false } : undefined,
  });
  return { driver: 'pg' };
}

export async function query(text, params = []) {
  if (pglite) {
    const result = await pglite.query(text, params);
    return result.rows;
  }
  const result = await pool.query(text, params);
  return result.rows;
}

export async function one(text, params = []) {
  const rows = await query(text, params);
  return rows[0] || null;
}

// Multi-statement SQL, used by the migration.
export async function exec(sql) {
  if (pglite) return pglite.exec(sql);
  return pool.query(sql);
}

// Run fn inside a transaction. fn receives a query function bound to it.
export async function withTx(fn) {
  if (pglite) {
    return pglite.transaction(async (tx) => fn(async (text, params = []) => (await tx.query(text, params)).rows));
  }
  const client = await pool.connect();
  try {
    await client.query('BEGIN');
    const run = async (text, params = []) => (await client.query(text, params)).rows;
    const result = await fn(run);
    await client.query('COMMIT');
    return result;
  } catch (err) {
    await client.query('ROLLBACK').catch(() => {});
    throw err;
  } finally {
    client.release();
  }
}

export async function closeDb() {
  if (pglite) {
    await pglite.close();
    pglite = null;
  }
  if (pool) {
    await pool.end();
    pool = null;
  }
}
