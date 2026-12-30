// Entry point.
import { createApp } from './app.js';
import { config } from './config.js';
import { initDb, closeDb, query } from './db.js';
import { ensureUploadsDir } from './lib/upload.js';
import { allSettings } from './lib/settings.js';

const target = await initDb();
ensureUploadsDir();

const settings = await allSettings();
const users = await query('select count(*)::int as n from users');

const app = createApp();
const server = app.listen(config.port, () => {
  console.log(`AEMEKA case desk listening on :${config.port} (${target.driver})`);
  console.log(`consent version ${settings.consent_version}, retention ${settings.retention_days} days`);
  if (Number(users[0].n) === 0) {
    console.log('No users yet. Create the first admin with: npm run create-admin -- --email you@example.com --name "Your Name"');
  }
});

async function shutdown(signal) {
  console.log(`${signal} received, closing`);
  server.close(async () => {
    await closeDb();
    process.exit(0);
  });
  setTimeout(() => process.exit(1), 10_000).unref();
}
process.on('SIGTERM', () => shutdown('SIGTERM'));
process.on('SIGINT', () => shutdown('SIGINT'));
