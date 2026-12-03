/* =====================================================
   report-dialog.js — 「回報錯誤」按鈕、表單與管理員回報清單項目
   (change error-reports-and-concept-names)
   Any element with data-report-kind / data-report-target (/ data-report-sha) opens the form.
   All user-supplied text is inserted with textContent, never as HTML.
   ===================================================== */

const ReportDialog = (function () {
  'use strict';

  const CATEGORIES = [
    { value: 'answer', label: '答案錯誤' },
    { value: 'explanation', label: '詳解錯誤' },
    { value: 'image', label: '圖片錯誤' },
    { value: 'layout', label: '題目排版' },
    { value: 'other', label: '其他' },
  ];
  const STATUS_LABELS = { open: '未處理', resolved: '已處理', dismissed: '不處理' };
  const KINDS = ['question', 'concept'];
  const MESSAGE_MAX = 1000;
  const PAGE_URL_MAX = 500;
  const SUCCESS_TEXT = '已收到回報，感謝協助';
  const LOGIN_TEXT = '請先登入後回報';

  function categoryLabel(value) {
    const hit = CATEGORIES.find(item => item.value === value);
    return hit ? hit.label : String(value || '');
  }

  function statusLabel(value) {
    return STATUS_LABELS[value] || String(value || '');
  }

  function _length(text) {
    return [...String(text)].length;
  }

  /** Normalize form input into the POST /reports body. */
  function buildPayload(input) {
    const source = input || {};
    const payload = {
      kind: String(source.kind || ''),
      targetId: String(source.targetId || '').trim(),
      category: String(source.category || ''),
      message: String(source.message == null ? '' : source.message).trim(),
    };
    const href = typeof source.pageUrl === 'string' ? source.pageUrl : '';
    if (/^https?:\/\//i.test(href)) payload.pageUrl = href.slice(0, PAGE_URL_MAX);
    const sha = typeof source.sourceSha256 === 'string' ? source.sourceSha256.trim().toLowerCase() : '';
    if (/^[0-9a-f]{64}$/.test(sha)) payload.sourceSha256 = sha;
    return payload;
  }

  /** Client-side validation; returns a Traditional Chinese message or null. */
  function validate(payload) {
    if (!payload || !KINDS.includes(payload.kind) || !payload.targetId) return '缺少題號或概念 id，無法回報';
    if (!CATEGORIES.some(item => item.value === payload.category)) return '請選擇錯誤類型';
    if (!payload.message) return '請填寫說明';
    if (_length(payload.message) > MESSAGE_MAX) return `說明不可超過 ${MESSAGE_MAX} 字`;
    return null;
  }

  /** Map an ApiError from SyncClient to a user-facing message. */
  function errorMessage(error) {
    const code = error && error.code;
    const status = error && error.status;
    if (code === 'rate_limited') return '回報過於頻繁，請稍候一分鐘再試';
    if (code === 'too_many_open_reports') return '你尚有許多回報等待處理，請待管理員處理後再送出';
    if (status === 401) return '登入已失效，請重新登入後回報';
    if (status === 0 || code === 'network') return '無法連線到伺服器，請稍後再試';
    if (status === 404) return '回報服務尚未啟用，請稍後再試';
    if (status === 400) return '回報內容格式有誤，請檢查後再送出';
    return `回報失敗：${(error && error.message) || '未知錯誤'}`;
  }

  function targetHref(report) {
    const id = encodeURIComponent(String(report && report.targetId || ''));
    return report && report.kind === 'concept' ? `#/concept/${id}` : `#/card?qid=${id}`;
  }

  function formatTime(ts) {
    const d = new Date(Number(ts));
    if (!Number.isFinite(d.getTime())) return '—';
    const pad = n => String(n).padStart(2, '0');
    return `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())} ${pad(d.getHours())}:${pad(d.getMinutes())}`;
  }

  function _el(doc, tag, className, text) {
    const node = doc.createElement(tag);
    if (className) node.className = className;
    if (text != null) node.textContent = String(text);
    return node;
  }

  /** One administrator list item (DOM nodes only; user text via textContent). */
  function renderReportItem(doc, report) {
    const item = _el(doc, 'li', `report-item report-status-${report.status === 'open' ? 'open' : 'closed'}`);
    item.dataset.reportId = String(report.id);
    const head = _el(doc, 'div', 'report-item-head');
    const link = _el(doc, 'a', 'report-target', `${report.kind === 'concept' ? '概念' : '題目'} ${report.targetId}`);
    link.setAttribute('href', targetHref(report));
    link.setAttribute('target', '_blank');
    link.setAttribute('rel', 'noopener');
    head.appendChild(link);
    head.appendChild(_el(doc, 'span', 'report-category', categoryLabel(report.category)));
    if (report.status !== 'open') head.appendChild(_el(doc, 'span', 'report-status', statusLabel(report.status)));
    item.appendChild(head);
    item.appendChild(_el(doc, 'p', 'report-message', report.message));
    const reporter = report.reporter ? (report.reporter.username || `#${report.reporter.id}`) : '（帳號已移除）';
    item.appendChild(_el(doc, 'div', 'report-meta', `回報者 ${reporter}・${formatTime(report.createdAt)}`));
    if (report.adminNote) item.appendChild(_el(doc, 'p', 'report-admin-note', `管理員備註：${report.adminNote}`));
    if (report.status === 'open') {
      // change account-admin-tools: optional triage note, sent with resolve / dismiss and shown to the reporter.
      const note = _el(doc, 'input', 'text-input report-note-input');
      note.type = 'text';
      note.maxLength = 500;
      note.setAttribute('placeholder', '處理備註（選填，回報者看得到）');
      note.setAttribute('aria-label', '處理備註');
      note.dataset.noteFor = String(report.id);
      item.appendChild(note);
      const actions = _el(doc, 'div', 'report-actions');
      for (const [action, label, cls] of [['resolve', '標記已處理', 'btn btn-primary btn-sm'], ['dismiss', '不處理', 'btn btn-outline btn-sm']]) {
        const button = _el(doc, 'button', cls, label);
        button.type = 'button';
        button.dataset.reportAction = action;
        button.dataset.id = String(report.id);
        actions.appendChild(button);
      }
      item.appendChild(actions);
    }
    return item;
  }

  /* ── toast ── */
  function notify(doc, text, isError) {
    const host = doc && doc.getElementById && doc.getElementById('toast-container');
    if (!host) return null;
    const toast = _el(doc, 'div', `toast${isError ? ' toast-error' : ' toast-success'}`, text);
    toast.setAttribute('role', 'status');
    host.appendChild(toast);
    setTimeout(() => { if (toast.parentNode) toast.parentNode.removeChild(toast); }, 3500);
    return toast;
  }

  /* ── dialog ── */
  let _open = null;

  function close() {
    if (!_open) return;
    const { backdrop, onKey, doc } = _open;
    doc.removeEventListener('keydown', onKey);
    if (backdrop.parentNode) backdrop.parentNode.removeChild(backdrop);
    _open = null;
  }

  function open(doc, target, deps) {
    close();
    const options = deps || {};
    const backdrop = _el(doc, 'div', 'report-dialog-backdrop');
    const form = _el(doc, 'form', 'report-dialog');
    form.setAttribute('role', 'dialog');
    form.setAttribute('aria-modal', 'true');
    form.setAttribute('aria-labelledby', 'report-dialog-title');
    form.noValidate = true;
    const title = _el(doc, 'h3', 'report-dialog-title', '回報錯誤');
    title.id = 'report-dialog-title';
    form.appendChild(title);
    form.appendChild(_el(doc, 'p', 'report-dialog-target', `${target.kind === 'concept' ? '概念' : '題目'}：${target.targetId}`));

    const categoryLabelEl = _el(doc, 'label', 'report-dialog-field', '錯誤類型');
    const select = _el(doc, 'select', 'select-input');
    select.name = 'category';
    CATEGORIES.forEach(item => {
      const option = _el(doc, 'option', '', item.label);
      option.value = item.value;
      select.appendChild(option);
    });
    select.value = target.kind === 'concept' ? 'explanation' : 'answer';
    categoryLabelEl.appendChild(select);
    form.appendChild(categoryLabelEl);

    const messageLabel = _el(doc, 'label', 'report-dialog-field', `說明（必填，上限 ${MESSAGE_MAX} 字）`);
    const textarea = _el(doc, 'textarea', 'text-input report-dialog-message');
    textarea.name = 'message';
    textarea.rows = 5;
    textarea.maxLength = MESSAGE_MAX;
    textarea.setAttribute('placeholder', '請描述錯誤所在與建議修正，例如「選項 C 才正確，依據 …」');
    messageLabel.appendChild(textarea);
    form.appendChild(messageLabel);
    const counter = _el(doc, 'div', 'report-dialog-count', `0 / ${MESSAGE_MAX}`);
    form.appendChild(counter);
    const errorEl = _el(doc, 'p', 'report-dialog-error');
    errorEl.setAttribute('role', 'alert');
    errorEl.hidden = true;
    form.appendChild(errorEl);

    const actions = _el(doc, 'div', 'report-dialog-actions');
    const cancel = _el(doc, 'button', 'btn btn-outline', '取消');
    cancel.type = 'button';
    const submit = _el(doc, 'button', 'btn btn-primary', '送出回報');
    submit.type = 'submit';
    actions.appendChild(cancel);
    actions.appendChild(submit);
    form.appendChild(actions);
    backdrop.appendChild(form);

    const showError = text => { errorEl.hidden = !text; errorEl.textContent = text || ''; };
    textarea.addEventListener('input', () => { counter.textContent = `${_length(textarea.value)} / ${MESSAGE_MAX}`; });
    cancel.addEventListener('click', close);
    backdrop.addEventListener('click', event => { if (event.target === backdrop) close(); });
    const onKey = event => { if (event.key === 'Escape') close(); };
    doc.addEventListener('keydown', onKey);
    form.addEventListener('submit', async event => {
      event.preventDefault();
      const payload = buildPayload({
        kind: target.kind,
        targetId: target.targetId,
        category: select.value,
        message: textarea.value,
        pageUrl: target.pageUrl,
        sourceSha256: target.sourceSha256,
      });
      const invalid = validate(payload);
      if (invalid) { showError(invalid); return; }
      showError('');
      submit.disabled = true;
      submit.textContent = '送出中…';
      try {
        await options.client.submitReport(payload);
        close();
        notify(doc, SUCCESS_TEXT);
        if (typeof options.onSubmitted === 'function') options.onSubmitted(payload);
      } catch (error) {
        if (error && error.status === 401 && typeof options.onLoginRequired === 'function') {
          // Session expired: SyncClient already cleared it; send the user to the account section.
          close();
          notify(doc, errorMessage(error), true);
          options.onLoginRequired();
          return;
        }
        showError(errorMessage(error));
      } finally {
        submit.disabled = false;
        submit.textContent = '送出回報';
      }
    });
    (doc.body || doc.documentElement).appendChild(backdrop);
    _open = { backdrop, onKey, doc };
    if (typeof textarea.focus === 'function') textarea.focus();
    return { backdrop, form, select, textarea, submit, errorEl };
  }

  /** Read the report target from a clicked element's data attributes. */
  function targetFromElement(element, locationHref) {
    const data = element && element.dataset ? element.dataset : {};
    const article = element && typeof element.closest === 'function' ? element.closest('[data-source-sha256]') : null;
    return {
      kind: data.reportKind || '',
      targetId: data.reportTarget || '',
      sourceSha256: data.reportSha || (article && article.dataset ? article.dataset.sourceSha256 : '') || '',
      pageUrl: locationHref || '',
    };
  }

  /**
   * Delegate clicks on [data-report-kind] buttons.
   * deps: { client, isLoggedIn(), onLoginRequired(), getLocation() }
   */
  function install(doc, deps) {
    if (!doc || doc.__reportDialogInstalled) return;
    doc.__reportDialogInstalled = true;
    doc.addEventListener('click', event => {
      const button = event.target && typeof event.target.closest === 'function' ? event.target.closest('[data-report-kind]') : null;
      if (!button) return;
      event.preventDefault();
      if (!deps.isLoggedIn()) {
        notify(doc, LOGIN_TEXT, true);
        if (typeof deps.onLoginRequired === 'function') deps.onLoginRequired();
        return;
      }
      const href = typeof deps.getLocation === 'function' ? deps.getLocation() : '';
      open(doc, targetFromElement(button, href), deps);
    });
  }

  return {
    CATEGORIES, MESSAGE_MAX, SUCCESS_TEXT, LOGIN_TEXT,
    categoryLabel, statusLabel, buildPayload, validate, errorMessage, targetHref, formatTime,
    renderReportItem, targetFromElement, notify, open, close, install,
  };
})();
