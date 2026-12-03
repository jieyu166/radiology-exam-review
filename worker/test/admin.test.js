import test from 'node:test';
import assert from 'node:assert/strict';
import worker from '../src/index.js';
import { makeEnv, call, bootstrapAdmin, registerApproved, PASS } from './d1-stub.js';

async function setup() {
  const env = makeEnv();
  const admin = await bootstrapAdmin(worker, env);
  const member = await registerApproved(worker, env, admin.token, 'r2.wang');
  return { env, admin, member };
}

async function pendingId(env, token, username) {
  const list = await call(worker, env, 'GET', '/admin/registrations', { token });
  const entry = list.body.registrations.find(r => r.username === username);
  return entry ? entry.id : null;
}

test('member is forbidden on every admin route and cannot approve', async () => {
  const { env, member } = await setup();
  await call(worker, env, 'POST', '/auth/register', { body: { username: 'waiting', password: PASS } });
  const waiting = await env.DB.prepare('SELECT id FROM users WHERE username = ?').bind('waiting').first();
  const routes = [
    ['GET', '/admin/registrations'],
    ['POST', `/admin/users/${waiting.id}/approve`],
    ['POST', `/admin/users/${waiting.id}/reject`],
    ['GET', '/admin/users'],
    ['POST', '/admin/users/1/disable'],
  ];
  for (const [method, path] of routes) {
    const res = await call(worker, env, method, path, { token: member.token, body: method === 'POST' ? {} : undefined });
    assert.equal(res.status, 403, `${method} ${path}`);
  }
  const row = await env.DB.prepare('SELECT status FROM users WHERE id = ?').bind(waiting.id).first();
  assert.equal(row.status, 'pending', 'member approval attempt changed nothing');
  assert.equal((await call(worker, env, 'GET', '/admin/registrations')).status, 401, 'anonymous gets 401');
});

test('registrations list shows pending accounts oldest first without secrets', async () => {
  const { env, admin } = await setup();
  await call(worker, env, 'POST', '/auth/register', { body: { username: 'first.one', password: PASS, displayName: '王醫師' } });
  await call(worker, env, 'POST', '/auth/register', { body: { username: 'second.one', password: PASS } });
  const res = await call(worker, env, 'GET', '/admin/registrations', { token: admin.token });
  assert.equal(res.status, 200);
  assert.deepEqual(res.body.registrations.map(r => r.username), ['first.one', 'second.one']);
  assert.equal(res.body.registrations[0].displayName, '王醫師');
  assert.ok(res.body.registrations[0].createdAt > 0);
  assert.ok(!('password_hash' in res.body.registrations[0]) && !('passwordHash' in res.body.registrations[0]));
});

test('approve: pending -> active with reviewer recorded; second approve is 404', async () => {
  const { env, admin } = await setup();
  await call(worker, env, 'POST', '/auth/register', { body: { username: 'chen.wei', password: PASS } });
  const id = await pendingId(env, admin.token, 'chen.wei');
  const ok = await call(worker, env, 'POST', `/admin/users/${id}/approve`, { token: admin.token, body: {} });
  assert.equal(ok.status, 200);
  const row = await env.DB.prepare('SELECT status, reviewed_by, reviewed_at, disabled_at FROM users WHERE id = ?').bind(id).first();
  assert.equal(row.status, 'active');
  assert.equal(row.reviewed_by, admin.user.id);
  assert.ok(row.reviewed_at);
  assert.equal(row.disabled_at, null);
  assert.equal(await pendingId(env, admin.token, 'chen.wei'), null, 'no longer listed');
  const again = await call(worker, env, 'POST', `/admin/users/${id}/approve`, { token: admin.token, body: {} });
  assert.equal(again.status, 404); assert.equal(again.body.error, 'registration_not_found');
  const missing = await call(worker, env, 'POST', '/admin/users/9999/approve', { token: admin.token, body: {} });
  assert.equal(missing.status, 404);
});

test('reject: pending -> rejected + disabled; cannot be approved afterwards', async () => {
  const { env, admin } = await setup();
  await call(worker, env, 'POST', '/auth/register', { body: { username: 'spam.bot', password: PASS } });
  const id = await pendingId(env, admin.token, 'spam.bot');
  const res = await call(worker, env, 'POST', `/admin/users/${id}/reject`, { token: admin.token, body: {} });
  assert.equal(res.status, 200);
  const row = await env.DB.prepare('SELECT status, disabled_at, reviewed_by FROM users WHERE id = ?').bind(id).first();
  assert.equal(row.status, 'rejected');
  assert.ok(row.disabled_at);
  assert.equal(row.reviewed_by, admin.user.id);
  const approve = await call(worker, env, 'POST', `/admin/users/${id}/approve`, { token: admin.token, body: {} });
  assert.equal(approve.status, 404);
  const users = (await call(worker, env, 'GET', '/admin/users', { token: admin.token })).body.users;
  assert.equal(users.find(u => u.username === 'spam.bot').status, 'rejected');
  assert.equal(users.find(u => u.username === 'boss').status, 'active');
});

test('invite routes no longer exist', async () => {
  const { env, admin } = await setup();
  for (const [method, path] of [['POST', '/admin/invites'], ['GET', '/admin/invites'], ['DELETE', '/admin/invites/1']]) {
    const res = await call(worker, env, method, path, { token: admin.token, body: method === 'POST' ? {} : undefined });
    assert.equal(res.status, 404, `${method} ${path}`);
  }
});

test('disable user: listing shows disabledAt, old token is 401, self-disable refused', async () => {
  const { env, admin, member } = await setup();
  assert.equal((await call(worker, env, 'GET', '/auth/me', { token: member.token })).status, 200);
  const res = await call(worker, env, 'POST', `/admin/users/${member.user.id}/disable`, { token: admin.token, body: {} });
  assert.equal(res.status, 200);
  assert.equal((await call(worker, env, 'GET', '/auth/me', { token: member.token })).status, 401);
  const users = (await call(worker, env, 'GET', '/admin/users', { token: admin.token })).body.users;
  assert.ok(users.find(u => u.username === 'r2.wang').disabledAt);
  const self = await call(worker, env, 'POST', `/admin/users/${admin.user.id}/disable`, { token: admin.token, body: {} });
  assert.equal(self.status, 400);
  const login = await call(worker, env, 'POST', '/auth/login', { body: { username: 'r2.wang', password: PASS } });
  assert.equal(login.status, 401, 'disabled user cannot log in');
  assert.equal(login.body.error, 'auth_failed');
});
