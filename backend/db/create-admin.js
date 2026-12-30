// Create the first admin (or another staff account) from the command line.
//   npm run create-admin -- --email you@example.com --name "Your Name"
import fs from 'node:fs';
import { initDb, query, closeDb } from '../src/db.js';
import { hashPassword, generatePassword, passwordProblems } from '../src/auth.js';
import { migrate } from './migrate.js';

const args = process.argv.slice(2);
const arg = (name) => {
  const i = args.indexOf(`--${name}`);
  return i >= 0 ? args[i + 1] : null;
};

const email = (arg('email') || '').trim().toLowerCase();
const name = (arg('name') || '').trim();
const role = arg('role') === 'staff' ? 'staff' : 'admin';
// --password-file takes the password from a file instead of generating one, so
// an operator can set a password that was made in the vault and never printed.
const passwordFile = arg('password-file');

if (!email || !name) {
  console.error('Usage: npm run create-admin -- --email you@example.com --name "Your Name" [--role staff]');
  process.exit(1);
}

await initDb();
await migrate();

const existing = await query('select id from users where email = $1', [email]);
if (existing.length) {
  console.error(`A user with ${email} already exists. Use the app to reset a password.`);
  await closeDb();
  process.exit(1);
}

const password = passwordFile ? fs.readFileSync(passwordFile, 'utf8').trim() : generatePassword();
if (passwordProblems(password)) throw new Error('password failed policy (12+ characters, letters and numbers)');
await query(
  `insert into users (email, name, role, password_hash, must_change_password) values ($1,$2,$3,$4,true)`,
  [email, name, role, hashPassword(password)],
);

console.log(`\nCreated ${role} account for ${email}.`);
if (!passwordFile) {
  console.log(`One-time password: ${password}\n`);
  console.log('Sign in, then set your own password. This password is not stored anywhere else.\n');
} else {
  console.log('Password taken from the file you passed; it was not printed here.\n');
}
await closeDb();
