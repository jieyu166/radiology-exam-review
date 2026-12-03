import test from 'node:test';
import assert from 'node:assert/strict';
import worker from '../src/index.js';
import { makeEnv, call, bootstrapAdmin, registerApproved } from './d1-stub.js';

const SHA = 'a'.repeat(64);

function validReport(overrides = {}) {
  return Object.assign({
    kind: 'question',
    targetId: '2016-001',
    category: 'answer',
    message: '答案應為 C',
    pageUrl: 'https://jieyu166.github.io/radiology-exam-review/#/card?qid=2016-001',
    sourceSha256: SHA,
  }, overrides);
}

async function setup(envOverrides) {
  const env = makeEnv(envOverrides);
  const admin = await bootstrapAdmin(worker, env);
  const member = await registerApproved(worker, env, admin.token, 'r2.wang');
  return { env, admin, member };
}

async function countReports(env) {
  const row = await env.DB.prepare('SELECT COUNT(*) AS n FROM reports').first();
  return Number(row.n);
}

test('migration 0005: reports table enforces kind / category / status checks', async () => {
  const { env, member } = await setup();
  await env.DB.prepare("INSERT INTO reports (user_id, kind, target_id, category, message, created_at) VALUES (?, 'concept', 'abpa', 'other', 'x', 1)").bind(member.user.id).run();
  const row = await env.DB.prepare('SELECT status, resolved_at, page_url, source_sha256 FROM reports').first();
  assert.equal(row.status, 'open');
  assert.equal(row.resolved_at, null);
  assert.equal(row.page_url, null);
  assert.equal(row.source_sha256, null);
  await assert.rejects(env.DB.prepare("INSERT INTO reports (kind, target_id, category, message, status, created_at) VALUES ('question', 'q', 'answer', 'x', 'closed', 1)").run());
  await assert.rejects(env.DB.prepare("INSERT INTO reports (kind, target_id, category, message, created_at) VALUES ('page', 'q', 'answer', 'x', 1)").run());
  await assert.rejects(env.DB.prepare("INSERT INTO reports (kind, target_id, category, message, created_at) VALUES ('question', 'q', 'typo', 'x', 1)").run());
});

test('member creates a report: 201 with id, row is open and attributed', async () => {
  const { env, member } = await setup();
  const res = await call(worker, env, 'POST', '/reports', { token: member.token, body: validReport() });
  assert.equal(res.status, 201);
  assert.equal(res.body.ok, true);
  assert.ok(Number.isInteger(res.body.id) && res.body.id > 0);
  const row = await env.DB.prepare('SELECT * FROM reports WHERE id = ?').bind(res.body.id).first();
  assert.equal(row.user_id, member.user.id);
  assert.equal(row.kind, 'question');
  assert.equal(row.target_id, '2016-001');
  assert.equal(row.category, 'answer');
  assert.equal(row.message, '答案應為 C');
  assert.equal(row.status, 'open');
  assert.equal(row.source_sha256, SHA);
  assert.ok(row.page_url.startsWith('https://'));
  assert.ok(row.created_at > 0);
});

test('anonymous or invalid-token report is 401 and writes nothing', async () => {
  const { env } = await setup();
  const anonymous = await call(worker, env, 'POST', '/reports', { body: validReport() });
  assert.equal(anonymous.status, 401);
  assert.equal(anonymous.body.error, 'unauthorized');
  const bogus = await call(worker, env, 'POST', '/reports', { token: 'x'.repeat(43), body: validReport() });
  assert.equal(bogus.status, 401);
  assert.equal(await countReports(env), 0);
  const wrongMethod = await call(worker, env, 'GET', '/reports');
  assert.equal(wrongMethod.status, 404);
});

test('field validation returns the field-specific 400 code', async () => {
  const { env, member } = await setup();
  const cases = [
    [{ kind: 'page' }, 'invalid_kind'],
    [{ targetId: '' }, 'invalid_target'],
    [{ targetId: '../etc' }, 'invalid_target'],
    [{ targetId: 'a'.repeat(129) }, 'invalid_target'],
    [{ category: 'typo' }, 'invalid_category'],
    [{ message: '   ' }, 'invalid_message'],
    [{ message: '字'.repeat(1001) }, 'invalid_message'],
    [{ message: 42 }, 'invalid_message'],
    [{ pageUrl: 'javascript:alert(1)' }, 'invalid_page_url'],
    [{ pageUrl: 'https://x.test/' + 'a'.repeat(500) }, 'invalid_page_url'],
    [{ sourceSha256: 'abc' }, 'invalid_source_sha256'],
    [{ sourceSha256: 'A'.repeat(64) }, 'invalid_source_sha256'],
  ];
  for (const [patch, code] of cases) {
    const res = await call(worker, env, 'POST', '/reports', { token: member.token, body: validReport(patch) });
    assert.equal(res.status, 400, JSON.stringify(patch));
    assert.equal(res.body.error, code, JSON.stringify(patch));
  }
  assert.equal(await countReports(env), 0);
  const max = await call(worker, env, 'POST', '/reports', { token: member.token, body: validReport({ message: '字'.repeat(1000) }) });
  assert.equal(max.status, 201, '1000 characters is accepted');
  const bare = await call(worker, env, 'POST', '/reports', { token: member.token, body: validReport({ kind: 'concept', targetId: '_concepts-MOC', pageUrl: undefined, sourceSha256: undefined, message: '  前後空白  ' }) });
  assert.equal(bare.status, 201);
  const row = await env.DB.prepare('SELECT message, page_url, source_sha256 FROM reports WHERE id = ?').bind(bare.body.id).first();
  assert.equal(row.message, '前後空白', 'message is trimmed');
  assert.equal(row.page_url, null);
  assert.equal(row.source_sha256, null);
});

test('REPORT_LIMITER refusal is 429 rate_limited, keyed per user, before body validation', async () => {
  const keys = [];
  const { env, member } = await setup({ REPORT_LIMITER: { limit: async ({ key }) => { keys.push(key); return { success: false }; } } });
  const res = await call(worker, env, 'POST', '/reports', { token: member.token, body: validReport({ kind: 'bogus' }) });
  assert.equal(res.status, 429);
  assert.equal(res.body.error, 'rate_limited');
  assert.deepEqual(keys, [`report:${member.user.id}`]);
  assert.equal(await countReports(env), 0);
});

test('open-report cap: 429 too_many_open_reports until an admin handles one', async () => {
  const { env, admin, member } = await setup({ MAX_OPEN_REPORTS_PER_USER: '2' });
  assert.equal((await call(worker, env, 'POST', '/reports', { token: member.token, body: validReport() })).status, 201);
  const second = await call(worker, env, 'POST', '/reports', { token: member.token, body: validReport({ targetId: '2016-002' }) });
  assert.equal(second.status, 201);
  const third = await call(worker, env, 'POST', '/reports', { token: member.token, body: validReport({ targetId: '2016-003' }) });
  assert.equal(third.status, 429);
  assert.equal(third.body.error, 'too_many_open_reports');
  assert.equal(await countReports(env), 2);
  const otherUser = await call(worker, env, 'POST', '/reports', { token: admin.token, body: validReport() });
  assert.equal(otherUser.status, 201, 'the cap is per user');
  const resolve = await call(worker, env, 'POST', `/admin/reports/${second.body.id}/resolve`, { token: admin.token, body: {} });
  assert.equal(resolve.status, 200);
  const retry = await call(worker, env, 'POST', '/reports', { token: member.token, body: validReport({ targetId: '2016-003' }) });
  assert.equal(retry.status, 201, 'resolved reports do not count toward the cap');
});

test('default open-report cap is 100', async () => {
  const { env, member } = await setup();
  for (let i = 0; i < 100; i++) {
    await env.DB.prepare("INSERT INTO reports (user_id, kind, target_id, category, message, created_at) VALUES (?, 'question', 'q', 'other', 'x', ?)").bind(member.user.id, i + 1).run();
  }
  const res = await call(worker, env, 'POST', '/reports', { token: member.token, body: validReport() });
  assert.equal(res.status, 429);
  assert.equal(res.body.error, 'too_many_open_reports');
});

test('admin lists reports newest first with reporter, filtered by status', async () => {
  const { env, admin, member } = await setup();
  const first = await call(worker, env, 'POST', '/reports', { token: member.token, body: validReport({ message: 'first' }) });
  await new Promise(resolve => setTimeout(resolve, 5));
  const second = await call(worker, env, 'POST', '/reports', { token: member.token, body: validReport({ kind: 'concept', targetId: 'upj-obstruction', category: 'image', message: 'second' }) });
  const list = await call(worker, env, 'GET', '/admin/reports', { token: admin.token });
  assert.equal(list.status, 200);
  assert.deepEqual(list.body.reports.map(r => r.id), [second.body.id, first.body.id]);
  const top = list.body.reports[0];
  assert.equal(top.kind, 'concept');
  assert.equal(top.targetId, 'upj-obstruction');
  assert.equal(top.category, 'image');
  assert.equal(top.message, 'second');
  assert.equal(top.status, 'open');
  assert.equal(top.sourceSha256, SHA);
  assert.ok(top.pageUrl);
  assert.ok(top.createdAt > 0);
  assert.equal(top.resolvedAt, null);
  assert.deepEqual(top.reporter, { id: member.user.id, username: 'r2.wang', displayName: 'r2.wang' });
  assert.ok(!JSON.stringify(list.body).includes('pbkdf2'), 'no password hash leaks');

  const dismiss = await call(worker, env, 'POST', `/admin/reports/${first.body.id}/dismiss`, { token: admin.token, body: {} });
  assert.equal(dismiss.status, 200);
  const open = await call(worker, env, 'GET', '/admin/reports?status=open', { token: admin.token });
  assert.deepEqual(open.body.reports.map(r => r.id), [second.body.id]);
  const dismissed = await call(worker, env, 'GET', '/admin/reports?status=dismissed', { token: admin.token });
  assert.deepEqual(dismissed.body.reports.map(r => r.id), [first.body.id]);
  assert.equal(dismissed.body.reports[0].resolvedBy, admin.user.id);
  assert.ok(dismissed.body.reports[0].resolvedAt > 0);
  const all = await call(worker, env, 'GET', '/admin/reports?status=all', { token: admin.token });
  assert.equal(all.body.reports.length, 2);
  const bad = await call(worker, env, 'GET', '/admin/reports?status=closed', { token: admin.token });
  assert.equal(bad.status, 400);
  assert.equal(bad.body.error, 'invalid_status');
});

test('resolve records the admin; second triage and unknown ids are 404 report_not_found', async () => {
  const { env, admin, member } = await setup();
  const created = await call(worker, env, 'POST', '/reports', { token: member.token, body: validReport() });
  const id = created.body.id;
  const ok = await call(worker, env, 'POST', `/admin/reports/${id}/resolve`, { token: admin.token, body: {} });
  assert.equal(ok.status, 200);
  const row = await env.DB.prepare('SELECT status, resolved_by, resolved_at FROM reports WHERE id = ?').bind(id).first();
  assert.equal(row.status, 'resolved');
  assert.equal(row.resolved_by, admin.user.id);
  assert.ok(row.resolved_at > 0);
  const resolvedList = await call(worker, env, 'GET', '/admin/reports?status=resolved', { token: admin.token });
  assert.deepEqual(resolvedList.body.reports.map(r => r.id), [id]);
  const again = await call(worker, env, 'POST', `/admin/reports/${id}/dismiss`, { token: admin.token, body: {} });
  assert.equal(again.status, 404);
  assert.equal(again.body.error, 'report_not_found');
  const kept = await env.DB.prepare('SELECT status FROM reports WHERE id = ?').bind(id).first();
  assert.equal(kept.status, 'resolved');
  const missing = await call(worker, env, 'POST', '/admin/reports/9999/resolve', { token: admin.token, body: {} });
  assert.equal(missing.status, 404);
  const unknownAction = await call(worker, env, 'POST', `/admin/reports/${id}/delete`, { token: admin.token, body: {} });
  assert.equal(unknownAction.status, 404);
});

test('member gets 403 and anonymous 401 on admin report routes; report unchanged', async () => {
  const { env, member } = await setup();
  const created = await call(worker, env, 'POST', '/reports', { token: member.token, body: validReport() });
  const routes = [
    ['GET', '/admin/reports'],
    ['GET', '/admin/reports?status=all'],
    ['POST', `/admin/reports/${created.body.id}/resolve`],
    ['POST', `/admin/reports/${created.body.id}/dismiss`],
  ];
  for (const [method, path] of routes) {
    const asMember = await call(worker, env, method, path, { token: member.token, body: method === 'POST' ? {} : undefined });
    assert.equal(asMember.status, 403, `member ${method} ${path}`);
    const anonymous = await call(worker, env, method, path, { body: method === 'POST' ? {} : undefined });
    assert.equal(anonymous.status, 401, `anonymous ${method} ${path}`);
  }
  const row = await env.DB.prepare('SELECT status FROM reports WHERE id = ?').bind(created.body.id).first();
  assert.equal(row.status, 'open');
});
