/* =====================================================
   sync-client.js — rex-api 客戶端（Bearer token）
   登入／申請帳號（待管理員審核）／登出／me、管理員審核、錯誤回報與管理員回報處理、outbox 傳輸、snapshot 下載與首次登入的 legacy 上傳。
   帳號管理（account-admin-tools）：登出所有裝置、變更密碼、我的回報、帳號表格／停用／啟用／解除拒絕／刪除申請／重設密碼、審核紀錄。
   401 一律清除本機 session、保留 outbox；403 password_change_required 會把 session 標記為需改密碼。
   ===================================================== */

const SyncClient = (function () {
  'use strict';

  const QUEUE_PATH = { attempts: '/sync/attempts', cards: '/sync/cards', reviewLogs: '/sync/review-logs', bookmarks: '/sync/bookmarks', exams: '/sync/exams', settings: '/sync/settings' };
  const KEY_FIELD = { attempts: 'clientId', cards: 'questionId', reviewLogs: 'clientId', bookmarks: 'questionId', exams: 'clientId', settings: 'updatedAt' };
  const BATCH = 40;
  let _base = null;
  let _fetch = null;
  let _store = null;

  function configure(options) {
    if (options && typeof options.base === 'string') _base = options.base.replace(/\/+$/, '');
    if (options && typeof options.fetch === 'function') _fetch = options.fetch;
    if (options && options.store) _store = options.store;
  }

  function base() {
    if (_base) return _base;
    if (typeof window !== 'undefined' && typeof window.REX_API_BASE === 'string') return window.REX_API_BASE.replace(/\/+$/, '');
    return '';
  }

  function store() {
    return _store || (typeof DataLoader !== 'undefined' ? DataLoader : null);
  }

  function doFetch(url, init) {
    const impl = _fetch || (typeof fetch === 'function' ? fetch : null);
    if (!impl) throw new Error('fetch unavailable');
    return impl(url, init);
  }

  class ApiError extends Error {
    constructor(status, code, message, extra) { super(message || code || `HTTP ${status}`); this.status = status; this.code = code; this.extra = extra || null; }
  }

  async function request(method, path, options) {
    const opts = options || {};
    const headers = { Accept: 'application/json' };
    if (opts.body !== undefined) headers['Content-Type'] = 'application/json';
    if (opts.auth !== false) {
      const session = store() && store().getSession();
      if (session) headers.Authorization = `Bearer ${session.token}`;
      else if (opts.auth === true) throw new ApiError(401, 'no_session', '請先登入');
    }
    let response;
    try {
      response = await doFetch(base() + path, { method, headers, body: opts.body === undefined ? undefined : JSON.stringify(opts.body) });
    } catch (error) {
      throw new ApiError(0, 'network', '無法連線到同步伺服器');
    }
    let data = null;
    try { data = await response.json(); } catch (e) { data = null; }
    if (response.status === 401 && opts.auth !== false) {
      if (store()) store().clearSession();
      throw new ApiError(401, (data && data.error) || 'unauthorized', '登入已失效，請重新登入');
    }
    if (response.status === 403 && data && data.error === 'password_change_required') _setMustChangePassword(true);
    if (!response.ok) throw new ApiError(response.status, data && data.error, data && data.message, data);
    return data;
  }

  function _saveSession(data) {
    const session = { token: data.token, expiresAt: data.expiresAt, username: data.user && data.user.username, displayName: data.user && data.user.displayName, role: data.user && data.user.role, mustChangePassword: !!(data.user && data.user.mustChangePassword) };
    store().setSession(session);
    return session;
  }

  function _setMustChangePassword(flag) {
    const s = store();
    const session = s && s.getSession();
    if (!session || !!session.mustChangePassword === !!flag) return;
    s.setSession(Object.assign({}, session, { mustChangePassword: !!flag }));
  }

  async function login(username, password) {
    const data = await request('POST', '/auth/login', { body: { username, password }, auth: false });
    return _saveSession(data);
  }

  /** Self-registration: the server answers {status: 'pending'} without a token until an admin approves the account.
   *  Only a bootstrap registration (first admin) returns a token, which is then stored as the session. */
  async function register(username, password, displayName) {
    const data = await request('POST', '/auth/register', { body: { username, password, displayName }, auth: false });
    if (data && data.token) return Object.assign({ status: 'active' }, _saveSession(data));
    return { status: (data && data.status) || 'pending', username: data && data.user && data.user.username };
  }

  async function logout() {
    try { await request('POST', '/auth/logout', { auth: true }); } catch (e) { /* session may already be gone */ }
    if (store()) store().clearSession();
  }

  function me() {
    return request('GET', '/auth/me', { auth: true });
  }

  /** Revoke every session of this account (all devices, this one included); the local session is cleared even on failure. */
  async function logoutAll() {
    try {
      return await request('POST', '/auth/logout-all', { body: {}, auth: true });
    } finally {
      if (store()) store().clearSession();
    }
  }

  /** Change own password (current one required); clears mustChangePassword on success. Passwords are never stored. */
  async function changePassword(currentPassword, newPassword) {
    const data = await request('POST', '/auth/change-password', { body: { currentPassword, newPassword }, auth: true });
    _setMustChangePassword(false);
    return data;
  }

  /** Own error reports with status and admin note, newest first. */
  async function listMyReports() {
    const data = await request('GET', '/reports/mine', { auth: true });
    return (data && data.reports) || [];
  }

  /** AttemptOutbox transport: posts one batch, resolves {accepted, invalid}; invalid items are dropped after a retry without them. */
  async function transport(queue, items) {
    const path = QUEUE_PATH[queue];
    const keyField = KEY_FIELD[queue];
    if (!path) throw new Error('unknown queue ' + queue);
    try {
      const data = await request('POST', path, { body: { items }, auth: true });
      return { accepted: data.acceptedIds || items.map(item => item[keyField]), invalid: [] };
    } catch (error) {
      if (error.status !== 400 || !error.extra || !Array.isArray(error.extra.errors)) throw error;
      const badIndexes = new Set(error.extra.errors.map(e => e.index));
      const invalid = items.filter((_, index) => badIndexes.has(index)).map(item => item[keyField]);
      const valid = items.filter((_, index) => !badIndexes.has(index));
      console.warn('[SyncClient] invalid items dropped', queue, error.extra.errors);
      if (!valid.length) return { accepted: [], invalid };
      const data = await request('POST', path, { body: { items: valid }, auth: true });
      return { accepted: data.acceptedIds || valid.map(item => item[keyField]), invalid };
    }
  }

  async function pushOutbox() {
    if (typeof AttemptOutbox === 'undefined') return { sent: 0, failed: 0, skipped: true };
    return AttemptOutbox.flush();
  }

  async function pullSnapshot() {
    const s = store();
    const sync = s.getProgress().sync;
    const snapshot = await request('GET', `/sync/snapshot?sinceAttemptId=${encodeURIComponent(sync.latestAttemptId || 0)}&sinceReviewLogId=${encodeURIComponent(sync.latestReviewLogId || 0)}`, { auth: true });
    return s.mergeSnapshot(snapshot);
  }

  /** Upload every local attempt/exam/bookmark not yet known to the server (first login or imported data), in batches of 40. */
  async function uploadUnsynced() {
    const s = store();
    const progress = s.getProgress();
    const result = { attempts: 0, exams: 0, bookmarks: 0 };
    const attempts = progress.attempts.filter(a => a.serverId == null && a.synced !== true);
    for (let i = 0; i < attempts.length; i += BATCH) {
      const chunk = attempts.slice(i, i + BATCH);
      const data = await request('POST', QUEUE_PATH.attempts, { body: { items: chunk }, auth: true });
      result.attempts += data.accepted || 0;
      s.markSynced({ attempts: chunk.map(a => a.clientId) });
    }
    const exams = progress.examHistory;
    for (let i = 0; i < exams.length; i += BATCH) {
      const chunk = exams.slice(i, i + BATCH);
      const data = await request('POST', QUEUE_PATH.exams, { body: { items: chunk }, auth: true });
      result.exams += data.accepted || 0;
      s.markSynced({ exams: chunk.map(e => e.clientId) });
    }
    const bookmarks = Object.keys(progress.bookmarks).map(id => ({ questionId: id, starred: progress.bookmarks[id].starred === true, updatedAt: progress.bookmarks[id].updatedAt || 0 }));
    for (let i = 0; i < bookmarks.length; i += BATCH) {
      const chunk = bookmarks.slice(i, i + BATCH);
      const data = await request('POST', QUEUE_PATH.bookmarks, { body: { items: chunk }, auth: true });
      result.bookmarks += data.accepted || 0;
      s.markSynced({ bookmarks: chunk.map(b => b.questionId) });
    }
    result.cards = 0;
    const cards = Object.values(progress.cards || {});
    for (let i = 0; i < cards.length; i += BATCH) {
      const chunk = cards.slice(i, i + BATCH);
      const data = await request('POST', QUEUE_PATH.cards, { body: { items: chunk }, auth: true });
      result.cards += data.accepted || 0;
      s.markSynced({ cards: chunk.map(c => c.questionId) });
    }
    result.reviewLogs = 0;
    const logs = (progress.reviewLogs || []).filter(l => l.serverId == null);
    for (let i = 0; i < logs.length; i += BATCH) {
      const chunk = logs.slice(i, i + BATCH);
      const data = await request('POST', QUEUE_PATH.reviewLogs, { body: { items: chunk }, auth: true });
      result.reviewLogs += data.accepted || 0;
      s.markSynced({ reviewLogs: chunk.map(l => l.clientId) });
    }
    if (progress.settings && progress.settings.updatedAt > 0) {
      await request('POST', QUEUE_PATH.settings, { body: { items: [progress.settings] }, auth: true });
      s.markSynced({ settings: true });
    }
    return result;
  }

  /** First login on a device: push everything local (including v2 legacy events) then pull the server snapshot. */
  async function afterLogin() {
    const s = store();
    const uploaded = await uploadUnsynced();
    const merged = await pullSnapshot();
    s.setMigratedLegacy(true);
    return { uploaded, merged };
  }

  function status() {
    const s = store();
    const session = s ? s.getSession() : null;
    const progress = s ? s.getProgress() : null;
    const outbox = progress ? progress.outbox : { attempts: [], bookmarks: [], exams: [] };
    return {
      loggedIn: !!session,
      username: session ? session.username : null,
      role: session ? session.role : null,
      mustChangePassword: !!(session && session.mustChangePassword),
      pending: outbox.attempts.length + outbox.bookmarks.length + outbox.exams.length,
      lastSyncAt: progress ? progress.sync.lastSyncAt : null,
    };
  }

  /** Admin: pending registrations, oldest first ([{id, username, displayName, createdAt}]). */
  async function listRegistrations() {
    const data = await request('GET', '/admin/registrations', { auth: true });
    return (data && data.registrations) || [];
  }

  function _reviewPath(id, action) {
    const n = Number(id);
    if (!Number.isInteger(n) || n <= 0) throw new ApiError(400, 'invalid_id', '帳號編號無效');
    return action ? `/admin/users/${n}/${action}` : `/admin/users/${n}`;
  }

  function _noteBody(note) {
    const text = typeof note === 'string' ? note.trim() : '';
    return text ? { note: text } : {};
  }

  function approveRegistration(id, note) {
    return request('POST', _reviewPath(id, 'approve'), { body: _noteBody(note), auth: true });
  }

  function rejectRegistration(id, note) {
    return request('POST', _reviewPath(id, 'reject'), { body: _noteBody(note), auth: true });
  }

  /* ── 帳號管理（change account-admin-tools） ── */

  /** Admin: every account [{id, username, displayName, role, status, createdAt, disabledAt, reviewedAt, lastLoginAt, mustChangePassword}]. */
  async function listUsers() {
    const data = await request('GET', '/admin/users', { auth: true });
    return (data && data.users) || [];
  }

  function disableUser(id, note) { return request('POST', _reviewPath(id, 'disable'), { body: _noteBody(note), auth: true }); }
  function enableUser(id, note) { return request('POST', _reviewPath(id, 'enable'), { body: _noteBody(note), auth: true }); }
  function unrejectUser(id, note) { return request('POST', _reviewPath(id, 'unreject'), { body: _noteBody(note), auth: true }); }

  /** Admin: issue a one-time temporary password; resolves {ok, username, temporaryPassword}. Do not log or persist the result. */
  function resetUserPassword(id) {
    return request('POST', _reviewPath(id, 'reset-password'), { body: {}, auth: true });
  }

  /** Admin: delete a pending/rejected registration without study data (frees the username). */
  function deleteRegistration(id, note) {
    return request('DELETE', _reviewPath(id), { body: _noteBody(note), auth: true });
  }

  /** Admin: newest audit entries (limit 1–100, default 100). */
  async function listAudit(limit) {
    const n = Number(limit);
    const query = Number.isInteger(n) && n >= 1 && n <= 100 ? `?limit=${n}` : '';
    const data = await request('GET', `/admin/audit${query}`, { auth: true });
    return (data && data.entries) || [];
  }

  /* ── 錯誤回報（change error-reports-and-concept-names） ── */
  const REPORT_STATUSES = ['open', 'resolved', 'dismissed', 'all'];

  /** Logged-in user: send an error report {kind, targetId, category, message, pageUrl?, sourceSha256?}; resolves {ok, id}. */
  function submitReport(payload) {
    return request('POST', '/reports', { body: payload, auth: true });
  }

  /** Admin: reports filtered by status (open | resolved | dismissed | all), newest first. */
  async function listReports(status) {
    const value = REPORT_STATUSES.includes(status) ? status : 'open';
    const data = await request('GET', `/admin/reports?status=${encodeURIComponent(value)}`, { auth: true });
    return (data && data.reports) || [];
  }

  function _reportPath(id, action) {
    const n = Number(id);
    if (!Number.isInteger(n) || n <= 0) throw new ApiError(400, 'invalid_id', '回報編號無效');
    return `/admin/reports/${n}/${action}`;
  }

  function resolveReport(id, note) {
    return request('POST', _reportPath(id, 'resolve'), { body: _noteBody(note), auth: true });
  }

  function dismissReport(id, note) {
    return request('POST', _reportPath(id, 'dismiss'), { body: _noteBody(note), auth: true });
  }

  return {
    configure, request, login, register, logout, logoutAll, changePassword, me, transport, pushOutbox, pullSnapshot, uploadUnsynced, afterLogin, status,
    listRegistrations, approveRegistration, rejectRegistration, listUsers, disableUser, enableUser, unrejectUser, resetUserPassword, deleteRegistration, listAudit,
    submitReport, listMyReports, listReports, resolveReport, dismissReport, ApiError, BATCH,
  };
})();
