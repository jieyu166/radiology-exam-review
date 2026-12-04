/* =====================================================
   vault-app.js — vault-native review-site application
   ===================================================== */

const VaultApp = (function () {
  'use strict';

  const state = {
    indexes: null,
    year: '',
    sub: '',
    checked: false,
    starred: false,
    wrong: false,
    cardIndex: 0,
    examEntries: [],
    examNotes: [],
    examAnswers: {},
    examElapsed: {},
    drillQueue: null,
    conceptSub: '',
    conceptQuery: '',
    examIndex: 0,
    routeToken: 0,
  };

  function _esc(value) {
    return String(value == null ? '' : value)
      .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;').replace(/'/g, '&#39;');
  }

  function _route() {
    const raw = (window.location.hash || '#/card').slice(2);
    const [path, query] = raw.split('?');
    const params = new URLSearchParams(query || '');
    return { path: path || 'card', id: path && path.includes('/') ? decodeURIComponent(path.split('/').slice(1).join('/')) : '', params };
  }

  function _navigate(hash) {
    window.location.hash = hash;
  }

  function _main() {
    return document.getElementById('main-content');
  }

  function _entries(kind) {
    if (!state.indexes) return [];
    const source = kind === 'question' ? state.indexes.questions.entries : state.indexes.concepts.entries;
    return Array.isArray(source) ? source : [];
  }

  function _years(entry) {
    const years = Array.isArray(entry.years) ? entry.years : (entry.year == null ? [] : [entry.year]);
    return years.map(value => String(value));
  }

  /** A question may belong to several subspecialties (list) — older indexes carried a single string. */
  function _subs(entry) {
    const value = entry.subspecialty;
    if (Array.isArray(value)) return value.map(v => String(v)).filter(Boolean);
    return value ? [String(value)] : [];
  }

  function _isWrong(answerEntry) {
    const wc = window.RexScheduler && window.RexScheduler.wrongCriterion;
    return wc ? wc.isWrong(answerEntry) : (!!answerEntry && answerEntry.correct === false);
  }

  function _questionEntries(options) {
    const config = options || {};
    const progress = typeof DataLoader !== 'undefined' ? DataLoader.getProgress() : { starred: {}, answers: {} };
    return _entries('question').filter(entry => {
      if (config.scorableOnly && entry.scorable === false) return false;
      if (state.year && !_years(entry).includes(String(state.year))) return false;
      if (state.sub && !_subs(entry).includes(state.sub)) return false;
      if (state.checked && entry.checked !== true) return false;
      if (state.starred && progress.starred[entry.id] !== true) return false;
      if (state.wrong && !_isWrong(progress.answers[entry.id])) return false;
      return true;
    });
  }

  function _setActiveNav(path) {
    document.querySelectorAll('.nav-tab, .bottom-tab').forEach(button => {
      const route = (button.dataset.route || '').replace(/^#\//, '');
      const active = path === route || (route === 'exam' && path.startsWith('exam')) || (route === 'concepts' && path.startsWith('concept')) || (route === 'review' && path === 'stats');
      button.classList.toggle('active', active);
      button.setAttribute('aria-selected', active ? 'true' : 'false');
    });
  }

  function _populateFilters() {
    const years = [...new Set(_entries('question').flatMap(_years))].sort();
    const yearSelect = document.getElementById('year-select');
    if (yearSelect) yearSelect.innerHTML = '<option value="">全部年份</option>' + years.map(year => `<option value="${_esc(year)}">${_esc(year)} 年</option>`).join('');
    const subs = [...new Set(_entries('question').flatMap(_subs))].sort();
    const pills = document.getElementById('subspecialty-pills');
    if (pills) pills.innerHTML = ['<button class="pill active" data-sub="">全部</button>'].concat(subs.map(sub => `<button class="pill" data-sub="${_esc(sub)}">${_esc(sub)}</button>`)).join('');
    if (yearSelect) yearSelect.value = state.year;
    _bindFilterEvents();
  }

  function _bindFilterEvents() {
    const yearSelect = document.getElementById('year-select');
    if (yearSelect && !yearSelect.dataset.vaultBound) {
      yearSelect.dataset.vaultBound = '1';
      yearSelect.addEventListener('change', () => { state.year = yearSelect.value; state.cardIndex = 0; _renderRoute(); });
    }
    document.querySelectorAll('#subspecialty-pills .pill').forEach(button => {
      if (button.dataset.vaultBound) return;
      button.dataset.vaultBound = '1';
      button.addEventListener('click', () => {
        state.sub = button.dataset.sub || '';
        document.querySelectorAll('#subspecialty-pills .pill').forEach(item => item.classList.toggle('active', item.dataset.sub === state.sub));
        state.cardIndex = 0;
        _renderRoute();
      });
    });
    [['checked-toggle', 'checked'], ['starred-toggle', 'starred'], ['wrong-toggle', 'wrong']].forEach(([id, key]) => {
      const input = document.getElementById(id);
      if (!input || input.dataset.vaultBound) return;
      input.dataset.vaultBound = '1';
      input.addEventListener('change', () => { state[key] = input.checked; state.cardIndex = 0; _renderRoute(); });
    });
  }

  /* ── 手機版篩選摘要列與底部抽屜（mobile-layout-and-navigation） ── */
  function _updateFilterSummary() {
    if (typeof FilterSummary === 'undefined') return;
    const summary = FilterSummary.describe(state);
    const text = document.getElementById('filter-summary-text');
    if (text) text.textContent = summary.text;
    const count = document.getElementById('filter-active-count');
    if (count) { count.hidden = !summary.activeCount; count.textContent = summary.activeCount ? String(summary.activeCount) : ''; }
    const button = document.getElementById('filter-open-btn');
    if (button) button.setAttribute('aria-label', summary.activeCount ? `篩選（已套用 ${summary.activeCount} 項）` : '篩選');
  }

  function _isFilterSheetOpen() {
    const bar = document.getElementById('filter-bar');
    return !!bar && bar.classList.contains('is-open');
  }

  function _setFilterSheetOpen(open) {
    const bar = document.getElementById('filter-bar');
    if (!bar) return;
    const wasOpen = bar.classList.contains('is-open');
    bar.classList.toggle('is-open', open);
    document.body.classList.toggle('sheet-open', open);
    const backdrop = document.getElementById('filter-backdrop');
    if (backdrop) backdrop.hidden = !open;
    const button = document.getElementById('filter-open-btn');
    if (button) button.setAttribute('aria-expanded', open ? 'true' : 'false');
    if (open && !wasOpen) {
      const done = document.getElementById('filter-done-btn');
      if (done) done.focus({ preventScroll: true });
    } else if (!open && wasOpen && button && button.offsetParent !== null) {
      button.focus({ preventScroll: true });
    }
  }

  function _bindFilterSheet() {
    const button = document.getElementById('filter-open-btn');
    if (!button || button.dataset.vaultBound) return;
    button.dataset.vaultBound = '1';
    button.addEventListener('click', () => _setFilterSheetOpen(!_isFilterSheetOpen()));
    const done = document.getElementById('filter-done-btn');
    if (done) done.addEventListener('click', () => _setFilterSheetOpen(false));
    const backdrop = document.getElementById('filter-backdrop');
    if (backdrop) backdrop.addEventListener('click', () => _setFilterSheetOpen(false));
    document.addEventListener('keydown', event => {
      if (event.key !== 'Escape') return;
      if (_isFilterSheetOpen()) _setFilterSheetOpen(false);
      else if (_isSettingsOpen() && _isNarrow()) _setSettingsOpen(false);
    });
    _updateFilterSummary();
  }

  function _isNarrow() {
    return typeof window.matchMedia === 'function' && window.matchMedia('(max-width: 767px)').matches;
  }

  /* ── 設定面板開關：齒輪、底部「設定」、面板內「關閉」共用 ── */
  function _isSettingsOpen() {
    const panel = document.getElementById('settings-panel');
    return !!panel && !panel.hidden;
  }

  function _setSettingsOpen(open) {
    const panel = document.getElementById('settings-panel');
    if (!panel) return;
    panel.hidden = !open;
    ['settings-toggle', 'bottom-settings-tab'].forEach(id => {
      const el = document.getElementById(id);
      if (el) el.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    if (open) _setFilterSheetOpen(false);
  }

  function _bindSettingsPanel() {
    const settings = document.getElementById('settings-toggle');
    if (settings && !settings.dataset.vaultBound) {
      settings.dataset.vaultBound = '1';
      settings.addEventListener('click', () => _setSettingsOpen(!_isSettingsOpen()));
    }
    const close = document.getElementById('settings-close');
    if (close && !close.dataset.vaultBound) {
      close.dataset.vaultBound = '1';
      close.addEventListener('click', () => _setSettingsOpen(false));
    }
    const statsLink = document.getElementById('stats-link');
    if (statsLink && !statsLink.dataset.vaultBound) {
      statsLink.dataset.vaultBound = '1';
      statsLink.addEventListener('click', () => { if (_isNarrow()) _setSettingsOpen(false); });
    }
    const progressExport = document.getElementById('progress-export-btn');
    if (progressExport && !progressExport.dataset.vaultBound) {
      progressExport.dataset.vaultBound = '1';
      progressExport.addEventListener('click', () => _download(DataLoader.exportProgress(), 'rex-progress.json'));
    }
    const progressClear = document.getElementById('progress-clear-btn');
    if (progressClear && !progressClear.dataset.vaultBound) {
      progressClear.dataset.vaultBound = '1';
      progressClear.addEventListener('click', () => { if (window.confirm('確定清除學習記錄？')) { DataLoader.clearProgress(); _renderRoute(); } });
    }
    const progressImport = document.getElementById('progress-import-btn');
    const progressFile = document.getElementById('progress-import-file');
    if (progressImport && progressFile && !progressImport.dataset.vaultBound) {
      progressImport.dataset.vaultBound = '1';
      progressImport.addEventListener('click', () => progressFile.click());
      progressFile.addEventListener('change', () => {
        const file = progressFile.files && progressFile.files[0];
        if (!file) return;
        const reader = new FileReader();
        reader.onload = () => { try { DataLoader.importProgress(JSON.parse(reader.result)); _renderRoute(); } catch (error) { console.warn('[VaultApp] progress import failed', error); } };
        reader.readAsText(file);
      });
    }
  }

  /* ── 帳號與同步面板 ── */
  function _formatSyncTime(ts) {
    if (!Number.isFinite(ts)) return '尚未同步';
    const d = new Date(ts);
    return `${String(d.getHours()).padStart(2, '0')}:${String(d.getMinutes()).padStart(2, '0')}`;
  }

  function _accountMessage(text, isError) {
    const el = document.getElementById('account-message');
    if (!el) return;
    el.hidden = !text;
    el.textContent = text || '';
    el.classList.toggle('error', !!isError);
  }

  function _refreshAccountPanel() {
    if (typeof SyncClient === 'undefined') return;
    const status = SyncClient.status();
    const loggedOut = document.getElementById('account-logged-out');
    const loggedIn = document.getElementById('account-logged-in');
    if (loggedOut) loggedOut.hidden = status.loggedIn;
    if (loggedIn) loggedIn.hidden = !status.loggedIn;
    const name = document.getElementById('account-username');
    if (name) name.textContent = status.username || '';
    const role = document.getElementById('account-role');
    if (role) role.textContent = status.role === 'admin' ? '（管理者）' : '';
    const adminReady = _isAdminReady(status);
    for (const id of ['admin-registrations', 'admin-reports', 'admin-users', 'admin-audit']) {
      const box = document.getElementById(id);
      if (box) box.hidden = !adminReady;
    }
    _applyPasswordChangeMode(status);
    const sync = document.getElementById('sync-status');
    if (sync) sync.textContent = status.loggedIn
      ? `同步狀態：待同步 ${status.pending} 筆，上次同步 ${_formatSyncTime(status.lastSyncAt)}`
      : `同步狀態：未登入（本機已記錄，登入後上傳）`;
  }

  function _loginErrorMessage(error) {
    if (error.code === 'pending_approval') return '帳號審核中，請等待管理員開通';
    if (error.code === 'rejected') return '帳號申請未通過，如有疑問請聯絡管理員';
    if (error.status === 423) return `帳號暫時鎖定，請 ${Math.ceil((error.extra && error.extra.retryAfterSeconds || 900) / 60)} 分鐘後再試`;
    if (error.status === 429) return '登入嘗試過於頻繁，請稍後再試';
    if (error.status === 401) return '帳號或密碼錯誤';
    return error.message;
  }

  function _formatApplyTime(ts) {
    const d = new Date(Number(ts));
    if (!Number.isFinite(d.getTime())) return '—';
    const pad = n => String(n).padStart(2, '0');
    return `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())} ${pad(d.getHours())}:${pad(d.getMinutes())}`;
  }

  /** Admin only: fetch pending registrations and render them with approve/reject buttons (DOM nodes, no innerHTML). */
  async function _loadRegistrations() {
    const box = document.getElementById('admin-registrations');
    const list = document.getElementById('registration-list');
    const empty = document.getElementById('registrations-empty');
    if (!box || !list || typeof SyncClient === 'undefined') return;
    if (!_isAdminReady()) { box.hidden = true; list.textContent = ''; return; }
    box.hidden = false;
    let registrations;
    try {
      registrations = await SyncClient.listRegistrations();
    } catch (error) {
      list.textContent = '';
      if (empty) { empty.hidden = false; empty.textContent = `無法載入待審核清單：${error.message}`; }
      if (error.status === 401 || error.status === 403) _refreshAccountPanel();
      return;
    }
    list.textContent = '';
    if (empty) { empty.hidden = registrations.length > 0; empty.textContent = '目前沒有待審核的申請。'; }
    for (const reg of registrations) {
      const item = document.createElement('li');
      item.className = 'registration-item';
      const info = document.createElement('span');
      info.className = 'registration-info';
      const name = document.createElement('strong');
      name.textContent = reg.username;
      info.appendChild(name);
      if (reg.displayName && reg.displayName !== reg.username) info.appendChild(document.createTextNode(`（${reg.displayName}）`));
      const time = document.createElement('span');
      time.className = 'registration-time';
      time.textContent = `申請時間 ${_formatApplyTime(reg.createdAt)}`;
      info.appendChild(time);
      const actions = document.createElement('span');
      actions.className = 'registration-actions';
      for (const [action, label, cls] of [['approve', '核准', 'btn btn-primary btn-sm'], ['reject', '拒絕', 'btn btn-danger btn-sm']]) {
        const button = document.createElement('button');
        button.type = 'button';
        button.className = cls;
        button.textContent = label;
        button.dataset.regAction = action;
        button.dataset.id = String(reg.id);
        button.dataset.username = reg.username;
        actions.appendChild(button);
      }
      item.appendChild(info);
      item.appendChild(actions);
      list.appendChild(item);
    }
  }

  /** Admin only: error reports filtered by the status select (DOM nodes via ReportDialog.renderReportItem). */
  async function _loadReports() {
    const box = document.getElementById('admin-reports');
    const list = document.getElementById('report-list');
    const empty = document.getElementById('reports-empty');
    if (!box || !list || typeof SyncClient === 'undefined' || typeof ReportDialog === 'undefined') return;
    if (!_isAdminReady()) { box.hidden = true; list.textContent = ''; return; }
    box.hidden = false;
    const filter = document.getElementById('report-status-filter');
    const wanted = filter ? filter.value : 'open';
    let reports;
    try {
      reports = await SyncClient.listReports(wanted);
    } catch (error) {
      list.textContent = '';
      if (empty) { empty.hidden = false; empty.textContent = `無法載入錯誤回報：${error.status === 404 ? '回報服務尚未啟用' : error.message}`; }
      if (error.status === 401 || error.status === 403) _refreshAccountPanel();
      return;
    }
    list.textContent = '';
    if (empty) { empty.hidden = reports.length > 0; empty.textContent = wanted === 'open' ? '目前沒有未處理的回報。' : '沒有符合條件的回報。'; }
    for (const report of reports) list.appendChild(ReportDialog.renderReportItem(document, report));
  }

  /** Open the settings panel at the account section (used when an anonymous user presses 「回報錯誤」). */
  function _openAccountSection() {
    _setSettingsOpen(true);
    const loginForm = document.getElementById('login-form');
    const registerForm = document.getElementById('register-form');
    if (loginForm && registerForm && !SyncClient.status().loggedIn) { loginForm.hidden = false; registerForm.hidden = true; }
    _refreshAccountPanel();
    _accountMessage('請先登入後回報', true);
    const section = document.getElementById('account-section');
    if (section && typeof section.scrollIntoView === 'function') section.scrollIntoView({ behavior: 'smooth', block: 'start' });
    const username = document.getElementById('login-username');
    if (username && !SyncClient.status().loggedIn) username.focus({ preventScroll: true });
  }

  function _bindReporting() {
    if (typeof ReportDialog === 'undefined' || typeof SyncClient === 'undefined') return;
    ReportDialog.install(document, {
      client: SyncClient,
      isLoggedIn: () => SyncClient.status().loggedIn,
      onLoginRequired: _openAccountSection,
      getLocation: () => window.location.href,
    });
    const refresh = document.getElementById('refresh-reports-btn');
    if (refresh && !refresh.dataset.vaultBound) {
      refresh.dataset.vaultBound = '1';
      refresh.addEventListener('click', () => { _loadReports(); });
    }
    const filter = document.getElementById('report-status-filter');
    if (filter && !filter.dataset.vaultBound) {
      filter.dataset.vaultBound = '1';
      filter.addEventListener('change', () => { _loadReports(); });
    }
    const list = document.getElementById('report-list');
    if (list && !list.dataset.vaultBound) {
      list.dataset.vaultBound = '1';
      list.addEventListener('click', async event => {
        const button = event.target.closest('button[data-report-action]');
        if (!button || !list.contains(button)) return;
        const action = button.dataset.reportAction;
        const item = button.closest('[data-report-id]');
        const noteInput = item ? item.querySelector('.report-note-input') : null;
        const checked = typeof AccountAdmin !== 'undefined' ? AccountAdmin.normalizeNote(noteInput ? noteInput.value : '') : { note: '', error: null };
        if (checked.error) { _adminNotice(checked.error, true); return; }
        list.querySelectorAll('button').forEach(b => { b.disabled = true; });
        try {
          if (action === 'resolve') await SyncClient.resolveReport(button.dataset.id, checked.note);
          else await SyncClient.dismissReport(button.dataset.id, checked.note);
          _adminNotice(action === 'resolve' ? '已標記為已處理。' : '已標記為不處理。');
        } catch (error) {
          _adminNotice(`處理回報失敗：${error.status === 404 ? '此回報已被處理或不存在' : error.message}`, true);
        }
        await _loadReports();
        _loadAudit();
      });
    }
    _loadReports();
  }

  /* ── 帳號管理與自助工具（change account-admin-tools） ── */
  function _isAdminReady(statusArg) {
    if (typeof SyncClient === 'undefined') return false;
    const status = statusArg || SyncClient.status();
    return !!(status.loggedIn && status.role === 'admin' && !status.mustChangePassword);
  }

  /** Account-panel message plus a toast, so feedback is visible while the admin is scrolled down a long table. */
  function _adminNotice(text, isError) {
    _accountMessage(text, isError);
    if (text && typeof ReportDialog !== 'undefined' && ReportDialog.notify) ReportDialog.notify(document, text, isError);
  }

  /** Forced mode (must change password): show the form without 取消, hide everything that would get 403. */
  function _applyPasswordChangeMode(status) {
    const forced = !!(status.loggedIn && status.mustChangePassword);
    const form = document.getElementById('change-password-form');
    const hint = document.getElementById('change-password-hint');
    const cancel = document.getElementById('cancel-change-password-btn');
    if (form && forced) form.hidden = false;
    if (form && !status.loggedIn) { form.hidden = true; form.reset(); }
    if (hint) hint.textContent = forced && typeof AccountAdmin !== 'undefined' ? AccountAdmin.FORCED_CHANGE_TEXT : '變更密碼後，其他裝置會被登出；這台維持登入。';
    if (cancel) cancel.hidden = forced;
    for (const id of ['sync-now-btn', 'show-change-password-btn']) {
      const el = document.getElementById(id);
      if (el) el.disabled = forced;
    }
    const mine = document.getElementById('my-reports');
    if (mine) mine.hidden = forced || !status.loggedIn;
  }

  function _clearTempPassword() {
    const box = document.getElementById('temp-password-box');
    const value = document.getElementById('temp-password-value');
    const user = document.getElementById('temp-password-user');
    if (value) value.textContent = '';
    if (user) user.textContent = '';
    if (box) box.hidden = true;
  }

  function _showTempPassword(username, temporaryPassword) {
    const box = document.getElementById('temp-password-box');
    const value = document.getElementById('temp-password-value');
    const user = document.getElementById('temp-password-user');
    if (!box || !value) return;
    if (user) user.textContent = username;
    value.textContent = temporaryPassword;
    box.hidden = false;
    if (typeof box.scrollIntoView === 'function') box.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
  }

  function _afterLogoutCleanup() {
    _clearTempPassword();
    for (const id of ['user-table-body', 'audit-list', 'my-report-list']) {
      const el = document.getElementById(id);
      if (el) el.textContent = '';
    }
    _refreshAccountPanel();
    _loadRegistrations();
    _loadReports();
    const loginForm = document.getElementById('login-form');
    const registerForm = document.getElementById('register-form');
    if (loginForm && registerForm) { loginForm.hidden = false; registerForm.hidden = true; }
  }

  async function _loadUsers() {
    const body = document.getElementById('user-table-body');
    const empty = document.getElementById('users-empty');
    if (!body || typeof AccountAdmin === 'undefined') return;
    if (!_isAdminReady()) { body.textContent = ''; return; }
    let users;
    try {
      users = await SyncClient.listUsers();
    } catch (error) {
      body.textContent = '';
      if (empty) { empty.hidden = false; empty.textContent = `無法載入帳號清單：${AccountAdmin.errorMessage(error)}`; }
      if (error.status === 401 || error.status === 403) _refreshAccountPanel();
      return;
    }
    body.textContent = '';
    if (empty) { empty.hidden = users.length > 0; empty.textContent = '目前沒有帳號。'; }
    const self = SyncClient.status().username;
    for (const user of users) body.appendChild(AccountAdmin.renderUserRow(document, user, self));
  }

  async function _loadAudit() {
    const box = document.getElementById('admin-audit');
    const list = document.getElementById('audit-list');
    const empty = document.getElementById('audit-empty');
    if (!box || !list || typeof AccountAdmin === 'undefined') return;
    if (!_isAdminReady()) { list.textContent = ''; return; }
    if (!box.open) return; // loaded lazily when the <details> is opened
    let entries;
    try {
      entries = await SyncClient.listAudit(100);
    } catch (error) {
      list.textContent = '';
      if (empty) { empty.hidden = false; empty.textContent = `無法載入審核紀錄：${AccountAdmin.errorMessage(error)}`; }
      return;
    }
    list.textContent = '';
    if (empty) { empty.hidden = entries.length > 0; empty.textContent = '目前沒有紀錄。'; }
    for (const entry of entries) list.appendChild(AccountAdmin.renderAuditItem(document, entry));
  }

  async function _loadMyReports() {
    const box = document.getElementById('my-reports');
    const list = document.getElementById('my-report-list');
    const empty = document.getElementById('my-reports-empty');
    if (!box || !list || typeof AccountAdmin === 'undefined') return;
    const status = SyncClient.status();
    if (!status.loggedIn || status.mustChangePassword) { list.textContent = ''; return; }
    if (!box.open) return; // loaded lazily when the <details> is opened
    let reports;
    try {
      reports = await SyncClient.listMyReports();
    } catch (error) {
      list.textContent = '';
      if (empty) { empty.hidden = false; empty.textContent = `無法載入我的回報：${AccountAdmin.errorMessage(error)}`; }
      if (error.status === 401) _refreshAccountPanel();
      return;
    }
    list.textContent = '';
    if (empty) { empty.hidden = reports.length > 0; empty.textContent = '你還沒有送出任何回報。'; }
    for (const report of reports) list.appendChild(AccountAdmin.renderMyReportItem(document, report));
  }

  function _loadAdminTools() {
    _loadUsers();
    _loadAudit();
    _loadMyReports();
  }

  async function _runUserAction(action, id, username) {
    if (action === 'reset-password') {
      const issued = await SyncClient.resetUserPassword(id);
      _showTempPassword(issued.username || username, issued.temporaryPassword);
      return;
    }
    if (action === 'disable') await SyncClient.disableUser(id);
    else if (action === 'enable') await SyncClient.enableUser(id);
    else if (action === 'unreject') await SyncClient.unrejectUser(id);
    else if (action === 'delete') await SyncClient.deleteRegistration(id);
    else throw new Error('unknown action ' + action);
  }

  function _bindAccountAdminTools() {
    if (typeof AccountAdmin === 'undefined') return;
    const bindOnce = (id, type, handler) => {
      const el = document.getElementById(id);
      if (!el || el.dataset.adminToolsBound) return;
      el.dataset.adminToolsBound = '1';
      el.addEventListener(type, handler);
    };
    bindOnce('show-change-password-btn', 'click', () => {
      const form = document.getElementById('change-password-form');
      if (!form) return;
      form.hidden = !form.hidden;
      if (!form.hidden) document.getElementById('current-password').focus({ preventScroll: true });
    });
    bindOnce('cancel-change-password-btn', 'click', () => {
      const form = document.getElementById('change-password-form');
      if (form && !SyncClient.status().mustChangePassword) { form.reset(); form.hidden = true; }
    });
    bindOnce('change-password-form', 'submit', async event => {
      event.preventDefault();
      const form = document.getElementById('change-password-form');
      const current = document.getElementById('current-password').value;
      const next = document.getElementById('new-password').value;
      const confirm = document.getElementById('new-password-confirm').value;
      const invalid = AccountAdmin.validatePasswordChange({ current, next, confirm });
      if (invalid) { _accountMessage(invalid, true); return; }
      const wasForced = SyncClient.status().mustChangePassword;
      const button = document.getElementById('change-password-btn');
      button.disabled = true;
      try {
        await SyncClient.changePassword(current, next);
        form.reset();
        form.hidden = true;
        if (wasForced) {
          await _afterLoginFlow();
        } else {
          _refreshAccountPanel();
          _accountMessage('密碼已更新；其他裝置已登出，這台維持登入。');
        }
      } catch (error) {
        _accountMessage(`變更密碼失敗：${AccountAdmin.errorMessage(error)}`, true);
        if (error.status === 401) _afterLogoutCleanup();
      } finally { button.disabled = false; }
    });
    bindOnce('logout-all-btn', 'click', async () => {
      if (!window.confirm('確定登出所有裝置？包含這台在內，所有已登入的裝置都需要重新登入。本機學習紀錄會保留。')) return;
      try {
        const result = await SyncClient.logoutAll();
        _accountMessage(`已登出所有裝置（共 ${result && result.revoked != null ? result.revoked : 0} 個登入階段）；本機學習紀錄保留。`);
      } catch (error) {
        _accountMessage(`已清除本機登入；伺服器端登出可能未完成：${AccountAdmin.errorMessage(error)}`, true);
      }
      _afterLogoutCleanup();
    });
    bindOnce('refresh-users-btn', 'click', () => { _loadUsers(); });
    bindOnce('refresh-audit-btn', 'click', () => { _loadAudit(); });
    bindOnce('refresh-my-reports-btn', 'click', () => { _loadMyReports(); });
    bindOnce('admin-audit', 'toggle', () => { _loadAudit(); });
    bindOnce('my-reports', 'toggle', () => { _loadMyReports(); });
    bindOnce('dismiss-temp-password-btn', 'click', _clearTempPassword);
    bindOnce('copy-temp-password-btn', 'click', async () => {
      const value = document.getElementById('temp-password-value');
      const text = value ? value.textContent : '';
      if (!text) return;
      try {
        await navigator.clipboard.writeText(text);
        _adminNotice('已複製臨時密碼。');
      } catch (error) {
        // Clipboard API unavailable (permissions / insecure origin): select the text so the admin can copy manually.
        const range = document.createRange();
        range.selectNodeContents(value);
        const selection = window.getSelection();
        selection.removeAllRanges();
        selection.addRange(range);
        _adminNotice('無法自動複製，已選取臨時密碼，請按 Ctrl+C。', true);
      }
    });
    bindOnce('user-table-body', 'click', async event => {
      const button = event.target.closest('button[data-user-action]');
      const body = document.getElementById('user-table-body');
      if (!button || !body.contains(button)) return;
      const action = button.dataset.userAction;
      const username = button.dataset.username || '';
      const question = AccountAdmin.confirmText(action, username);
      if (question && !window.confirm(question)) return;
      body.querySelectorAll('button').forEach(b => { b.disabled = true; });
      try {
        await _runUserAction(action, button.dataset.id, username);
        _adminNotice(AccountAdmin.actionDoneText(action, username));
      } catch (error) {
        _adminNotice(`操作失敗：${AccountAdmin.errorMessage(error)}`, true);
      }
      await _loadUsers();
      _loadRegistrations();
      _loadAudit();
    });
  }

  async function _afterLoginFlow() {
    if (SyncClient.status().mustChangePassword) {
      // Temporary password from an admin reset: nothing else works until the password is changed.
      _refreshAccountPanel();
      _accountMessage(typeof AccountAdmin !== 'undefined' ? AccountAdmin.FORCED_CHANGE_TEXT : '請先設定新密碼', true);
      const current = document.getElementById('current-password');
      if (current) current.focus({ preventScroll: true });
      return;
    }
    try {
      _accountMessage('登入成功，正在同步學習紀錄…');
      const result = await SyncClient.afterLogin();
      _accountMessage(`同步完成：上傳 ${result.uploaded.attempts} 筆作答，合併 ${result.merged.answers} 筆。`);
    } catch (error) {
      _accountMessage(`已登入，但同步失敗：${error.message}`, true);
    }
    _refreshAccountPanel();
    _loadRegistrations();
    _loadReports();
    _loadAdminTools();
    _renderRoute();
  }

  function _bindAccountPanel() {
    if (typeof SyncClient === 'undefined' || typeof AttemptOutbox === 'undefined') return;
    AttemptOutbox.configure({ transport: SyncClient.transport });
    AttemptOutbox.subscribe(_refreshAccountPanel);
    const loginForm = document.getElementById('login-form');
    const registerForm = document.getElementById('register-form');
    if (loginForm && !loginForm.dataset.vaultBound) {
      loginForm.dataset.vaultBound = '1';
      loginForm.addEventListener('submit', async event => {
        event.preventDefault();
        const button = document.getElementById('login-btn'); button.disabled = true;
        try {
          await SyncClient.login(document.getElementById('login-username').value, document.getElementById('login-password').value);
          loginForm.reset();
          await _afterLoginFlow();
        } catch (error) {
          _accountMessage(_loginErrorMessage(error), true);
        } finally { button.disabled = false; }
      });
      document.getElementById('show-register-btn').addEventListener('click', () => { loginForm.hidden = true; registerForm.hidden = false; _accountMessage(''); });
    }
    if (registerForm && !registerForm.dataset.vaultBound) {
      registerForm.dataset.vaultBound = '1';
      registerForm.addEventListener('submit', async event => {
        event.preventDefault();
        const button = document.getElementById('register-btn'); button.disabled = true;
        try {
          const result = await SyncClient.register(document.getElementById('register-username').value, document.getElementById('register-password').value, document.getElementById('register-display').value);
          registerForm.reset();
          if (result && result.token) {
            await _afterLoginFlow();
          } else {
            registerForm.hidden = true;
            loginForm.hidden = false;
            _accountMessage('已送出申請，待管理員審核；開通後即可用此帳號密碼登入。');
          }
        } catch (error) {
          const messages = {
            username_taken: '帳號已存在，請換一個帳號名稱',
            invalid_username: '帳號格式：3–32 字，英數開頭，可含 _ . -',
            invalid_password: '密碼需 8–128 字',
            rate_limited: '申請過於頻繁，請稍後再試',
            registration_queue_full: '目前待審核申請已滿，請稍後再試或聯絡管理員',
          };
          _accountMessage(messages[error.code] || error.message, true);
        } finally { button.disabled = false; }
      });
      document.getElementById('show-login-btn').addEventListener('click', () => { registerForm.hidden = true; loginForm.hidden = false; _accountMessage(''); });
    }
    const syncNow = document.getElementById('sync-now-btn');
    if (syncNow && !syncNow.dataset.vaultBound) {
      syncNow.dataset.vaultBound = '1';
      syncNow.addEventListener('click', async () => {
        syncNow.disabled = true;
        try {
          const pushed = await SyncClient.pushOutbox();
          const merged = await SyncClient.pullSnapshot();
          _accountMessage(`同步完成：送出 ${pushed.sent || 0} 筆，合併 ${merged.answers} 筆。`);
          _renderRoute();
        } catch (error) { _accountMessage(`同步失敗：${error.message}`, true); }
        finally { syncNow.disabled = false; _refreshAccountPanel(); }
      });
    }
    const logout = document.getElementById('logout-btn');
    if (logout && !logout.dataset.vaultBound) {
      logout.dataset.vaultBound = '1';
      logout.addEventListener('click', async () => { await SyncClient.logout(); _accountMessage('已登出；本機學習紀錄保留。'); _afterLogoutCleanup(); });
    }
    const refreshRegs = document.getElementById('refresh-registrations-btn');
    if (refreshRegs && !refreshRegs.dataset.vaultBound) {
      refreshRegs.dataset.vaultBound = '1';
      refreshRegs.addEventListener('click', () => { _loadRegistrations(); });
    }
    const regList = document.getElementById('registration-list');
    if (regList && !regList.dataset.vaultBound) {
      regList.dataset.vaultBound = '1';
      regList.addEventListener('click', async event => {
        const button = event.target.closest('button[data-reg-action]');
        if (!button || !regList.contains(button)) return;
        const action = button.dataset.regAction;
        const username = button.dataset.username || '';
        if (action === 'reject' && !window.confirm(`確定拒絕 ${username} 的申請？拒絕後此帳號無法登入。`)) return;
        regList.querySelectorAll('button').forEach(b => { b.disabled = true; });
        try {
          if (action === 'approve') await SyncClient.approveRegistration(button.dataset.id);
          else await SyncClient.rejectRegistration(button.dataset.id);
          _accountMessage(action === 'approve' ? `已核准 ${username}，對方現在可以登入。` : `已拒絕 ${username} 的申請。`);
        } catch (error) {
          _accountMessage(`${action === 'approve' ? '核准' : '拒絕'}失敗：${error.status === 404 ? '此申請已被處理或不存在' : error.message}`, true);
        }
        await _loadRegistrations();
        _loadUsers();
        _loadAudit();
      });
    }
    _bindAccountAdminTools();
    _refreshAccountPanel();
    _loadRegistrations();
    _loadAdminTools();
    AttemptOutbox.install(window);
  }

  function _download(value, filename) {
    const blob = new Blob([JSON.stringify(value, null, 2)], { type: 'application/json' });
    const link = document.createElement('a');
    link.href = URL.createObjectURL(blob); link.download = filename; link.click();
    setTimeout(() => URL.revokeObjectURL(link.href), 0);
  }

  /** @param actionsHtml optional trusted HTML rendered at the right of the view header */
  function _shell(title, body, actionsHtml) {
    const main = _main();
    if (!main) return null;
    const actions = actionsHtml ? `<div class="vault-view-actions">${actionsHtml}</div>` : '';
    main.innerHTML = `<section class="vault-view-section"><div class="vault-view-header"><h2>${_esc(title)}</h2>${actions}</div>${body}</section>`;
    return main.querySelector('.vault-view-section');
  }

  function _kickSync() {
    if (typeof AttemptOutbox !== 'undefined') AttemptOutbox.kick();
    _refreshAccountPanel();
  }

  function _recordAnswer(result) {
    if (typeof DataLoader !== 'undefined') {
      DataLoader.markSeen(result.id);
      if (result.scorable !== false) DataLoader.recordAnswer(result.id, result);
      _kickSync();
    }
  }

  async function _renderCard(params) {
    const drill = params.get('drill') === '1' && state.drillQueue ? state.drillQueue : null;
    if (!drill) state.drillQueue = null;
    let entries;
    if (drill) {
      const byId = new Map(_entries('question').map(e => [e.id, e]));
      entries = drill.ids.map(id => byId.get(id)).filter(Boolean);
    } else {
      entries = _questionEntries();
    }
    const qid = params.get('qid');
    if (qid) {
      // A merged duplicate's old id resolves to the card that absorbed it (repeatedAs).
      let found = entries.findIndex(item => item.id === qid);
      if (found < 0) found = entries.findIndex(item => Array.isArray(item.repeatedAs) && item.repeatedAs.includes(qid));
      if (found >= 0) state.cardIndex = found;
    }
    if (!entries.length) { _shell('卡片模式', '<div class="vault-empty">沒有符合條件的題目</div>'); return; }
    state.cardIndex = Math.max(0, Math.min(state.cardIndex, entries.length - 1));
    const entry = entries[state.cardIndex];
    const banner = drill ? `<div class="vault-drill-banner"><span>${_esc(drill.label)}（${entries.length} 題${drill.interleaved === false ? "，依考卷順序" : "，跨年交錯"}）</span><button class="btn btn-outline btn-sm" id="vault-drill-exit">結束練習</button></div>` : '';
    const section = _shell(drill ? '練習' : '卡片模式', `${banner}<div class="vault-card-toolbar"><button class="btn btn-outline" id="vault-card-prev">上一題</button><span>${state.cardIndex + 1} / ${entries.length}</span><button class="btn btn-outline" id="vault-card-next">下一題</button></div><div id="vault-card-slot"><div class="vault-loading">載入題目…</div></div>`);
    if (drill) section.querySelector('#vault-drill-exit').onclick = () => { state.drillQueue = null; state.cardIndex = 0; _navigate('#/card'); };
    section.querySelector('#vault-card-prev').disabled = state.cardIndex === 0;
    section.querySelector('#vault-card-next').disabled = state.cardIndex === entries.length - 1;
    section.querySelector('#vault-card-prev').onclick = () => { state.cardIndex--; _renderRoute(); };
    section.querySelector('#vault-card-next').onclick = () => { state.cardIndex++; _renderRoute(); };
    const token = ++state.routeToken;
    try {
      const note = await ContentStore.getQuestion(entry.id);
      if (token !== state.routeToken) return;
      if (!note) throw new Error('找不到 published question ' + entry.id);
      DataLoader.markSeen(entry.id);
      const slot = section.querySelector('#vault-card-slot'); slot.innerHTML = '<div class="vault-question-host"></div>';
      VaultQuestionView.bind(slot.firstElementChild, note, { mode: 'card', onAnswer: _recordAnswer });
    } catch (error) { section.querySelector('#vault-card-slot').innerHTML = `<div class="vault-error">${_esc(error.message || error)}</div>`; }
  }

  /* ── 列表分頁（mobile-layout-and-navigation）：每次 50 筆，捲到底或按「載入更多」再載入 ── */
  const PAGER_FALLBACK_SIZE = 50;

  function _pager(section, list, renderItem, emptyHtml) {
    const more = section.querySelector('[data-pager-more]');
    const sentinel = section.querySelector('[data-pager-sentinel]');
    const LS = typeof ListSearch !== 'undefined' ? ListSearch : null;
    const next = (total, shown) => (LS ? LS.nextShown(total, shown) : Math.min(total, shown + PAGER_FALLBACK_SIZE));
    let items = [];
    let shown = 0;
    let observer = null;
    const appendPage = () => {
      const target = next(items.length, shown);
      if (target > shown) {
        list.insertAdjacentHTML('beforeend', items.slice(shown, target).map(renderItem).join(''));
        shown = target;
      }
      if (more) more.hidden = shown >= items.length;
      // Re-observe so a sentinel that is still in view after appending fires again.
      if (observer && sentinel && shown < items.length) { observer.unobserve(sentinel); observer.observe(sentinel); }
    };
    if (sentinel && typeof window.IntersectionObserver === 'function') {
      observer = new IntersectionObserver(records => {
        if (!section.isConnected) { observer.disconnect(); return; }
        if (records.some(record => record.isIntersecting)) appendPage();
      }, { rootMargin: '600px 0px' });
      observer.observe(sentinel);
    }
    if (more) more.addEventListener('click', appendPage);
    return {
      /** Replace the items; keep at least `keep` items rendered (used when re-drawing in place). */
      reset(nextItems, keep) {
        items = nextItems || [];
        shown = 0;
        list.innerHTML = items.length ? '' : emptyHtml;
        do { appendPage(); } while (shown < Math.min(keep || 0, items.length));
      },
      get shown() { return shown; },
    };
  }

  const PAGER_FOOTER = '<div class="vault-list-more"><button type="button" class="btn btn-outline btn-block" data-pager-more hidden>載入更多</button></div><div class="vault-list-sentinel" data-pager-sentinel aria-hidden="true"></div>';

  /* ── 題目全文索引（indexes/question-text.json）：列表頁首次需要時才載入 ── */
  const listUi = { query: '', textIndex: null, textPromise: null, textFailed: false, haystacks: new Map() };

  async function _fetchPublicationJson(path) {
    const base = typeof ContentStore !== 'undefined' && typeof ContentStore.getPublicationBase === 'function' ? ContentStore.getPublicationBase() : 'dist/';
    let response = await fetch(base + path, { cache: 'no-cache' });
    if (!response.ok && response.status === 404 && base === 'dist/') response = await fetch(path, { cache: 'no-cache' });
    if (!response.ok) throw new Error(`無法載入 ${path}（${response.status}）`);
    return response.json();
  }

  function _loadQuestionText() {
    if (!listUi.textPromise) {
      listUi.textFailed = false;
      listUi.textPromise = _fetchPublicationJson('indexes/question-text.json').then(data => {
        const map = new Map();
        (Array.isArray(data && data.entries) ? data.entries : []).forEach(item => { if (item && item.id) map.set(item.id, item); });
        listUi.textIndex = map;
        listUi.haystacks = new Map();
        return map;
      }).catch(error => {
        console.warn('[VaultApp] question text index unavailable', error);
        listUi.textFailed = true;
        listUi.textPromise = null;
        return null;
      });
    }
    return listUi.textPromise;
  }

  function _questionHaystack(entry) {
    let hay = listUi.haystacks.get(entry.id);
    if (hay === undefined) {
      const text = listUi.textIndex ? listUi.textIndex.get(entry.id) : null;
      hay = ListSearch.buildHaystack(entry, text, (entry.conceptIds || []).map(_conceptLabel));
      listUi.haystacks.set(entry.id, hay);
    }
    return hay;
  }

  function _renderList() {
    const entries = _questionEntries();
    if (typeof ListSearch === 'undefined') { _shell('題目列表', '<div class="vault-error">list-search.js 未載入</div>'); return; }
    const section = _shell('題目列表', `<div class="vault-list-toolbar"><span id="vault-list-count" class="vault-list-count"></span><input id="vault-search" class="text-input" type="search" placeholder="搜尋題幹、選項、題號或概念" title="可用空白分隔多個關鍵字" aria-label="搜尋題目" autocomplete="off" enterkeyhint="search" value="${_esc(listUi.query)}" /></div><p class="vault-list-status" id="vault-list-status" role="status" hidden></p><div id="vault-question-list" class="vault-question-list"></div>${PAGER_FOOTER}`);
    const list = section.querySelector('#vault-question-list');
    const countEl = section.querySelector('#vault-list-count');
    const statusEl = section.querySelector('#vault-list-status');
    let terms = [];
    const itemHtml = entry => {
      const text = listUi.textIndex ? listUi.textIndex.get(entry.id) : null;
      const segments = text && terms.length ? ListSearch.snippet(text, terms) : null;
      const stem = segments ? ListSearch.segmentsToHtml(segments, _esc) : (text ? _esc(ListSearch.stemPreview(text.stem)) : '');
      const concepts = [...new Set((entry.conceptIds || []).map(_conceptLabel))].join(', ');
      return `<a class="vault-list-item" href="#/card?qid=${encodeURIComponent(entry.id)}"><span class="vault-list-meta"><strong>${_esc(entry.id)}</strong><span>${_esc(_subs(entry).join(', '))}</span><span>${_esc(_years(entry).join(' / '))}</span></span>${stem ? `<span class="vault-list-stem${segments ? ' is-snippet' : ''}">${stem}</span>` : ''}${concepts ? `<span class="vault-list-concepts">${_esc(concepts)}</span>` : ''}</a>`;
    };
    const pager = _pager(section, list, itemHtml, '<div class="vault-empty">沒有符合條件的題目</div>');
    const updateStatus = () => {
      const message = listUi.textIndex ? '' : (listUi.textFailed ? '全文索引載入失敗，目前只比對題號、次專科、年份與概念。' : '全文索引載入中…目前只比對題號、次專科、年份與概念。');
      statusEl.hidden = !message || (!terms.length && !listUi.textFailed);
      statusEl.textContent = message;
    };
    const draw = keep => {
      terms = ListSearch.tokenize(listUi.query);
      const visible = terms.length ? entries.filter(entry => ListSearch.matches(_questionHaystack(entry), terms)) : entries;
      countEl.textContent = terms.length ? `符合 ${visible.length} 題（共 ${entries.length} 題）` : `共 ${entries.length} 題`;
      pager.reset(visible, keep);
      updateStatus();
    };
    draw(0);
    if (!listUi.textIndex) {
      _loadQuestionText().then(() => { if (section.isConnected) draw(pager.shown); else updateStatus(); });
    }
    let timer = null;
    section.querySelector('#vault-search').addEventListener('input', event => {
      listUi.query = event.target.value;
      clearTimeout(timer);
      timer = setTimeout(() => { if (section.isConnected) draw(0); }, 150);
    });
  }

  function _renderConceptList() {
    const concepts = _entries('concept');
    const relations = new Map((_indexEntries('relations')).map(item => [item.conceptId, item.questionIds || []]));
    const CF = typeof ConceptFilter !== 'undefined' ? ConceptFilter : null;
    const pills = CF ? CF.buildPills(concepts) : [];
    const section = _shell('概念列表', `<div class="vault-list-toolbar vault-concept-toolbar"><span id="vault-concept-count"></span><input id="vault-concept-search" class="text-input" type="search" placeholder="搜尋概念名稱、別名或 id" aria-label="搜尋概念" autocomplete="off" value="${_esc(state.conceptQuery || '')}" /></div>${pills.length ? `<div class="pill-row vault-concept-pills" id="vault-concept-pills">${pills.map(p => `<button type="button" class="pill${(state.conceptSub || '') === p.key ? ' active' : ''}" data-concept-sub="${_esc(p.key)}">${_esc(p.label)} <small>${p.count}</small></button>`).join('')}</div>` : ''}<div class="vault-concept-grid" id="vault-concept-grid"></div>${PAGER_FOOTER}`);
    const grid = section.querySelector('#vault-concept-grid');
    const countEl = section.querySelector('#vault-concept-count');
    const pager = _pager(section, grid, entry => `<a class="vault-concept-item" href="#/concept/${encodeURIComponent(entry.id)}"><strong>${_esc(entry.name || entry.id)}</strong><span>${_esc(Array.isArray(entry.subspecialty) ? entry.subspecialty.join(', ') : entry.subspecialty || '')}</span><small>相關 ${relations.get(entry.id)?.length || 0} 題</small></a>`, '<div class="vault-empty">沒有符合條件的概念</div>');
    const draw = () => {
      const visible = CF ? CF.filterConcepts(concepts, { sub: state.conceptSub, query: state.conceptQuery }) : concepts;
      countEl.textContent = `共 ${visible.length} 個概念`;
      pager.reset(visible, 0);
    };
    section.querySelectorAll('[data-concept-sub]').forEach(button => button.addEventListener('click', () => {
      state.conceptSub = button.dataset.conceptSub || '';
      section.querySelectorAll('[data-concept-sub]').forEach(item => item.classList.toggle('active', (item.dataset.conceptSub || '') === state.conceptSub));
      draw();
    }));
    const search = section.querySelector('#vault-concept-search');
    search.addEventListener('input', () => { state.conceptQuery = search.value; draw(); });
    draw();
    return section;
  }

  function _indexEntries(name) {
    return state.indexes && state.indexes[name] && Array.isArray(state.indexes[name].entries) ? state.indexes[name].entries : [];
  }

  let _conceptLookupCache = null;
  /** lower-case concept id → {id, name, summary}; rebuilt when the indexes object changes. */
  function _conceptLookup() {
    const source = state.indexes && state.indexes.concepts;
    if (!_conceptLookupCache || _conceptLookupCache.source !== source) {
      const map = typeof ConceptDisplay !== 'undefined' ? ConceptDisplay.buildLookup(source) : new Map();
      _conceptLookupCache = { source, map };
    }
    return _conceptLookupCache.map;
  }

  function _conceptLabel(id) {
    const hit = _conceptLookup().get(String(id).toLowerCase());
    return hit ? hit.name : String(id);
  }

  async function _renderConcept(id) {
    const section = _shell('概念', '<div class="vault-loading">載入概念…</div>');
    const token = ++state.routeToken;
    try {
      const note = await ContentStore.getConcept(id);
      if (token !== state.routeToken) return;
      if (!note) throw new Error('找不到 published concept ' + id);
      const conceptId = note.record.id || id;
      const indexed = _conceptLookup().get(String(conceptId).toLowerCase());
      const title = (indexed && indexed.name) || (note.record.frontmatter && note.record.frontmatter.name) || conceptId;
      const relations = _indexEntries('relations').find(item => item.conceptId === id);
      const relatedIds = relations ? relations.questionIds : [];
      const drillButton = relatedIds.length >= 2 && window.RexScheduler ? `<button class="btn btn-outline btn-sm" id="vault-concept-drill">練這個概念的題（跨年交錯）</button>` : '';
      const reportButton = `<button type="button" class="btn btn-outline btn-sm vault-report-btn" data-report-kind="concept" data-report-target="${_esc(conceptId)}" data-report-sha="${_esc(note.record.sourceSha256 || '')}">回報錯誤</button>`;
      section.innerHTML = `<div class="vault-concept-header"><a href="#/concepts">← 概念列表</a><div class="vault-concept-title-row"><h1 class="vault-concept-title">${_esc(title)}</h1>${reportButton}</div><small class="vault-concept-slug">${_esc(conceptId)}</small></div><div class="vault-note-content" id="vault-concept-note"></div><div class="vault-related"><h3>相關題目（${relatedIds.length}）${drillButton}</h3>${relatedIds.length ? relatedIds.map(qid => `<a href="#/card?qid=${encodeURIComponent(qid)}">${_esc(qid)}</a>`).join('、') : '無'}</div>`;
      // The note body usually opens with `# <slug>`; the page h1 already carries the name.
      const body = typeof ConceptDisplay !== 'undefined' ? ConceptDisplay.stripLeadingTitle(note.raw, conceptId, title) : note.raw;
      NoteRenderer.renderTo(section.querySelector('#vault-concept-note'), body, { record: note.record });
      const drillBtn = section.querySelector('#vault-concept-drill');
      if (drillBtn) drillBtn.onclick = () => {
        const byId = new Map(_entries('question').map(e => [e.id, e]));
        const hits = relatedIds.map(qid => ({ id: qid, year: (byId.get(qid) && byId.get(qid).years || [0])[0] }));
        const S = window.RexScheduler;
        const dayKey = S.dueWindow.dayWindow(Date.now(), { dayStartHour: DataLoader.getSettings().dayStartHour }).dayKey;
        _startDrill(S.drill.pickInterleaved(hits, { n: 10, seed: S.drill.hashSeed(dayKey + ':' + id) }), `概念練習：${title}`);
      };
    } catch (error) { section.innerHTML = `<div class="vault-error">${_esc(error.message || error)}</div>`; }
  }

  async function _renderReview() {
    const section = _shell('今日複習', '<p id="vault-review-pacing" class="vault-pacing-banner" hidden></p><div id="vault-review-counts" class="vault-review-counts"></div><div id="vault-review-host"><div class="vault-loading">計算佇列…</div></div><p class="vault-review-hint">空白鍵揭曉，1–4 評分（重來／困難／良好／簡單），Enter 套用預設評分。</p>', '<a class="btn btn-outline btn-sm" href="#/stats" id="vault-review-stats-link">統計與弱點</a>');
    if (typeof ReviewView === 'undefined') { section.querySelector('#vault-review-host').innerHTML = '<div class="vault-error">review-view.js 未載入</div>'; return; }
    const pacing = _pacing();
    const pacingText = _pacingMessage(pacing);
    const pacingEl = section.querySelector('#vault-review-pacing');
    if (pacingEl && pacingText) { pacingEl.hidden = false; pacingEl.textContent = pacingText; pacingEl.classList.toggle('is-expired', pacing.status === 'expired'); }
    await ReviewView.mount(section, {
      store: DataLoader,
      entries: _questionEntries({ scorableOnly: true }),
      getQuestion: id => ContentStore.getQuestion(id),
      questionView: VaultQuestionView,
      afterRate: _kickSync,
      newPerDayOverride: pacing && pacing.status === 'active' ? pacing.perDay : undefined,
    });
  }

  /* ── 考試日期 → 每日新卡（exam-insights-and-pacing）：自動模式生效時覆蓋手動 newPerDay，手動值保留 ── */
  function _pacing() {
    const S = window.RexScheduler;
    if (!state.indexes || !S || !S.examPacing || !S.dueWindow || !S.queueMix || typeof DataLoader === 'undefined') return null;
    const progress = DataLoader.getProgress();
    const now = Date.now();
    const window_ = S.dueWindow.dayWindow(now, { dayStartHour: progress.settings.dayStartHour });
    return S.examPacing.computePacing({
      settings: progress.settings,
      now,
      unlearned: S.examPacing.countUnlearned(_entries('question'), progress.cards),
      introducedToday: S.queueMix.introducedToday(progress.reviewLogs || [], window_),
    });
  }

  function _pacingMessage(pacing) {
    if (!pacing) return '';
    if (pacing.status === 'no-date') return '已開啟自動調整，但尚未設定考試日期，暫用手動每日新卡上限';
    return window.RexScheduler.examPacing.label(pacing);
  }

  function _refreshPacingUi() {
    if (typeof DataLoader === 'undefined') return;
    const settings = DataLoader.getSettings();
    const pacing = _pacing();
    const active = !!pacing && pacing.status === 'active';
    const manual = document.getElementById('setting-new-per-day');
    const dateInput = document.getElementById('setting-exam-date');
    const autoInput = document.getElementById('setting-auto-new');
    if (manual) {
      if (document.activeElement !== manual) manual.value = settings.newPerDay;
      manual.readOnly = active;
      manual.classList.toggle('is-overridden', active);
      manual.title = active ? '自動模式中，手動值暫不使用' : '';
    }
    if (dateInput && document.activeElement !== dateInput) dateInput.value = settings.examDate || '';
    if (autoInput) autoInput.checked = settings.autoNewPerDay === true;
    const note = document.getElementById('setting-new-per-day-note');
    if (note) { note.hidden = !active; note.textContent = active ? `自動模式中：每日新卡以 ${pacing.perDay} 張為準，手動上限 ${settings.newPerDay} 張保留、關閉自動或考試日期已過時恢復使用。` : ''; }
    const status = document.getElementById('setting-pacing-status');
    if (status) {
      const text = _pacingMessage(pacing);
      status.hidden = !text;
      status.textContent = text;
      status.classList.toggle('is-expired', !!pacing && pacing.status === 'expired');
    }
  }

  function _conceptNames() {
    const names = {};
    _entries('concept').forEach(entry => { names[entry.id] = entry.name || entry.id; });
    return names;
  }

  /** Start a temporary card-mode queue (weakness drill / concept drill). */
  function _startDrill(ids, label, options) {
    if (!ids || !ids.length) return;
    state.drillQueue = { ids: ids.slice(), label: label || '練習', interleaved: !(options && options.interleaved === false) };
    state.cardIndex = 0;
    _navigate('#/card?drill=1');
  }

  function _renderStats() {
    const section = _shell('統計與弱點', '<div id="vault-stats-host"><div class="vault-loading">計算中…</div></div>');
    if (typeof AnalyticsView === 'undefined' || !window.RexScheduler) { section.querySelector('#vault-stats-host').innerHTML = '<div class="vault-error">analytics-view.js 未載入</div>'; return; }
    const entries = _entries('question');
    const progress = DataLoader.getProgress();
    const model = AnalyticsView.buildModel({ entries, progress, conceptNames: _conceptNames() });
    const host = section.querySelector('#vault-stats-host');
    host.innerHTML = AnalyticsView.render(model);
    const byId = new Map(entries.map(e => [e.id, e]));
    host.querySelectorAll('[data-drill-group]').forEach(button => {
      button.addEventListener('click', () => {
        const group = model.groups[Number(button.dataset.drillGroup)];
        if (!group) return;
        _startDrill(AnalyticsView.drillForGroup(group, byId, Date.now(), progress.settings), `弱點練習：${group.label}`);
      });
    });
  }

  function _bindSchedulerSettings() {
    const fields = { newPerDay: 'setting-new-per-day', dayStartHour: 'setting-day-start', examSecondsPerQuestion: 'setting-exam-seconds' };
    const settings = DataLoader.getSettings();
    Object.keys(fields).forEach(key => {
      const input = document.getElementById(fields[key]);
      if (!input || input.dataset.vaultBound) return;
      input.dataset.vaultBound = '1';
      input.value = settings[key];
      input.addEventListener('change', () => {
        if (input.readOnly) return;
        const next = DataLoader.setSettings({ [key]: Number(input.value) });
        input.value = next[key];
        _kickSync();
        _refreshPacingUi();
        if (_route().path === 'review') _renderRoute();
      });
    });
    const onPacingChange = partial => {
      DataLoader.setSettings(partial);
      _kickSync();
      _refreshPacingUi();
      if (_route().path === 'review') _renderRoute();
    };
    const dateInput = document.getElementById('setting-exam-date');
    if (dateInput && !dateInput.dataset.vaultBound) {
      dateInput.dataset.vaultBound = '1';
      dateInput.addEventListener('change', () => onPacingChange({ examDate: dateInput.value || '' }));
    }
    const clearDate = document.getElementById('setting-exam-date-clear');
    if (clearDate && !clearDate.dataset.vaultBound) {
      clearDate.dataset.vaultBound = '1';
      clearDate.addEventListener('click', () => { if (dateInput) dateInput.value = ''; onPacingChange({ examDate: '' }); });
    }
    const autoInput = document.getElementById('setting-auto-new');
    if (autoInput && !autoInput.dataset.vaultBound) {
      autoInput.dataset.vaultBound = '1';
      autoInput.addEventListener('change', () => onPacingChange({ autoNewPerDay: autoInput.checked === true }));
    }
    _refreshPacingUi();
  }

  /* ── 模擬考：組卷條件 → session（持久化於 rex_progress.activeExam）→ 結果 ── */
  const EXAM_STATUS_LABELS = { unseen: '未做過', wrong: '最近答錯', correct: '答對過', bookmarked: '已收藏' };
  const examUi = { filters: { status: [], years: [], subspecialties: [], concepts: [], count: 20, tutor: false, timed: true } };

  function _readExamForm(section) {
    const checked = selector => [...section.querySelectorAll(selector)].filter(el => el.checked).map(el => el.value);
    return {
      status: checked('[data-exam-status]'),
      years: checked('[data-exam-year]').map(Number),
      subspecialties: checked('[data-exam-sub]'),
      concepts: (examUi.conceptSel || []).slice(),
      count: Number(section.querySelector('#vault-exam-count').value),
      tutor: section.querySelector('#vault-exam-tutor').checked === true,
      timed: section.querySelector('#vault-exam-timed').checked !== false,
    };
  }

  /** 概念自動完成（exam-insights-and-pacing）：chip 多選，選取結果存在 examUi.conceptSel。 */
  function _bindConceptAutocomplete(section, onChange) {
    const X = window.RexScheduler && window.RexScheduler.examInsights;
    const input = section.querySelector('#vault-exam-concepts');
    const list = section.querySelector('#vault-exam-concept-list');
    const chips = section.querySelector('#vault-exam-concept-chips');
    if (!X || !input || !list || !chips) return;
    const concepts = _entries('concept');
    const names = _conceptNames();
    let suggestions = [];
    let active = -1;
    const label = id => names[id] || id;
    const drawChips = () => {
      chips.innerHTML = examUi.conceptSel.map(id => `<span class="concept-chip" data-id="${_esc(id)}">${_esc(label(id))}${label(id) !== id ? ` <small>${_esc(id)}</small>` : ''}<button type="button" class="concept-chip-remove" data-remove-concept="${_esc(id)}" aria-label="移除 ${_esc(label(id))}">×</button></span>`).join('');
    };
    const close = () => {
      list.hidden = true; list.innerHTML = ''; suggestions = []; active = -1;
      input.setAttribute('aria-expanded', 'false'); input.removeAttribute('aria-activedescendant');
    };
    const drawList = () => {
      if (!suggestions.length) {
        if (!input.value.trim()) { close(); return; }
        list.hidden = false;
        list.innerHTML = '<li class="concept-ac-empty" role="presentation">找不到符合的概念</li>';
        input.setAttribute('aria-expanded', 'true');
        return;
      }
      list.hidden = false;
      input.setAttribute('aria-expanded', 'true');
      list.innerHTML = suggestions.map((item, i) => `<li role="option" id="concept-ac-opt-${i}" class="concept-ac-option${i === active ? ' active' : ''}" aria-selected="${i === active}" data-concept-id="${_esc(item.id)}"><strong>${_esc(item.name)}</strong><small>${_esc(item.id)}</small></li>`).join('');
      if (active >= 0) input.setAttribute('aria-activedescendant', `concept-ac-opt-${active}`); else input.removeAttribute('aria-activedescendant');
    };
    const search = () => {
      suggestions = X.suggestConcepts(concepts, input.value, { exclude: examUi.conceptSel, limit: 8 });
      active = suggestions.length ? 0 : -1;
      drawList();
    };
    const choose = id => {
      if (!id || examUi.conceptSel.includes(id)) return;
      examUi.conceptSel.push(id);
      input.value = '';
      close();
      drawChips();
      onChange();
      input.focus();
    };
    const remove = id => {
      examUi.conceptSel = examUi.conceptSel.filter(item => item !== id);
      drawChips();
      onChange();
    };
    input.addEventListener('input', search);
    input.addEventListener('focus', () => { if (input.value.trim()) search(); });
    input.addEventListener('blur', () => setTimeout(close, 150));
    input.addEventListener('keydown', event => {
      if (event.key === 'ArrowDown' || event.key === 'ArrowUp') {
        event.preventDefault();
        if (!suggestions.length) { search(); return; }
        active = (active + (event.key === 'ArrowDown' ? 1 : -1) + suggestions.length) % suggestions.length;
        drawList();
      } else if (event.key === 'Enter') {
        event.preventDefault(); // never submit the exam form from the concept box
        if (active >= 0 && suggestions[active]) choose(suggestions[active].id);
      } else if (event.key === 'Escape') {
        close();
      } else if (event.key === 'Backspace' && !input.value && examUi.conceptSel.length) {
        remove(examUi.conceptSel[examUi.conceptSel.length - 1]);
      }
    });
    list.addEventListener('mousedown', event => {
      const option = event.target.closest('[data-concept-id]');
      if (!option) return;
      event.preventDefault();
      choose(option.dataset.conceptId);
    });
    chips.addEventListener('click', event => {
      const button = event.target.closest('[data-remove-concept]');
      if (button) remove(button.dataset.removeConcept);
    });
    drawChips();
  }

  function _renderExamSetup() {
    if (typeof ExamSession === 'undefined' || !window.RexScheduler) { _shell('模擬考', '<div class="vault-error">exam-session.js 未載入</div>'); return; }
    const entries = _entries('question');
    const progress = DataLoader.getProgress();
    const active = DataLoader.getActiveExam();
    const years = [...new Set(entries.flatMap(_years))].sort();
    const subs = [...new Set(entries.flatMap(_subs))].sort();
    const f = examUi.filters;
    const pill = (attr, value, label, on) => `<label class="pill-check"><input type="checkbox" ${attr}="1" value="${_esc(value)}" ${on ? 'checked' : ''}/> ${_esc(label)}</label>`;
    const resumeHtml = active && active.entryIds.length
      ? `<div class="vault-exam-resume"><span>有一場未完成的模擬考（${Object.keys(active.answers).length} / ${active.entryIds.length} 題已作答）</span><button class="btn btn-primary btn-sm" id="vault-exam-resume">繼續</button><button class="btn btn-outline btn-sm" id="vault-exam-discard">放棄</button></div>`
      : '';
    const section = _shell('模擬考', `${resumeHtml}<form class="vault-exam-setup" id="vault-exam-form">
      <fieldset><legend>狀態（可複選，彼此為「或」；不選＝不限）</legend><div class="pill-row">${Object.keys(EXAM_STATUS_LABELS).map(s => pill('data-exam-status', s, EXAM_STATUS_LABELS[s], f.status.includes(s))).join('')}</div></fieldset>
      <fieldset><legend>年份（不選＝全部）</legend><div class="pill-row">${years.map(y => pill('data-exam-year', y, y, f.years.includes(Number(y)))).join('')}</div></fieldset>
      <fieldset><legend>次專科（不選＝全部）</legend><div class="pill-row">${subs.map(s => pill('data-exam-sub', s, s, f.subspecialties.includes(s))).join('')}</div></fieldset>
      <div class="vault-exam-concepts"><label for="vault-exam-concepts">概念（選填，輸入名稱、別名或 id 片段搜尋，可多選）</label>
        <div class="concept-ac" id="vault-exam-concept-ac"><div class="concept-ac-chips" id="vault-exam-concept-chips"></div>
        <input id="vault-exam-concepts" class="text-input concept-ac-input" autocomplete="off" role="combobox" aria-autocomplete="list" aria-expanded="false" aria-controls="vault-exam-concept-list" placeholder="例：abscess、ABPA" />
        <ul class="concept-ac-list" id="vault-exam-concept-list" role="listbox" hidden></ul></div></div>
      <div class="vault-exam-row"><label>題數（1–100）<input id="vault-exam-count" class="text-input" type="number" min="1" max="100" value="${f.count}" /></label>
      <label class="toggle-inline"><input type="checkbox" id="vault-exam-tutor" ${f.tutor ? 'checked' : ''}/> tutor 模式（作答即揭曉）</label>
      <label class="toggle-inline"><input type="checkbox" id="vault-exam-timed" ${f.timed ? 'checked' : ''}/> 計時（每題 ${progress.settings.examSecondsPerQuestion || 0} 秒，可在設定調整）</label></div>
      <p class="vault-exam-pool" id="vault-exam-pool"></p>
      <button type="submit" id="vault-exam-start" class="btn btn-primary">開始模擬考</button>
    </form>`);
    examUi.conceptSel = f.concepts.slice();
    const poolEl = section.querySelector('#vault-exam-pool');
    const refresh = () => {
      examUi.filters = _readExamForm(section);
      const n = ExamSession.poolSize(entries, progress, examUi.filters);
      poolEl.textContent = `符合條件 ${n} 題${n ? `，將抽 ${Math.min(n, Math.max(1, Math.min(100, examUi.filters.count || 20)))} 題` : ''}`;
      section.querySelector('#vault-exam-start').disabled = n === 0;
    };
    section.querySelector('#vault-exam-form').addEventListener('change', refresh);
    section.querySelector('#vault-exam-form').addEventListener('input', refresh);
    _bindConceptAutocomplete(section, refresh);
    refresh();
    section.querySelector('#vault-exam-form').addEventListener('submit', event => {
      event.preventDefault();
      const session = ExamSession.start({ entries, progress, filters: examUi.filters, now: Date.now(), secondsPerQuestion: progress.settings.examSecondsPerQuestion });
      if (!session.entryIds.length) return;
      DataLoader.setActiveExam(session);
      state.examNotes = {};
      _navigate('#/exam/active');
    });
    if (active && active.entryIds.length) {
      section.querySelector('#vault-exam-resume').onclick = () => _navigate('#/exam/active');
      section.querySelector('#vault-exam-discard').onclick = () => { DataLoader.setActiveExam(null); _renderRoute(); };
    }
  }

  function _examCountdownLabel(seconds) {
    return `${Math.floor(seconds / 60)}:${String(seconds % 60).padStart(2, '0')}`;
  }

  async function _renderExamActive() {
    if (state.examTimer) { clearInterval(state.examTimer); state.examTimer = null; }
    const session = DataLoader.getActiveExam();
    if (!session || !session.entryIds.length) { _navigate('#/exam'); return; }
    const removed = ExamSession.pruneMissing(session, _entries('question').map(e => e.id));
    if (removed.length) { state.examRemoved = (state.examRemoved || []).concat(removed); DataLoader.setActiveExam(session); }
    if (ExamSession.isFinished(session)) { _finishExam(session); return; }
    if (session.index !== ExamSession.resumeIndex(session) && session.answers[ExamSession.currentId(session)] !== undefined) {
      session.index = ExamSession.resumeIndex(session);
      DataLoader.setActiveExam(session);
    }
    const qid = ExamSession.currentId(session);
    const total = session.entryIds.length;
    const timed = session.secondsPerQuestion > 0;
    const section = _shell('模擬考進行', `<div class="vault-card-toolbar"><span>第 ${session.index + 1} / ${total} 題${session.filters.tutor ? '（tutor）' : ''}</span>${timed ? `<span class="vault-exam-clock" id="vault-exam-clock">${_examCountdownLabel(session.secondsPerQuestion)}</span>` : ''}<button class="btn btn-outline" id="vault-exam-end">交卷</button></div><div id="vault-exam-slot"><div class="vault-loading">載入題目…</div></div><button class="btn btn-primary" id="vault-exam-next">${session.index === total - 1 ? '交卷' : '下一題'}</button>`);
    const goNext = () => { ExamSession.advance(session); DataLoader.setActiveExam(session); _renderRoute(); };
    section.querySelector('#vault-exam-end').onclick = () => { session.index = total; DataLoader.setActiveExam(session); _finishExam(session); };
    section.querySelector('#vault-exam-next').onclick = goNext;
    const token = ++state.routeToken;
    try {
      const note = await ContentStore.getQuestion(qid);
      if (token !== state.routeToken) return;
      state.examNotes = state.examNotes || {};
      state.examNotes[qid] = note;
      const slot = section.querySelector('#vault-exam-slot'); slot.innerHTML = '<div class="vault-question-host"></div>';
      DataLoader.markSeen(qid);
      const existing = session.answers[qid];
      const bound = VaultQuestionView.bind(slot.firstElementChild, note, { mode: session.filters.tutor ? 'card' : 'exam', onAnswer: result => { ExamSession.answer(session, qid, result.chosen, result.elapsedMs); DataLoader.setActiveExam(session); } });
      if (existing && existing !== ExamSession.EXPIRED) { bound.state.selected = existing; if (session.filters.tutor) bound.state.revealed = true; bound.render(); }
      if (timed) {
        let remaining = session.secondsPerQuestion;
        const clock = section.querySelector('#vault-exam-clock');
        state.examTimer = setInterval(() => {
          if (!section.isConnected) { clearInterval(state.examTimer); state.examTimer = null; return; }
          remaining -= 1;
          if (clock) clock.textContent = _examCountdownLabel(Math.max(0, remaining));
          if (remaining <= 0) {
            clearInterval(state.examTimer); state.examTimer = null;
            if (!session.answers[qid]) ExamSession.expire(session, qid); else ExamSession.advance(session);
            DataLoader.setActiveExam(session);
            _renderRoute();
          }
        }, 1000);
      }
    } catch (error) { section.querySelector('#vault-exam-slot').innerHTML = `<div class="vault-error">${_esc(error.message || error)}</div>`; }
  }

  async function _finishExam(sessionArg) {
    const session = sessionArg || DataLoader.getActiveExam();
    if (!session) { _navigate('#/exam'); return; }
    if (state.examTimer) { clearInterval(state.examTimer); state.examTimer = null; }
    const section = _shell('模擬考結果', '<div class="vault-loading">計分中…</div>');
    const notes = await Promise.all(session.entryIds.map(id => (state.examNotes && state.examNotes[id]) ? Promise.resolve(state.examNotes[id]) : ContentStore.getQuestion(id).catch(() => null)));
    const records = notes.filter(Boolean).map(note => note.record);
    const answers = ExamSession.scoringAnswers(session);
    const score = VaultQuestionView.scoreAnswers(records, answers);
    const sourceSha256ByQuestion = {};
    const wrongIds = [];
    const submittedAt = Date.now();
    records.forEach(record => {
      sourceSha256ByQuestion[record.id] = record.sourceSha256 || null;
      const chosen = answers[record.id];
      if (!chosen || !VaultQuestionView.isScorable(record.sr)) return;
      const correct = VaultQuestionView.isCorrect(record.sr, chosen);
      if (!correct) wrongIds.push(record.id);
      DataLoader.recordAnswer(record.id, { chosen, correct, scorable: true, source: 'exam', elapsedMs: session.elapsed[record.id], sourceSha256: record.sourceSha256, clientTs: submittedAt });
    });
    if (records.length) { DataLoader.addExamRecord(Object.assign({}, score, { wrongIds, sourceSha256ByQuestion, seed: session.seed, filters: session.filters })); _kickSync(); }
    DataLoader.setActiveExam(null);
    const expired = ExamSession.expiredIds(session);
    const removed = state.examRemoved || [];
    state.examRemoved = [];
    const insights = _examInsights(session, notes, answers, expired);
    if (!insights) {
      section.innerHTML = `<div class="vault-exam-result"><h3>${score.correct} / ${score.total}（${score.pct}%）</h3><p>答錯 ${score.wrong} 題，未作答 ${score.skipped} 題${expired.length ? `（其中 ${expired.length} 題逾時）` : ''}。</p>${wrongIds.length ? `<p>答錯：${wrongIds.map(id => `<a href="#/card?qid=${encodeURIComponent(id)}">${_esc(id)}</a>`).join('、')}</p>` : ''}${removed.length ? `<p class="muted">已跳過不存在的題目：${removed.map(_esc).join('、')}</p>` : ''}<p class="muted">seed ${session.seed}</p><button class="btn btn-primary" id="vault-exam-retry">再考一次</button></div>`;
      section.querySelector('#vault-exam-retry').onclick = () => _navigate('#/exam');
      return;
    }
    section.innerHTML = _examResultHtml(insights, { expiredCount: expired.length, removed, seed: session.seed });
    section.querySelector('#vault-exam-retry').onclick = () => _navigate('#/exam');
    const drillBtn = section.querySelector('#vault-exam-drill-missed');
    if (drillBtn) drillBtn.onclick = () => _startDrill(insights.missed.map(item => item.id), '錯題練習：本次模擬考', { interleaved: false });
    const noteById = new Map(notes.filter(Boolean).map(note => [note.record.id, note]));
    section.querySelectorAll('details[data-missed-qid]').forEach(details => {
      details.addEventListener('toggle', () => {
        const body = details.querySelector('.exam-missed-body');
        if (!details.open || !body || body.dataset.rendered) return;
        body.dataset.rendered = '1';
        const note = noteById.get(details.dataset.missedQid);
        const missed = insights.missed.find(item => item.id === details.dataset.missedQid);
        const link = `<a class="btn btn-outline btn-sm" href="#/card?qid=${encodeURIComponent(details.dataset.missedQid)}">在卡片模式開啟</a>`;
        // Static revealed render (no bind): reviewing never records a new attempt.
        body.innerHTML = note ? `${VaultQuestionView.renderHtml(note, { selected: (missed && missed.chosen) || '', revealed: true, confidence: null }, { mode: 'card' })}<div class="exam-missed-actions">${link}</div>` : `<div class="exam-missed-actions">${link}</div>`;
      });
    });
  }

  /** Build summarizeExam items from loaded notes + index entries (exam order). */
  function _examInsights(session, notes, answers, expiredIds) {
    const X = window.RexScheduler && window.RexScheduler.examInsights;
    if (!X) return null;
    const byId = new Map(_entries('question').map(entry => [entry.id, entry]));
    const expiredSet = new Set(expiredIds || []);
    const items = [];
    session.entryIds.forEach((id, i) => {
      const note = notes[i];
      if (!note || !note.record) return;
      const sr = note.record.sr;
      const entry = byId.get(id) || {};
      const scorable = !!sr && VaultQuestionView.isScorable(sr);
      const chosen = answers[id] || null;
      items.push({
        id,
        subspecialties: _subs(entry),
        conceptIds: Array.isArray(entry.conceptIds) ? entry.conceptIds : ((sr && sr.conceptIds) || []),
        scorable,
        chosen,
        correct: scorable && !!chosen && VaultQuestionView.isCorrect(sr, chosen),
        expired: expiredSet.has(id),
      });
    });
    return X.summarizeExam({ items, conceptNames: _conceptNames() });
  }

  function _examResultHtml(insights, meta) {
    const s = insights.score;
    const table = (head, rows) => `<table class="exam-insight-table"><thead><tr>${head.map(h => `<th>${h}</th>`).join('')}</tr></thead><tbody>${rows.join('')}</tbody></table>`;
    const bar = pct => `<span class="exam-insight-bar" aria-hidden="true"><span style="width:${Math.max(0, Math.min(100, pct))}%"></span></span>`;
    const subRows = insights.bySubspecialty.map(row => `<tr><td>${_esc(row.label)}</td><td class="num">${row.total}</td><td class="num">${row.correct}</td><td class="num">${row.pct}%${bar(row.pct)}</td></tr>`);
    const conceptRows = insights.byConcept.map(row => `<tr><td><a href="#/concept/${encodeURIComponent(row.id)}">${_esc(row.name)}</a></td><td class="num">${row.total}</td><td class="num">${row.correct}</td><td class="num">${row.pct}%${bar(row.pct)}</td></tr>`);
    const missedItems = insights.missed.map(item => {
      const chosen = Array.isArray(item.chosen) ? item.chosen.join(',') : (item.chosen || '');
      const status = item.kind === 'wrong' ? `作答 ${_esc(chosen)}` : (item.expired ? '逾時未答' : '未作答');
      return `<details class="exam-missed-item" data-missed-qid="${_esc(item.id)}"><summary><strong>${_esc(item.id)}</strong><span class="exam-missed-status ${item.kind}">${status}</span></summary><div class="exam-missed-body"></div></details>`;
    });
    const summaryLine = `答錯 ${s.wrong} 題，未作答 ${s.skipped} 題${meta.expiredCount ? `（其中 ${meta.expiredCount} 題逾時）` : ''}${s.unscored ? `；另有 ${s.unscored} 題答案待覆核，不計分` : ''}。`;
    return `<div class="vault-exam-result">
      <div class="exam-result-score"><h3>${s.correct} / ${s.total}（${s.pct}%）</h3><p>${summaryLine}</p>
      ${insights.missed.length ? `<button class="btn btn-primary" id="vault-exam-drill-missed">錯題一鍵練習（${insights.missed.length} 題）</button>` : (s.total ? '<p class="exam-result-perfect">全部答對！</p>' : '')}</div>
      ${subRows.length ? `<section class="exam-insight-block"><h4>次專科正確率</h4><p class="muted">多次專科的題目在每個次專科各計一次；不計分題不列入。</p>${table(['次專科', '題數', '答對', '正確率'], subRows)}</section>` : ''}
      ${conceptRows.length ? `<section class="exam-insight-block"><h4>最需加強的概念</h4><p class="muted">僅列本次出現 ≥2 題的概念，依正確率由低到高，最多 10 個。</p>${table(['概念', '題數', '答對', '正確率'], conceptRows)}</section>` : ''}
      ${missedItems.length ? `<section class="exam-insight-block"><h4>錯題回顧（${missedItems.length}）</h4><p class="muted">點開查看你的作答、正解與詳解。</p><div class="exam-missed-list">${missedItems.join('')}</div></section>` : ''}
      ${meta.removed.length ? `<p class="muted">已跳過不存在的題目：${meta.removed.map(_esc).join('、')}</p>` : ''}
      <p class="muted">seed ${meta.seed}</p><button class="btn btn-outline" id="vault-exam-retry">再考一次</button></div>`;
  }

  async function _renderRoute() {
    if (!state.indexes) return;
    const current = _route();
    _setActiveNav(current.path);
    _refreshPacingUi();
    const filterBar = document.getElementById('filter-bar');
    if (filterBar) filterBar.hidden = !['card', 'list', 'review'].includes(current.path);
    if (filterBar && filterBar.hidden) _setFilterSheetOpen(false);
    _updateFilterSummary();
    if (current.path === 'card') return _renderCard(current.params);
    if (current.path === 'list') return _renderList();
    if (current.path === 'review') return _renderReview();
    if (current.path === 'stats') return _renderStats();
    if (current.path === 'exam') return _renderExamSetup();
    if (current.path === 'exam/active') return _renderExamActive();
    if (current.path === 'concepts') return _renderConceptList();
    if (current.path.startsWith('concept/')) return _renderConcept(current.id);
    return _navigate('#/card');
  }

  /** 合併重複題後，把舊題號（repeatedAs）的作答／收藏／排程進度轉到保留題號。 */
  function _applyQuestionAliases() {
    if (typeof DataLoader === 'undefined' || typeof DataLoader.setQuestionAliases !== 'function') return;
    const aliases = {};
    for (const entry of _entries('question')) {
      const others = Array.isArray(entry.repeatedAs) ? entry.repeatedAs : [];
      for (const old of others) if (old && old !== entry.id) aliases[String(old)] = entry.id;
    }
    const result = DataLoader.setQuestionAliases(aliases);
    if (result && result.rewritten) _kickSync();
  }

  async function init() {
    _bindSettingsPanel();
    _bindFilterSheet();
    _bindAccountPanel();
    _bindReporting();
    _bindSchedulerSettings();
    document.querySelectorAll('.nav-tab, .bottom-tab').forEach(button => {
      if (button.dataset.vaultBound) return;
      button.dataset.vaultBound = '1';
      if (button.dataset.route === '#/settings') button.addEventListener('click', () => _setSettingsOpen(!_isSettingsOpen()));
      else if (button.dataset.route) button.addEventListener('click', () => { _setSettingsOpen(false); _navigate(button.dataset.route); });
    });
    try {
      state.indexes = await ContentStore.loadIndexes();
      _applyQuestionAliases();
      if (typeof NoteRenderer !== 'undefined' && typeof NoteRenderer.setLinkIndexes === 'function') NoteRenderer.setLinkIndexes(state.indexes);
      if (typeof VaultQuestionView.setConceptIndex === 'function') VaultQuestionView.setConceptIndex(state.indexes.concepts);
      _populateFilters();
      await _renderRoute();
    } catch (error) {
      const main = _main();
      if (main) main.innerHTML = `<div class="vault-error">無法載入 vault-native publication：${_esc(error.message || error)}</div>`;
    }
  }

  window.addEventListener('hashchange', _renderRoute);
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
  return { init };
})();
