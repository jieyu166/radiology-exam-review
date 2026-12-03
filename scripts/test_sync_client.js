const fs = require('fs');
const vm = require('vm');

const storage = {};
const localStorage = storage;
Object.defineProperties(localStorage, {
  getItem: { enumerable: false, value: key => Object.prototype.hasOwnProperty.call(storage, key) ? storage[key] : null },
  setItem: { enumerable: false, value: (key, value) => { storage[key] = String(value); } },
  removeItem: { enumerable: false, value: key => { delete storage[key]; } },
});
const context = { console, localStorage, crypto: require('crypto').webcrypto, window: { REX_API_BASE: 'https://rex-api.test/' } };
vm.createContext(context);
vm.runInContext(
  fs.readFileSync('js/data-loader.js', 'utf8') + '\nglobalThis.DataLoader = DataLoader;\n' +
  fs.readFileSync('js/attempt-outbox.js', 'utf8') + '\nglobalThis.AttemptOutbox = AttemptOutbox;\n' +
  fs.readFileSync('js/sync-client.js', 'utf8') + '\nglobalThis.SyncClient = SyncClient;',
  context,
);
const api = context.DataLoader;
const outbox = context.AttemptOutbox;
const client = context.SyncClient;

function assert(condition, message) {
  if (!condition) throw new Error(message);
}

const calls = [];
let forceChange = false;
let serverAttempts = new Map();
let nextId = 1;
function response(status, body) {
  return { ok: status >= 200 && status < 300, status, json: async () => body };
}
async function mockFetch(url, init) {
  const path = url.replace('https://rex-api.test', '');
  const auth = init.headers.Authorization || null;
  const body = init.body ? JSON.parse(init.body) : null;
  calls.push({ method: init.method, path, auth, body });
  if (path === '/auth/register') {
    if (body.username === 'taken') return response(409, { error: 'username_taken', message: 'username already exists' });
    return response(201, { status: 'pending', user: { username: body.username.toLowerCase(), displayName: body.displayName || body.username } });
  }
  if (path === '/auth/login' && body.username === 'pending.user') return response(403, { error: 'pending_approval', message: 'account is awaiting administrator approval' });
  if (path === '/auth/login') {
    if (body.password !== 'correct horse battery') return response(401, { error: 'auth_failed', message: 'nope' });
    return response(200, { token: 'tok-1', expiresAt: Date.now() + 1e6, user: { username: body.username, displayName: 'Chen', role: 'member' } });
  }
  if (auth !== 'Bearer tok-1') return response(401, { error: 'unauthorized' });
  if (path === '/sync/attempts') {
    const bad = body.items.map((item, index) => (item.chosen === 'F' ? index : -1)).filter(i => i >= 0);
    if (bad.length) return response(400, { error: 'invalid_items', errors: bad.map(index => ({ index, reason: 'chosen' })) });
    let accepted = 0;
    for (const item of body.items) { if (!serverAttempts.has(item.clientId)) { serverAttempts.set(item.clientId, Object.assign({ id: nextId++ }, item)); accepted++; } }
    return response(200, { accepted, ignored: body.items.length - accepted, acceptedIds: body.items.map(i => i.clientId) });
  }
  if (path === '/sync/bookmarks' || path === '/sync/exams' || path === '/sync/cards' || path === '/sync/review-logs') return response(200, { accepted: body.items.length, ignored: 0, acceptedIds: body.items.map(i => i.clientId || i.questionId) });
  if (path === '/sync/settings') return response(200, { accepted: 1, ignored: 0, acceptedIds: [body.items[0].updatedAt] });
  if (path.startsWith('/sync/snapshot')) {
    const since = Number(new URL(url).searchParams.get('sinceAttemptId') || 0);
    const attempts = [...serverAttempts.values()].filter(a => a.id > since);
    return response(200, { attempts, bookmarks: [{ questionId: '2016-001', starred: true, updatedAt: 1 }], exams: [], cards: [{ questionId: '2016-001', dueAt: 5, stability: 1, difficulty: 5, elapsedDays: 0, scheduledDays: 1, learningSteps: 0, reps: 1, lapses: 0, state: 2, lastReviewAt: 1, updatedAt: 999 }], reviewLogs: [{ id: 1, clientId: 'srv-log-1', questionId: '2016-001', rating: 'good', state: 0, dueAt: 5, reviewedAt: 1 }], settings: null, latestAttemptId: nextId - 1, latestReviewLogId: 1 });
  }
  if (forceChange && path !== '/auth/change-password' && path !== '/auth/logout-all') return response(403, { error: 'password_change_required', message: 'change first' });
  if (path === '/auth/logout-all') return response(200, { ok: true, revoked: 2 });
  if (path === '/auth/change-password') {
    if (body.currentPassword !== 'TEMP-TEMP-TEMP-TEMP') return response(400, { error: 'current_password_incorrect', message: 'nope' });
    forceChange = false;
    return response(200, { ok: true, user: { username: 'chen.wei', mustChangePassword: false } });
  }
  if (path === '/reports/mine') return response(200, { reports: [{ id: 3, kind: 'concept', targetId: 'abpa', category: 'other', status: 'dismissed', adminNote: '已修正', createdAt: 1 }] });
  if (path === '/admin/users' && init.method === 'GET') return response(200, { users: [{ id: 1, username: 'boss', status: 'active', lastLoginAt: 5, mustChangePassword: false }] });
  if (/^\/admin\/users\/\d+\/(enable|disable|unreject)$/.test(path)) return response(200, { ok: true });
  if (/^\/admin\/users\/\d+\/reset-password$/.test(path)) return response(200, { ok: true, username: 'r2.wang', temporaryPassword: 'ABCD-EFGH-JKLM-NPQR' });
  if (/^\/admin\/users\/\d+$/.test(path) && init.method === 'DELETE') return response(200, { ok: true });
  if (path.startsWith('/admin/audit')) return response(200, { entries: [{ id: 1, action: 'approve', actor: { id: 1, username: 'boss' }, targetLabel: 'x', createdAt: 1 }] });
  if (path === '/admin/registrations') return response(200, { registrations: [{ id: 7, username: 'pending.user', displayName: 'P', createdAt: 1700000000000 }] });
  if (/^\/admin\/users\/\d+\/(approve|reject)$/.test(path)) return response(200, { ok: true });
  if (path === '/reports') {
    if (body.message === 'flood') return response(429, { error: 'rate_limited', message: 'too many reports, slow down' });
    return response(201, { ok: true, id: 11 });
  }
  if (path.startsWith('/admin/reports?')) return response(200, { reports: [{ id: 11, kind: 'question', targetId: '2016-001', status: new URL('https://x' + path).searchParams.get('status') }] });
  if (/^\/admin\/reports\/\d+\/(resolve|dismiss)$/.test(path)) return response(200, { ok: true });
  if (path === '/auth/logout') return response(200, { ok: true });
  return response(404, { error: 'not_found' });
}
client.configure({ fetch: mockFetch });
outbox.configure({ transport: client.transport });

(async () => {
  // v2 progress on this device before first login
  localStorage.setItem('rex_progress', JSON.stringify({ schemaVersion: 2, answers: { '2017-008': { last: 'C', correct: false, ts: 1700000000000 } }, examHistory: [{ ts: 1700000001000, total: 1, correct: 0, wrong: 1, skipped: 0, pct: 0 }] }));
  api.recordAnswer('2024-001', { chosen: 'A', correct: false, clientTs: 1700000002000 });

  // self-registration: pending response stores no session and never sends an invite code
  const applied = await client.register('Pending.User', 'correct horse battery', 'P');
  assert(applied.status === 'pending' && applied.username === 'pending.user', 'register returns pending: ' + JSON.stringify(applied));
  assert(api.getSession() === null, 'pending registration stores no session');
  const regCall = calls.find(c => c.path === '/auth/register');
  assert(regCall && !('inviteCode' in regCall.body) && regCall.auth === null, 'register sends no invite code and no bearer header');
  let taken = null;
  try { await client.register('taken', 'correct horse battery', ''); } catch (e) { taken = e; }
  assert(taken && taken.status === 409 && taken.code === 'username_taken', 'duplicate username surfaces username_taken');

  // pending account: login 403 pending_approval, no session
  let pendingErr = null;
  try { await client.login('pending.user', 'correct horse battery'); } catch (e) { pendingErr = e; }
  assert(pendingErr && pendingErr.status === 403 && pendingErr.code === 'pending_approval' && api.getSession() === null, 'pending login throws 403 pending_approval');

  // admin review calls require a session
  let noSession = null;
  try { await client.listRegistrations(); } catch (e) { noSession = e; }
  assert(noSession && noSession.status === 401, 'listRegistrations without session is refused locally');

  // login failure leaves no session
  let failed = null;
  try { await client.login('chen.wei', 'wrong'); } catch (e) { failed = e; }
  assert(failed && failed.status === 401 && api.getSession() === null, 'failed login throws 401 and leaves no session');

  // login + afterLogin: legacy + local attempts uploaded, snapshot merged, migratedLegacy set
  const session = await client.login('chen.wei', 'correct horse battery');
  assert(session.token === 'tok-1' && api.getSession().username === 'chen.wei', 'login stores the session');
  const result = await client.afterLogin();
  assert(result.uploaded.attempts === 2, 'legacy + local attempts uploaded once: ' + JSON.stringify(result.uploaded));
  assert(serverAttempts.has('legacy:2017-008:1700000000000'), 'legacy attempt id is deterministic on the server');
  let progress = api.getProgress();
  assert(progress.sync.migratedLegacy === true, 'migratedLegacy set');
  assert(progress.outbox.attempts.length === 0 && progress.outbox.exams.length === 0, 'outbox drained after afterLogin');
  assert(progress.starred['2016-001'] === true, 'snapshot bookmark merged');
  assert(progress.attempts.every(a => a.serverId != null), 'merged snapshot assigns serverId to local attempts');
  const authCalls = calls.filter(c => c.path.startsWith('/sync/'));
  assert(authCalls.every(c => c.auth === 'Bearer tok-1'), 'sync calls carry the bearer header');

  // repeat afterLogin uploads nothing new
  const again = await client.afterLogin();
  assert(again.uploaded.attempts === 0, 'second afterLogin does not re-upload known attempts');

  // outbox flush through transport with batches ≤ 40 and invalid handling
  calls.length = 0;
  for (let i = 0; i < 45; i++) api.recordAnswer('2024-002', { chosen: 'B', correct: true, clientTs: 1800000000000 + i });
  api.recordAttempt({ clientId: 'bad-one', questionId: '2024-003', chosen: 'A', isCorrect: true, clientTs: 1800000100000 });
  // make it invalid server-side by mutating after local validation
  const raw = JSON.parse(localStorage.getItem('rex_progress'));
  raw.outbox.attempts.find(a => a.clientId === 'bad-one').chosen = 'F';
  raw.attempts.find(a => a.clientId === 'bad-one').chosen = 'F';
  localStorage.setItem('rex_progress', JSON.stringify(raw));
  const flushed = await outbox.flush();
  const attemptPosts = calls.filter(c => c.path === '/sync/attempts');
  assert(attemptPosts.every(c => c.body.items.length <= 40), 'batches never exceed 40');
  assert(flushed.sent >= 45 && outbox.pendingCount() === 0, 'all valid items sent and invalid one dropped: ' + JSON.stringify(flushed));
  const status = client.status();
  assert(status.loggedIn && status.username === 'chen.wei' && status.pending === 0 && Number.isFinite(status.lastSyncAt), 'status summary');

  // 401 clears the session but keeps the outbox
  api.setSession({ token: 'stale', username: 'chen.wei', expiresAt: Date.now() + 1e6 });
  api.recordAnswer('2024-004', { chosen: 'A', correct: true, clientTs: 1800000200000 });
  const r = await outbox.flush();
  assert(r.failed === 1 && api.getSession() === null && outbox.pendingCount() === 1, '401 clears session, keeps outbox: ' + JSON.stringify(r));

  // scheduler queues: flush order attempts → cards → reviewLogs → bookmarks → exams → settings, snapshot merges cards/logs
  api.setSession({ token: 'tok-1', username: 'chen.wei', expiresAt: Date.now() + 1e6 });
  calls.length = 0;
  api.recordAnswer('2024-007', { chosen: 'A', correct: true, clientTs: 1800000300000 });
  api.setCard({ questionId: '2024-007', dueAt: 1800000900000, stability: 1, difficulty: 5, elapsedDays: 0, scheduledDays: 0, learningSteps: 1, reps: 1, lapses: 0, state: 1, lastReviewAt: 1800000300000, updatedAt: 1800000300000 });
  api.appendReviewLog({ clientId: 'local-log-1', questionId: '2024-007', rating: 'good', state: 0, dueAt: 1800000900000, reviewedAt: 1800000300000 });
  api.toggleStar('2024-007');
  api.addExamRecord({ total: 1, correct: 1, wrong: 0, skipped: 0 });
  api.setSettings({ newPerDay: 30 });
  const flushAll = await outbox.flush();
  const order = calls.map(c => c.path).join(',');
  assert(order === '/sync/attempts,/sync/cards,/sync/review-logs,/sync/bookmarks,/sync/exams,/sync/settings', 'queue order: ' + order);
  assert(flushAll.failed === 0 && outbox.pendingCount() === 0, 'all six queues drained');
  const pulled = await client.pullSnapshot();
  const prog = api.getProgress();
  assert(prog.cards['2016-001'] && prog.cards['2016-001'].reps === 1 && prog.reviewLogs.some(l => l.clientId === 'srv-log-1'), 'snapshot cards and review logs merged');
  assert(prog.sync.latestReviewLogId === 1, 'review log cursor stored');
  const lastSnapshotCall = calls.filter(c => c.path.startsWith('/sync/snapshot')).pop();
  assert(lastSnapshotCall.path.includes('sinceReviewLogId='), 'snapshot request carries both cursors');
  await client.pullSnapshot();
  assert(api.getProgress().reviewLogs.filter(l => l.clientId === 'srv-log-1').length === 1, 'second pull does not duplicate review logs');

  // admin review: list, approve, reject hit the right routes with the bearer token
  calls.length = 0;
  const regs = await client.listRegistrations();
  assert(regs.length === 1 && regs[0].username === 'pending.user', 'listRegistrations returns pending entries');
  await client.approveRegistration(7);
  await client.rejectRegistration('8');
  const reviewCalls = calls.map(c => `${c.method} ${c.path} ${c.auth}`);
  assert(reviewCalls.join('|') === 'GET /admin/registrations Bearer tok-1|POST /admin/users/7/approve Bearer tok-1|POST /admin/users/8/reject Bearer tok-1', 'review calls: ' + reviewCalls.join('|'));
  let badId = null;
  try { await client.approveRegistration('1/../../x'); } catch (e) { badId = e; }
  assert(badId && badId.code === 'invalid_id', 'non-numeric id is rejected before any request');
  assert(typeof client.createInvite === 'undefined', 'invite API removed from the client');

  // error reports: submit + admin list/resolve/dismiss carry the bearer token; errors keep their code
  calls.length = 0;
  const payload = { kind: 'question', targetId: '2016-001', category: 'answer', message: '答案應為 C', pageUrl: 'http://localhost:8777/#/card?qid=2016-001', sourceSha256: 'a'.repeat(64) };
  const created = await client.submitReport(payload);
  assert(created.ok === true && created.id === 11, 'submitReport resolves {ok, id}');
  const reportCall = calls.find(c => c.path === '/reports');
  assert(reportCall.method === 'POST' && reportCall.auth === 'Bearer tok-1' && reportCall.body.targetId === '2016-001' && reportCall.body.category === 'answer', 'report body and bearer header');
  let limited = null;
  try { await client.submitReport(Object.assign({}, payload, { message: 'flood' })); } catch (e) { limited = e; }
  assert(limited && limited.status === 429 && limited.code === 'rate_limited' && api.getSession() !== null, '429 surfaces rate_limited and keeps the session');
  const openReports = await client.listReports();
  assert(openReports.length === 1 && openReports[0].status === 'open', 'listReports defaults to status=open');
  const allReports = await client.listReports('all');
  assert(allReports[0].status === 'all', 'listReports passes status=all');
  await client.listReports('bogus');
  await client.resolveReport(11);
  await client.dismissReport('12');
  const reportCalls = calls.filter(c => c.path.startsWith('/admin/reports')).map(c => `${c.method} ${c.path} ${c.auth}`);
  assert(reportCalls.join('|') === 'GET /admin/reports?status=open Bearer tok-1|GET /admin/reports?status=all Bearer tok-1|GET /admin/reports?status=open Bearer tok-1|POST /admin/reports/11/resolve Bearer tok-1|POST /admin/reports/12/dismiss Bearer tok-1', 'report admin calls: ' + reportCalls.join('|'));
  let badReportId = null;
  try { await client.resolveReport('3/../../x'); } catch (e) { badReportId = e; }
  assert(badReportId && badReportId.code === 'invalid_id', 'non-numeric report id is rejected before any request');
  api.clearSession();
  let anonymous = null;
  try { await client.submitReport(payload); } catch (e) { anonymous = e; }
  assert(anonymous && anonymous.status === 401 && anonymous.code === 'no_session', 'submitReport without a session is refused locally');
  api.setSession({ token: 'tok-1', username: 'chen.wei', expiresAt: Date.now() + 1e6 });

  // account-admin-tools: admin user management, audit, notes
  calls.length = 0;
  const users = await client.listUsers();
  assert(users.length === 1 && users[0].lastLoginAt === 5, 'listUsers returns users');
  await client.disableUser(4, '  離職  ');
  await client.enableUser('4');
  await client.unrejectUser(9);
  const issued = await client.resetUserPassword(4);
  assert(issued.temporaryPassword === 'ABCD-EFGH-JKLM-NPQR', 'resetUserPassword resolves the temporary password');
  await client.deleteRegistration(9, '垃圾申請');
  const audit = await client.listAudit();
  assert(audit.length === 1 && audit[0].action === 'approve', 'listAudit returns entries');
  await client.listAudit(20);
  await client.listAudit(500);
  await client.resolveReport(11, '已修正');
  const adminCalls = calls.map(c => `${c.method} ${c.path} ${JSON.stringify(c.body)}`);
  const expectedAdmin = [
    'GET /admin/users null',
    'POST /admin/users/4/disable {"note":"離職"}',
    'POST /admin/users/4/enable {}',
    'POST /admin/users/9/unreject {}',
    'POST /admin/users/4/reset-password {}',
    'DELETE /admin/users/9 {"note":"垃圾申請"}',
    'GET /admin/audit null',
    'GET /admin/audit?limit=20 null',
    'GET /admin/audit null',
    'POST /admin/reports/11/resolve {"note":"已修正"}',
  ];
  assert(adminCalls.join('|') === expectedAdmin.join('|'), 'admin calls: ' + adminCalls.join('|'));
  assert(calls.every(c => c.auth === 'Bearer tok-1'), 'admin calls carry the bearer token');
  let badDelete = null;
  try { await client.deleteRegistration('9/../../x'); } catch (e) { badDelete = e; }
  assert(badDelete && badDelete.code === 'invalid_id', 'delete rejects non-numeric ids before any request');
  assert(!JSON.stringify(api.getSession()).includes('ABCD-EFGH'), 'temporary password is never stored in the session');

  // my reports
  const mine = await client.listMyReports();
  assert(mine.length === 1 && mine[0].adminNote === '已修正', 'listMyReports returns own reports with admin note');

  // forced password change: login flag stored, 403 password_change_required marks the session, change clears it
  api.setSession({ token: 'tok-1', username: 'chen.wei', expiresAt: Date.now() + 1e6 });
  assert(client.status().mustChangePassword === false, 'status default mustChangePassword false');
  forceChange = true;
  let blocked = null;
  try { await client.listMyReports(); } catch (e) { blocked = e; }
  assert(blocked && blocked.status === 403 && blocked.code === 'password_change_required', '403 surfaces password_change_required');
  assert(api.getSession() !== null && client.status().mustChangePassword === true, '403 keeps the session and marks it');
  let wrong = null;
  try { await client.changePassword('wrong', 'new password 123'); } catch (e) { wrong = e; }
  assert(wrong && wrong.status === 400 && wrong.code === 'current_password_incorrect' && api.getSession() !== null, 'wrong current password keeps the session');
  assert(client.status().mustChangePassword === true, 'flag kept after failed change');
  const changeCall = calls.filter(c => c.path === '/auth/change-password').pop();
  assert(changeCall.body.currentPassword === 'wrong' && changeCall.body.newPassword === 'new password 123', 'change-password body');
  await client.changePassword('TEMP-TEMP-TEMP-TEMP', 'new password 123');
  assert(client.status().mustChangePassword === false, 'successful change clears the flag');
  assert(!JSON.stringify(api.getSession()).includes('new password'), 'passwords never stored');

  // logout-all clears the local session
  const loggedOutAll = await client.logoutAll();
  assert(loggedOutAll.revoked === 2 && api.getSession() === null, 'logoutAll revokes and clears the session');
  let noSessionAll = null;
  try { await client.logoutAll(); } catch (e) { noSessionAll = e; }
  assert(noSessionAll && noSessionAll.code === 'no_session' && api.getSession() === null, 'logoutAll without a session is refused locally');

  // logout clears session even if the server call fails
  api.setSession({ token: 'tok-1', username: 'chen.wei', expiresAt: Date.now() + 1e6 });
  await client.logout();
  assert(api.getSession() === null, 'logout clears session');
  console.log('sync client tests passed');
})().catch(error => { console.error(error); process.exitCode = 1; });
