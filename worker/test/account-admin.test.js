// change account-admin-tools: reset password, unreject, delete registration, enable, audit log, report notes.
import test from 'node:test';
import assert from 'node:assert/strict';
import worker from '../src/index.js';
import { makeEnv, call, bootstrapAdmin, registerApproved, PASS } from './d1-stub.js';
import { randomTemporaryPassword, TEMP_PASSWORD_ALPHABET } from '../src/util.js';
import { normalizeNote, NOTE_MAX } from '../src/audit.js';

const TEMP_RE = /^[A-HJ-NP-Z2-9]{4}(-[A-HJ-NP-Z2-9]{4}){3}$/;

async function setup() {
  const env = makeEnv();
  const admin = await bootstrapAdmin(worker, env);
  const member = await registerApproved(worker, env, admin.token, 'r2.wang');
  return { env, admin, member };
}

async function register(env, username) {
  const res = await call(worker, env, 'POST', '/auth/register', { body: { username, password: PASS } });
  assert.equal(res.status, 201, `register ${username}`);
  return (await env.DB.prepare('SELECT id FROM users WHERE username = ?').bind(username).first()).id;
}

async function auditRows(env) {
  return (await env.DB.prepare('SELECT * FROM admin_audit ORDER BY id').all()).results;
}

async function login(env, username, password = PASS) {
  return call(worker, env, 'POST', '/auth/login', { body: { username, password } });
}

test('migration 0007: existing users default to must_change_password 0; audit CHECK rejects unknown actions', async () => {
  const { env, member } = await setup();
  const row = await env.DB.prepare('SELECT must_change_password, last_login_at FROM users WHERE id = ?').bind(member.user.id).first();
  assert.equal(row.must_change_password, 0);
  await assert.rejects(env.DB.prepare("INSERT INTO admin_audit (actor_username, action, target_type, created_at) VALUES ('x', 'drop_table', 'user', 1)").run());
  await assert.rejects(env.DB.prepare("INSERT INTO admin_audit (actor_username, action, target_type, created_at) VALUES ('x', 'approve', 'session', 1)").run());
  await assert.rejects(env.DB.prepare('UPDATE users SET must_change_password = 2 WHERE id = ?').bind(member.user.id).run());
  const report = await env.DB.prepare("INSERT INTO reports (user_id, kind, target_id, category, message, created_at) VALUES (?, 'concept', 'abpa', 'other', 'x', 1)").bind(member.user.id).run();
  assert.equal((await env.DB.prepare('SELECT admin_note FROM reports WHERE id = ?').bind(report.meta.last_row_id).first()).admin_note, null);
});

test('temporary password generator: 80-bit format from the unambiguous alphabet', () => {
  assert.equal(TEMP_PASSWORD_ALPHABET.length, 32);
  assert.ok(!/[IO01]/.test(TEMP_PASSWORD_ALPHABET));
  const seen = new Set();
  for (let i = 0; i < 200; i++) {
    const value = randomTemporaryPassword();
    assert.match(value, TEMP_RE);
    seen.add(value);
  }
  assert.equal(seen.size, 200, 'no collisions');
});

test('note normalization: trims, null for empty, 400 for non-string or > 500 characters', () => {
  assert.equal(normalizeNote(undefined), null);
  assert.equal(normalizeNote('   '), null);
  assert.equal(normalizeNote('  ok  '), 'ok');
  assert.equal(normalizeNote('字'.repeat(NOTE_MAX)).length, NOTE_MAX);
  assert.throws(() => normalizeNote('字'.repeat(NOTE_MAX + 1)), e => e.code === 'invalid_note' && e.status === 400);
  assert.throws(() => normalizeNote(42), e => e.code === 'invalid_note');
});

test('new admin routes: anonymous 401, member 403, nothing changes', async () => {
  const { env, admin, member } = await setup();
  const rejected = await register(env, 'spam.bot');
  await call(worker, env, 'POST', `/admin/users/${rejected}/reject`, { token: admin.token, body: {} });
  const before = await auditRows(env);
  const routes = [
    ['POST', `/admin/users/${member.user.id}/enable`],
    ['POST', `/admin/users/${rejected}/unreject`],
    ['POST', `/admin/users/${admin.user.id}/reset-password`],
    ['DELETE', `/admin/users/${rejected}`],
    ['GET', '/admin/audit'],
    ['POST', `/admin/users/${admin.user.id}/disable`],
  ];
  for (const [method, path] of routes) {
    const anon = await call(worker, env, method, path, { body: method === 'POST' ? {} : undefined });
    assert.equal(anon.status, 401, `anonymous ${method} ${path}`);
    const res = await call(worker, env, method, path, { token: member.token, body: method === 'POST' ? {} : undefined });
    assert.equal(res.status, 403, `member ${method} ${path}`);
  }
  assert.equal((await env.DB.prepare('SELECT status FROM users WHERE id = ?').bind(rejected).first()).status, 'rejected');
  assert.equal((await login(env, 'boss')).status, 200, 'admin password unchanged');
  assert.equal((await auditRows(env)).length, before.length, 'no audit rows from refused calls');
});

test('reset-password: one-time password, sessions revoked, lock cleared, forced change, audit without the password', async () => {
  const { env, admin, member } = await setup();
  for (let i = 0; i < 5; i++) await login(env, 'r2.wang', 'wrong password!');
  assert.equal((await login(env, 'r2.wang')).status, 423, 'locked before reset');
  const res = await call(worker, env, 'POST', `/admin/users/${member.user.id}/reset-password`, { token: admin.token, body: { note: 'should be ignored' } });
  assert.equal(res.status, 200);
  assert.equal(res.body.ok, true);
  assert.equal(res.body.username, 'r2.wang');
  const temp = res.body.temporaryPassword;
  assert.match(temp, TEMP_RE);
  assert.equal(res.headers.get('Cache-Control'), 'no-store');
  assert.equal((await call(worker, env, 'GET', '/auth/me', { token: member.token })).status, 401, 'old session revoked');
  assert.equal((await login(env, 'r2.wang')).status, 401, 'old password rejected (lock cleared, so 401 not 423)');
  const logged = await login(env, 'r2.wang', temp);
  assert.equal(logged.status, 200);
  assert.equal(logged.body.user.mustChangePassword, true);
  const rows = await auditRows(env);
  const last = rows[rows.length - 1];
  assert.equal(last.action, 'reset_password');
  assert.equal(last.target_label, 'r2.wang');
  assert.equal(last.target_id, member.user.id);
  assert.equal(last.actor_username, 'boss');
  assert.equal(last.note, null);
  const dump = JSON.stringify((await env.DB.prepare('SELECT * FROM admin_audit').all()).results) + JSON.stringify((await env.DB.prepare('SELECT * FROM users').all()).results);
  assert.ok(!dump.includes(temp), 'temporary password is not stored in plain text anywhere');
  const users = (await call(worker, env, 'GET', '/admin/users', { token: admin.token })).body.users;
  assert.equal(users.find(u => u.username === 'r2.wang').mustChangePassword, true);
});

test('reset-password refusals: self 400, unknown 404, pending 409', async () => {
  const { env, admin } = await setup();
  const pending = await register(env, 'waiting');
  const self = await call(worker, env, 'POST', `/admin/users/${admin.user.id}/reset-password`, { token: admin.token, body: {} });
  assert.equal(self.status, 400); assert.equal(self.body.error, 'cannot_reset_self');
  const missing = await call(worker, env, 'POST', '/admin/users/9999/reset-password', { token: admin.token, body: {} });
  assert.equal(missing.status, 404); assert.equal(missing.body.error, 'user_not_found');
  const notActive = await call(worker, env, 'POST', `/admin/users/${pending}/reset-password`, { token: admin.token, body: {} });
  assert.equal(notActive.status, 409); assert.equal(notActive.body.error, 'invalid_state');
  assert.ok(!('temporaryPassword' in notActive.body));
  assert.equal((await auditRows(env)).filter(r => r.action === 'reset_password').length, 0);
});

test('unreject: rejected -> pending (listed again, review fields cleared), then approve lets the user log in', async () => {
  const { env, admin, member } = await setup();
  const id = await register(env, 'spam.bot');
  await call(worker, env, 'POST', `/admin/users/${id}/reject`, { token: admin.token, body: { note: '格式不符' } });
  assert.equal((await login(env, 'spam.bot')).body.error, 'rejected');
  const res = await call(worker, env, 'POST', `/admin/users/${id}/unreject`, { token: admin.token, body: { note: '誤拒' } });
  assert.equal(res.status, 200);
  const row = await env.DB.prepare('SELECT status, disabled_at, reviewed_at, reviewed_by FROM users WHERE id = ?').bind(id).first();
  assert.deepEqual({ ...row }, { status: 'pending', disabled_at: null, reviewed_at: null, reviewed_by: null });
  const regs = (await call(worker, env, 'GET', '/admin/registrations', { token: admin.token })).body.registrations;
  assert.ok(regs.some(r => r.username === 'spam.bot'));
  assert.equal((await login(env, 'spam.bot')).body.error, 'pending_approval');
  assert.equal((await call(worker, env, 'POST', `/admin/users/${id}/approve`, { token: admin.token, body: {} })).status, 200);
  assert.equal((await login(env, 'spam.bot')).status, 200);
  const again = await call(worker, env, 'POST', `/admin/users/${member.user.id}/unreject`, { token: admin.token, body: {} });
  assert.equal(again.status, 409); assert.equal(again.body.error, 'invalid_state');
  assert.equal((await call(worker, env, 'POST', '/admin/users/9999/unreject', { token: admin.token, body: {} })).status, 404);
  const actions = (await auditRows(env)).map(r => [r.action, r.target_label, r.note]);
  assert.deepEqual(actions.filter(a => a[1] === 'spam.bot'), [['reject', 'spam.bot', '格式不符'], ['unreject', 'spam.bot', '誤拒'], ['approve', 'spam.bot', null]]);
});

test('delete registration: pending and rejected only, frees the username, protects active accounts and study data', async () => {
  const { env, admin, member } = await setup();
  const pending = await register(env, 'typo.name');
  const rejected = await register(env, 'spam.bot');
  await call(worker, env, 'POST', `/admin/users/${rejected}/reject`, { token: admin.token, body: {} });
  await env.DB.prepare('INSERT INTO login_attempts (username, failed_count, locked_until, updated_at) VALUES (?, 3, NULL, 1)').bind('typo.name').run();

  const del = await call(worker, env, 'DELETE', `/admin/users/${pending}`, { token: admin.token });
  assert.equal(del.status, 200);
  assert.equal((await env.DB.prepare('SELECT COUNT(*) AS n FROM login_attempts WHERE username = ?').bind('typo.name').first()).n, 0);
  assert.equal((await call(worker, env, 'DELETE', `/admin/users/${rejected}`, { token: admin.token, body: { note: '垃圾申請' } })).status, 200);
  const users = (await call(worker, env, 'GET', '/admin/users', { token: admin.token })).body.users.map(u => u.username);
  assert.ok(!users.includes('typo.name') && !users.includes('spam.bot'));
  assert.equal((await call(worker, env, 'POST', '/auth/register', { body: { username: 'typo.name', password: PASS } })).status, 201, 'username free again');

  await call(worker, env, 'POST', '/sync/attempts', { token: member.token, body: { items: [{ clientId: 'c1', questionId: '2016-001', chosen: 'A', isCorrect: true, source: 'card', clientTs: 1 }] } });
  const active = await call(worker, env, 'DELETE', `/admin/users/${member.user.id}`, { token: admin.token });
  assert.equal(active.status, 409); assert.equal(active.body.error, 'user_not_deletable');
  assert.equal((await env.DB.prepare('SELECT COUNT(*) AS n FROM attempts WHERE user_id = ?').bind(member.user.id).first()).n, 1, 'attempts intact');
  const self = await call(worker, env, 'DELETE', `/admin/users/${admin.user.id}`, { token: admin.token });
  assert.equal(self.status, 409);
  assert.equal((await call(worker, env, 'DELETE', '/admin/users/9999', { token: admin.token })).status, 404);

  // Defensive guard: a pending row that somehow owns study data is still not deletable.
  const odd = await register(env, 'odd.case');
  await env.DB.prepare("INSERT INTO bookmarks (user_id, question_id, starred, updated_at) VALUES (?, '2016-001', 1, 1)").bind(odd).run();
  assert.equal((await call(worker, env, 'DELETE', `/admin/users/${odd}`, { token: admin.token })).status, 409);

  const deletions = (await auditRows(env)).filter(r => r.action === 'delete_registration');
  assert.deepEqual(deletions.map(r => [r.target_label, r.target_id, r.note]), [['typo.name', pending, null], ['spam.bot', rejected, '垃圾申請']]);
});

test('disable then enable: login refused while disabled, allowed after enable; both audited', async () => {
  const { env, admin, member } = await setup();
  assert.equal((await call(worker, env, 'POST', `/admin/users/${member.user.id}/disable`, { token: admin.token, body: {} })).status, 200);
  assert.equal((await login(env, 'r2.wang')).status, 401);
  const enable = await call(worker, env, 'POST', `/admin/users/${member.user.id}/enable`, { token: admin.token, body: {} });
  assert.equal(enable.status, 200);
  assert.equal((await login(env, 'r2.wang')).status, 200);
  const twice = await call(worker, env, 'POST', `/admin/users/${member.user.id}/enable`, { token: admin.token, body: {} });
  assert.equal(twice.status, 409); assert.equal(twice.body.error, 'invalid_state');
  const rejected = await register(env, 'spam.bot');
  await call(worker, env, 'POST', `/admin/users/${rejected}/reject`, { token: admin.token, body: {} });
  assert.equal((await call(worker, env, 'POST', `/admin/users/${rejected}/enable`, { token: admin.token, body: {} })).status, 409, 'rejected accounts use unreject, not enable');
  assert.equal((await call(worker, env, 'POST', '/admin/users/9999/enable', { token: admin.token, body: {} })).status, 404);
  const actions = (await auditRows(env)).filter(r => r.target_label === 'r2.wang').map(r => r.action);
  assert.deepEqual(actions, ['approve', 'disable', 'enable']);
});

test('GET /admin/audit: newest first, limit 1..100, actor and note; failed actions write nothing', async () => {
  const { env, admin } = await setup();
  const before = (await auditRows(env)).length;
  const fail = await call(worker, env, 'POST', '/admin/users/9999/approve', { token: admin.token, body: {} });
  assert.equal(fail.status, 404); assert.equal(fail.body.error, 'registration_not_found');
  assert.equal((await auditRows(env)).length, before, 'failed approve wrote no audit');
  const bad = await call(worker, env, 'POST', '/admin/users/9999/approve', { token: admin.token, body: { note: 'x'.repeat(501) } });
  assert.equal(bad.status, 400); assert.equal(bad.body.error, 'invalid_note');

  for (const name of ['a.one', 'b.two', 'c.three']) {
    const id = await register(env, name);
    await call(worker, env, 'POST', `/admin/users/${id}/reject`, { token: admin.token, body: { note: `note ${name}` } });
  }
  const res = await call(worker, env, 'GET', '/admin/audit', { token: admin.token });
  assert.equal(res.status, 200);
  const first = res.body.entries[0];
  assert.equal(first.action, 'reject');
  assert.equal(first.targetLabel, 'c.three');
  assert.equal(first.targetType, 'user');
  assert.equal(first.note, 'note c.three');
  assert.deepEqual(first.actor, { id: admin.user.id, username: 'boss' });
  assert.ok(first.createdAt > 0);
  const two = await call(worker, env, 'GET', '/admin/audit?limit=2', { token: admin.token });
  assert.equal(two.body.entries.length, 2);
  for (const limit of ['0', '101', 'abc']) {
    const r = await call(worker, env, 'GET', `/admin/audit?limit=${limit}`, { token: admin.token });
    assert.equal(r.status, 400, `limit=${limit}`); assert.equal(r.body.error, 'invalid_limit');
  }
  for (let i = 0; i < 105; i++) {
    await env.DB.prepare("INSERT INTO admin_audit (actor_id, actor_username, action, target_type, target_id, target_label, created_at) VALUES (?, 'boss', 'enable', 'user', 1, 'x', ?)").bind(admin.user.id, 10 + i).run();
  }
  assert.equal((await call(worker, env, 'GET', '/admin/audit', { token: admin.token })).body.entries.length, 100, 'capped at 100');
});

test('report triage with note: stored on the report, listed for admins and audited with the report target', async () => {
  const { env, admin, member } = await setup();
  const created = await call(worker, env, 'POST', '/reports', { token: member.token, body: { kind: 'question', targetId: '2016-001', category: 'answer', message: '答案應為 C' } });
  const id = created.body.id;
  const res = await call(worker, env, 'POST', `/admin/reports/${id}/dismiss`, { token: admin.token, body: { note: '已於 2026-12 版修正' } });
  assert.equal(res.status, 200);
  const row = await env.DB.prepare('SELECT status, admin_note FROM reports WHERE id = ?').bind(id).first();
  assert.deepEqual({ ...row }, { status: 'dismissed', admin_note: '已於 2026-12 版修正' });
  const list = (await call(worker, env, 'GET', '/admin/reports?status=dismissed', { token: admin.token })).body.reports;
  assert.equal(list[0].adminNote, '已於 2026-12 版修正');
  const audit = (await call(worker, env, 'GET', '/admin/audit', { token: admin.token })).body.entries[0];
  assert.deepEqual([audit.action, audit.targetType, audit.targetId, audit.targetLabel, audit.note, audit.actor.username], ['dismiss_report', 'report', id, 'question:2016-001', '已於 2026-12 版修正', 'boss']);
  const second = await call(worker, env, 'POST', `/admin/reports/${id}/resolve`, { token: admin.token, body: {} });
  assert.equal(second.status, 404);
  assert.equal((await auditRows(env)).filter(r => r.target_type === 'report').length, 1, 'refused triage not audited');
  const created2 = await call(worker, env, 'POST', '/reports', { token: member.token, body: { kind: 'concept', targetId: 'abpa', category: 'other', message: 'x' } });
  const noBody = await call(worker, env, 'POST', `/admin/reports/${created2.body.id}/resolve`, { token: admin.token });
  assert.equal(noBody.status, 200, 'empty body still accepted');
  const tooLong = await call(worker, env, 'POST', `/admin/reports/${created2.body.id}/resolve`, { token: admin.token, body: { note: 'x'.repeat(501) } });
  assert.equal(tooLong.status, 400);
});
