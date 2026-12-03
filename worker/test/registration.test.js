import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, readdirSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import path from 'node:path';
import worker from '../src/index.js';
import { makeEnv, call, bootstrapAdmin, D1Stub, PASS } from './d1-stub.js';
import { DEFAULT_MAX_PENDING, maxPendingFor } from '../src/auth.js';

const migrationsDir = path.join(path.dirname(fileURLToPath(import.meta.url)), '..', 'migrations');

async function register(env, username, extra = {}) {
  return call(worker, env, 'POST', '/auth/register', Object.assign({ body: { username, password: PASS } }, extra));
}

test('register -> pending -> login 403 pending_approval -> admin approves -> login 200', async () => {
  const env = makeEnv();
  const admin = await bootstrapAdmin(worker, env);
  const reg = await register(env, 'Chen.Wei');
  assert.equal(reg.status, 201);
  assert.deepEqual(reg.body, { status: 'pending', user: { username: 'chen.wei', displayName: 'chen.wei' } });
  assert.equal((await env.DB.prepare("SELECT COUNT(*) AS n FROM sessions s JOIN users u ON u.id = s.user_id WHERE u.username = 'chen.wei'").first()).n, 0);

  const pending = await call(worker, env, 'POST', '/auth/login', { body: { username: 'chen.wei', password: PASS } });
  assert.equal(pending.status, 403);
  assert.equal(pending.body.error, 'pending_approval');
  assert.equal(pending.body.token, undefined);
  assert.equal((await env.DB.prepare('SELECT COUNT(*) AS n FROM sessions').first()).n, 1, 'only the bootstrap session exists');

  const list = await call(worker, env, 'GET', '/admin/registrations', { token: admin.token });
  const id = list.body.registrations.find(r => r.username === 'chen.wei').id;
  assert.equal((await call(worker, env, 'POST', `/admin/users/${id}/approve`, { token: admin.token, body: {} })).status, 200);

  const ok = await call(worker, env, 'POST', '/auth/login', { body: { username: 'chen.wei', password: PASS } });
  assert.equal(ok.status, 200);
  assert.equal(ok.body.user.role, 'member');
  assert.equal((await call(worker, env, 'GET', '/auth/me', { token: ok.body.token })).status, 200);
});

test('pending status is only revealed with the correct password; does not count as a failure', async () => {
  const env = makeEnv();
  await register(env, 'chen.wei');
  const wrong = await call(worker, env, 'POST', '/auth/login', { body: { username: 'chen.wei', password: 'wrong-password' } });
  const unknown = await call(worker, env, 'POST', '/auth/login', { body: { username: 'nobody.here', password: 'wrong-password' } });
  assert.equal(wrong.status, 401); assert.equal(wrong.body.error, 'auth_failed');
  assert.equal(unknown.status, 401);
  assert.equal(wrong.body.message, unknown.body.message);
  for (let i = 0; i < 6; i++) {
    const res = await call(worker, env, 'POST', '/auth/login', { body: { username: 'chen.wei', password: PASS } });
    assert.equal(res.status, 403, `attempt ${i + 1} stays 403, never locked`);
  }
  assert.equal((await env.DB.prepare('SELECT failed_count FROM login_attempts WHERE username = ?').bind('chen.wei').first()).failed_count, 0);
});

test('rejected account: login 403 rejected with correct password, 401 with wrong password', async () => {
  const env = makeEnv();
  const admin = await bootstrapAdmin(worker, env);
  await register(env, 'spam.bot');
  const id = (await env.DB.prepare('SELECT id FROM users WHERE username = ?').bind('spam.bot').first()).id;
  assert.equal((await call(worker, env, 'POST', `/admin/users/${id}/reject`, { token: admin.token, body: {} })).status, 200);
  const res = await call(worker, env, 'POST', '/auth/login', { body: { username: 'spam.bot', password: PASS } });
  assert.equal(res.status, 403);
  assert.equal(res.body.error, 'rejected');
  const wrong = await call(worker, env, 'POST', '/auth/login', { body: { username: 'spam.bot', password: 'wrong-password' } });
  assert.equal(wrong.status, 401);
});

test('duplicate username in any status is 409 username_taken and leaves the row unchanged', async () => {
  const env = makeEnv();
  const admin = await bootstrapAdmin(worker, env);
  await register(env, 'pending.one');
  await register(env, 'rejected.one');
  const rid = (await env.DB.prepare('SELECT id FROM users WHERE username = ?').bind('rejected.one').first()).id;
  await call(worker, env, 'POST', `/admin/users/${rid}/reject`, { token: admin.token, body: {} });
  for (const name of ['BOSS', 'pending.one', 'rejected.one']) {
    const before = await env.DB.prepare('SELECT password_hash, status FROM users WHERE username = ?').bind(name.toLowerCase()).first();
    const res = await call(worker, env, 'POST', '/auth/register', { body: { username: name, password: 'another password 1' } });
    assert.equal(res.status, 409, name);
    assert.equal(res.body.error, 'username_taken');
    const after = await env.DB.prepare('SELECT password_hash, status FROM users WHERE username = ?').bind(name.toLowerCase()).first();
    assert.deepEqual(after, before);
  }
});

test('pending queue cap: 503 registration_queue_full at the limit (spec example table)', async () => {
  const env = makeEnv({ MAX_PENDING_ACCOUNTS: '2' });
  assert.equal((await register(env, 'pend.one')).status, 201);
  assert.equal((await register(env, 'pend.two')).status, 201);
  const full = await register(env, 'late.user');
  assert.equal(full.status, 503);
  assert.equal(full.body.error, 'registration_queue_full');
  assert.equal(await env.DB.prepare('SELECT id FROM users WHERE username = ?').bind('late.user').first(), null);

  // approving one frees a slot
  const boss = await bootstrapAdmin(worker, env);
  const id = (await env.DB.prepare('SELECT id FROM users WHERE username = ?').bind('pend.one').first()).id;
  await call(worker, env, 'POST', `/admin/users/${id}/approve`, { token: boss.token, body: {} });
  assert.equal((await register(env, 'late.user')).status, 201);
});

test('pending cap default is 50: 49 pending accepts, 50 pending refuses', async () => {
  assert.equal(DEFAULT_MAX_PENDING, 50);
  assert.equal(maxPendingFor({}), 50);
  assert.equal(maxPendingFor({ MAX_PENDING_ACCOUNTS: '' }), 50);
  assert.equal(maxPendingFor({ MAX_PENDING_ACCOUNTS: 'abc' }), 50);
  assert.equal(maxPendingFor({ MAX_PENDING_ACCOUNTS: '0' }), 0);
  const env = makeEnv();
  const insert = env.DB.raw.prepare("INSERT INTO users (username, display_name, password_hash, role, created_at, status) VALUES (?, ?, '$x', 'member', ?, 'pending')");
  for (let i = 0; i < 49; i++) insert.run(`seed.${i}`, `seed.${i}`, i + 1);
  assert.equal((await register(env, 'number.fifty')).status, 201);
  const refused = await register(env, 'number.fiftyone');
  assert.equal(refused.status, 503);
  assert.equal(refused.body.error, 'registration_queue_full');
});

test('REGISTER_LIMITER keyed by client IP: rejection is 429 before anything is stored', async () => {
  const keys = [];
  const env = makeEnv({ REGISTER_LIMITER: { limit: async ({ key }) => { keys.push(key); return { success: false }; } } });
  const res = await register(env, 'chen.wei', { ip: '203.0.113.7' });
  assert.equal(res.status, 429);
  assert.equal(res.body.error, 'rate_limited');
  assert.deepEqual(keys, ['register:203.0.113.7']);
  assert.equal((await env.DB.prepare('SELECT COUNT(*) AS n FROM users').first()).n, 0);
  // invalid input is still throttled first (no probing for free)
  const bad = await call(worker, env, 'POST', '/auth/register', { body: { username: 'x', password: 'y' } });
  assert.equal(bad.status, 429);
});

test('register limiter counts per IP with a real-ish limiter', async () => {
  const counts = new Map();
  const env = makeEnv({ REGISTER_LIMITER: { limit: async ({ key }) => { const n = (counts.get(key) || 0) + 1; counts.set(key, n); return { success: n <= 3 }; } } });
  for (let i = 0; i < 3; i++) assert.equal((await register(env, `ip.user${i}`, { ip: '198.51.100.1' })).status, 201);
  assert.equal((await register(env, 'ip.user3', { ip: '198.51.100.1' })).status, 429);
  assert.equal((await register(env, 'ip.user4', { ip: '198.51.100.2' })).status, 201, 'other IP unaffected');
});

test('migration 0004 on existing data: active and disabled accounts keep working state', async () => {
  const db = new D1Stub();
  const files = readdirSync(migrationsDir).filter(f => f.endsWith('.sql')).sort();
  const before = files.filter(f => f < '0004');
  for (const file of before) db.exec(readFileSync(path.join(migrationsDir, file), 'utf8'));
  db.raw.prepare("INSERT INTO users (username, display_name, password_hash, role, created_at) VALUES ('jieyu166', 'jieyu166', '$x', 'admin', 1)").run();
  db.raw.prepare("INSERT INTO users (username, display_name, password_hash, role, created_at, disabled_at) VALUES ('rex-test', 'rex-test', '$x', 'member', 2, 3)").run();
  db.raw.prepare("INSERT INTO invites (code_hash, note, created_by, created_at, expires_at) VALUES ('h', 'kept', 1, 1, 2)").run();
  for (const file of files.filter(f => f >= '0004')) db.exec(readFileSync(path.join(migrationsDir, file), 'utf8'));
  const rows = db.raw.prepare('SELECT username, status, disabled_at, reviewed_at, reviewed_by FROM users ORDER BY id').all();
  assert.deepEqual(rows.map(r => ({ ...r })), [
    { username: 'jieyu166', status: 'active', disabled_at: null, reviewed_at: null, reviewed_by: null },
    { username: 'rex-test', status: 'active', disabled_at: 3, reviewed_at: null, reviewed_by: null },
  ]);
  assert.equal(db.raw.prepare('SELECT COUNT(*) AS n FROM invites').get().n, 1, 'invites table untouched');
  assert.throws(() => db.raw.prepare("UPDATE users SET status = 'bogus' WHERE id = 1").run(), /CHECK constraint/);

  // the disabled legacy account still cannot log in after the migration
  const env = makeEnv({ DB: db });
  const { hashPassword } = await import('../src/password.js');
  db.raw.prepare('UPDATE users SET password_hash = ? WHERE username = ?').run(await hashPassword(PASS, 1000), 'rex-test');
  const login = await call(worker, env, 'POST', '/auth/login', { body: { username: 'rex-test', password: PASS } });
  assert.equal(login.status, 401);
  assert.equal(login.body.error, 'auth_failed');
});
