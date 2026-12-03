// change account-admin-tools: logout-all, change-password, forced change after reset, GET /reports/mine.
import test from 'node:test';
import assert from 'node:assert/strict';
import worker from '../src/index.js';
import { makeEnv, call, bootstrapAdmin, registerApproved, PASS } from './d1-stub.js';

const NEW_PASS = 'new horse battery 2';

async function setup(envOverrides) {
  const env = makeEnv(envOverrides);
  const admin = await bootstrapAdmin(worker, env);
  const member = await registerApproved(worker, env, admin.token, 'r2.wang');
  return { env, admin, member };
}

async function login(env, username, password) {
  return call(worker, env, 'POST', '/auth/login', { body: { username, password } });
}

async function sessionCount(env, userId) {
  return Number((await env.DB.prepare('SELECT COUNT(*) AS n FROM sessions WHERE user_id = ?').bind(userId).first()).n);
}

test('logout-all revokes every session of the caller (including the current one) and nobody else', async () => {
  const { env, admin, member } = await setup();
  const second = (await login(env, 'r2.wang', PASS)).body;
  assert.equal(await sessionCount(env, member.user.id), 2);
  const res = await call(worker, env, 'POST', '/auth/logout-all', { token: member.token, body: {} });
  assert.equal(res.status, 200);
  assert.deepEqual(res.body, { ok: true, revoked: 2 });
  assert.equal((await call(worker, env, 'GET', '/auth/me', { token: member.token })).status, 401);
  assert.equal((await call(worker, env, 'GET', '/auth/me', { token: second.token })).status, 401);
  assert.equal((await call(worker, env, 'GET', '/auth/me', { token: admin.token })).status, 200, 'other users keep their sessions');
});

test('logout-all without a session is 401 and deletes nothing', async () => {
  const { env, member } = await setup();
  const res = await call(worker, env, 'POST', '/auth/logout-all', { body: {} });
  assert.equal(res.status, 401);
  assert.equal(res.body.error, 'unauthorized');
  assert.equal(await sessionCount(env, member.user.id), 1);
});

test('change-password: keeps the current session, revokes the others, old password stops working', async () => {
  const { env, member } = await setup();
  const other = (await login(env, 'r2.wang', PASS)).body;
  const res = await call(worker, env, 'POST', '/auth/change-password', { token: member.token, body: { currentPassword: PASS, newPassword: NEW_PASS } });
  assert.equal(res.status, 200);
  assert.equal(res.body.ok, true);
  assert.equal(res.body.user.username, 'r2.wang');
  assert.equal(res.body.user.mustChangePassword, false);
  assert.equal((await call(worker, env, 'GET', '/auth/me', { token: member.token })).status, 200, 'current session kept');
  assert.equal((await call(worker, env, 'GET', '/auth/me', { token: other.token })).status, 401, 'other session revoked');
  assert.equal((await login(env, 'r2.wang', PASS)).status, 401);
  assert.equal((await login(env, 'r2.wang', NEW_PASS)).status, 200);
  const row = await env.DB.prepare('SELECT password_hash FROM users WHERE username = ?').bind('r2.wang').first();
  assert.match(row.password_hash, /^\$pbkdf2-sha256\$i=\d+\$/);
  assert.ok(!row.password_hash.includes(NEW_PASS));
});

test('change-password validation table', async () => {
  const { env, member } = await setup();
  const cases = [
    [{ currentPassword: PASS, newPassword: NEW_PASS }, null, 401, 'unauthorized'],
    [{ currentPassword: 'wrong password!', newPassword: NEW_PASS }, member.token, 400, 'current_password_incorrect'],
    [{ currentPassword: PASS, newPassword: 'short12' }, member.token, 400, 'invalid_password'],
    [{ currentPassword: PASS, newPassword: 'x'.repeat(129) }, member.token, 400, 'invalid_password'],
    [{ currentPassword: PASS }, member.token, 400, 'invalid_password'],
    [{ currentPassword: PASS, newPassword: PASS }, member.token, 400, 'password_unchanged'],
  ];
  for (const [body, token, status, error] of cases) {
    const res = await call(worker, env, 'POST', '/auth/change-password', { token: token || undefined, body });
    assert.equal(res.status, status, JSON.stringify(body));
    assert.equal(res.body.error, error, JSON.stringify(body));
  }
  assert.equal((await call(worker, env, 'GET', '/auth/me', { token: member.token })).status, 200, 'a wrong current password does not end the session');
  assert.equal((await login(env, 'r2.wang', PASS)).status, 200, 'password unchanged after failures');
});

test('change-password is throttled by PASSWORD_LIMITER per user id before verification', async () => {
  const keys = [];
  const { env, member } = await setup({ PASSWORD_LIMITER: { limit: async ({ key }) => { keys.push(key); return { success: false }; } } });
  const res = await call(worker, env, 'POST', '/auth/change-password', { token: member.token, body: { currentPassword: PASS, newPassword: NEW_PASS } });
  assert.equal(res.status, 429);
  assert.equal(res.body.error, 'rate_limited');
  assert.deepEqual(keys, [`password:${member.user.id}`]);
  assert.equal((await login(env, 'r2.wang', PASS)).status, 200, 'nothing changed');
});

test('temporary password: login flags mustChangePassword, other routes 403 until changed, then everything works', async () => {
  const { env, admin, member } = await setup();
  const reset = await call(worker, env, 'POST', `/admin/users/${member.user.id}/reset-password`, { token: admin.token, body: {} });
  assert.equal(reset.status, 200);
  const temp = reset.body.temporaryPassword;
  const logged = await login(env, 'r2.wang', temp);
  assert.equal(logged.status, 200);
  assert.equal(logged.body.user.mustChangePassword, true);
  const token = logged.body.token;
  const me = await call(worker, env, 'GET', '/auth/me', { token });
  assert.equal(me.status, 200);
  assert.equal(me.body.user.mustChangePassword, true);
  for (const [method, path, body] of [
    ['GET', '/sync/snapshot'],
    ['POST', '/sync/attempts', { items: [] }],
    ['POST', '/reports', { kind: 'question', targetId: '2016-001', category: 'answer', message: 'x' }],
    ['GET', '/reports/mine'],
  ]) {
    const res = await call(worker, env, method, path, { token, body });
    assert.equal(res.status, 403, `${method} ${path}`);
    assert.equal(res.body.error, 'password_change_required', `${method} ${path}`);
  }
  assert.equal(Number((await env.DB.prepare('SELECT COUNT(*) AS n FROM reports').first()).n), 0, 'blocked report wrote nothing');
  const changed = await call(worker, env, 'POST', '/auth/change-password', { token, body: { currentPassword: temp, newPassword: NEW_PASS } });
  assert.equal(changed.status, 200);
  assert.equal(changed.body.user.mustChangePassword, false);
  assert.equal((await call(worker, env, 'GET', '/sync/snapshot', { token })).status, 200, 'same token works after the change');
  const row = await env.DB.prepare('SELECT must_change_password FROM users WHERE id = ?').bind(member.user.id).first();
  assert.equal(row.must_change_password, 0);
  assert.equal((await login(env, 'r2.wang', temp)).status, 401, 'temporary password no longer valid');
});

test('flagged admin is also restricted from admin routes', async () => {
  const env = makeEnv({ ADMIN_USERNAMES: 'boss,second' });
  const boss = await bootstrapAdmin(worker, env);
  const second = await registerApproved(worker, env, boss.token, 'second');
  await env.DB.prepare('UPDATE users SET must_change_password = 1 WHERE id = ?').bind(second.user.id).run();
  const res = await call(worker, env, 'GET', '/admin/users', { token: second.token });
  assert.equal(res.status, 403);
  assert.equal(res.body.error, 'password_change_required');
  assert.equal((await call(worker, env, 'POST', '/auth/logout-all', { token: second.token, body: {} })).status, 200, 'logout-all allowed while flagged');
});

test('login records last_login_at', async () => {
  const { env, admin } = await setup();
  const users = (await call(worker, env, 'GET', '/admin/users', { token: admin.token })).body.users;
  const member = users.find(u => u.username === 'r2.wang');
  assert.ok(member.lastLoginAt > 0);
  assert.equal(member.mustChangePassword, false);
  assert.ok(!('password_hash' in member) && !('passwordHash' in member));
});

test('GET /reports/mine: own reports only, newest first, with admin note; anonymous 401', async () => {
  const { env, admin, member } = await setup();
  const other = await registerApproved(worker, env, admin.token, 'other.doc');
  const report = (targetId, token) => call(worker, env, 'POST', '/reports', { token, body: { kind: 'question', targetId, category: 'answer', message: `about ${targetId}` } });
  const first = (await report('2016-001', member.token)).body.id;
  await env.DB.prepare('UPDATE reports SET created_at = created_at - 1000 WHERE id = ?').bind(first).run();
  const second = (await report('2016-002', member.token)).body.id;
  await report('2017-010', other.token);
  const dismiss = await call(worker, env, 'POST', `/admin/reports/${first}/dismiss`, { token: admin.token, body: { note: '已於 2026-12 版修正' } });
  assert.equal(dismiss.status, 200);
  const mine = await call(worker, env, 'GET', '/reports/mine', { token: member.token });
  assert.equal(mine.status, 200);
  assert.deepEqual(mine.body.reports.map(r => r.id), [second, first]);
  const dismissed = mine.body.reports[1];
  assert.equal(dismissed.status, 'dismissed');
  assert.equal(dismissed.adminNote, '已於 2026-12 版修正');
  assert.equal(dismissed.targetId, '2016-001');
  assert.ok(dismissed.resolvedAt > 0);
  assert.ok(!('resolvedBy' in dismissed) && !('reporter' in dismissed), 'no admin identity leaked');
  assert.equal(mine.body.reports[0].adminNote, null);
  const others = await call(worker, env, 'GET', '/reports/mine', { token: other.token });
  assert.deepEqual(others.body.reports.map(r => r.targetId), ['2017-010']);
  assert.equal((await call(worker, env, 'GET', '/reports/mine')).status, 401);
});
