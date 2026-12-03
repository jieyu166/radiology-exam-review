/* =====================================================
   account-admin.js — 帳號自助與管理員工具的純函式與 DOM 產生器
   (change account-admin-tools)
   Labels, allowed actions per account row, password-form validation, error messages,
   and DOM builders for the account table, audit log and 「我的回報」 list.
   All user-supplied text is inserted with textContent, never as HTML.
   ===================================================== */

const AccountAdmin = (function () {
  'use strict';

  const PASSWORD_MIN = 8;
  const PASSWORD_MAX = 128;
  const NOTE_MAX = 500;
  const STATUS_LABELS = { pending: '審核中', active: '啟用', rejected: '已拒絕' };
  const AUDIT_ACTION_LABELS = {
    approve: '核准申請',
    reject: '拒絕申請',
    unreject: '解除拒絕',
    delete_registration: '刪除申請',
    disable: '停用帳號',
    enable: '啟用帳號',
    reset_password: '重設密碼',
    resolve_report: '回報標記已處理',
    dismiss_report: '回報不處理',
  };
  const REPORT_STATUS_LABELS = { open: '未處理', resolved: '已處理', dismissed: '不處理' };
  const FORCED_CHANGE_TEXT = '管理員已重設你的密碼，請先設定新密碼';

  function formatTime(ts) {
    if (ts == null || ts === '') return '—';
    const d = new Date(Number(ts));
    if (!Number.isFinite(d.getTime())) return '—';
    const pad = n => String(n).padStart(2, '0');
    return `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())} ${pad(d.getHours())}:${pad(d.getMinutes())}`;
  }

  /** Human label for an account row: status, plus 已停用 / 需改密碼 qualifiers. */
  function userStatusLabel(user) {
    const u = user || {};
    let label = STATUS_LABELS[u.status] || String(u.status || '');
    if (u.status === 'active' && u.disabledAt) label = '已停用';
    if (u.mustChangePassword) label += '・需改密碼';
    return label;
  }

  /**
   * Buttons allowed on an account row. The administrator's own row has none.
   * active: 停用 or 啟用, plus 重設密碼; pending: 刪除申請; rejected: 解除拒絕 + 刪除申請.
   */
  function userActions(user, selfUsername) {
    const u = user || {};
    if (!u.username || (selfUsername && u.username === selfUsername)) return [];
    if (u.status === 'active') {
      return [
        u.disabledAt
          ? { action: 'enable', label: '啟用', cls: 'btn btn-outline btn-sm' }
          : { action: 'disable', label: '停用', cls: 'btn btn-outline btn-sm' },
        { action: 'reset-password', label: '重設密碼', cls: 'btn btn-outline btn-sm' },
      ];
    }
    if (u.status === 'rejected') {
      return [
        { action: 'unreject', label: '解除拒絕', cls: 'btn btn-outline btn-sm' },
        { action: 'delete', label: '刪除申請', cls: 'btn btn-danger btn-sm' },
      ];
    }
    if (u.status === 'pending') return [{ action: 'delete', label: '刪除申請', cls: 'btn btn-danger btn-sm' }];
    return [];
  }

  /** Confirmation prompt for destructive actions; null when no confirmation is needed. */
  function confirmText(action, username) {
    const name = String(username || '');
    if (action === 'disable') return `確定停用 ${name}？該帳號所有裝置會立即登出且無法登入，直到重新啟用。`;
    if (action === 'reset-password') return `確定重設 ${name} 的密碼？會產生一次性臨時密碼，該帳號所有裝置立即登出，登入後須改密碼。`;
    if (action === 'delete') return `確定刪除 ${name} 的申請？刪除後無法復原，帳號名稱會釋出可重新申請。`;
    return null;
  }

  function actionDoneText(action, username) {
    const name = String(username || '');
    const map = {
      disable: `已停用 ${name}。`,
      enable: `已重新啟用 ${name}。`,
      unreject: `已解除拒絕，${name} 回到待審核清單。`,
      delete: `已刪除 ${name} 的申請，帳號名稱已釋出。`,
      'reset-password': `已重設 ${name} 的密碼，請把臨時密碼私下交給本人。`,
    };
    return map[action] || '已完成。';
  }

  function _length(text) {
    return [...String(text == null ? '' : text)].length;
  }

  /** Client-side checks for the change-password form; returns a Traditional Chinese message or null. */
  function validatePasswordChange(input) {
    const v = input || {};
    const current = typeof v.current === 'string' ? v.current : '';
    const next = typeof v.next === 'string' ? v.next : '';
    const confirm = typeof v.confirm === 'string' ? v.confirm : '';
    if (!current) return '請輸入目前密碼（臨時密碼也算）';
    if (_length(next) < PASSWORD_MIN || _length(next) > PASSWORD_MAX) return `新密碼需 ${PASSWORD_MIN}–${PASSWORD_MAX} 字`;
    if (next !== confirm) return '兩次輸入的新密碼不一致';
    if (next === current) return '新密碼不可與目前密碼相同';
    return null;
  }

  /** Trimmed admin note or '' ; returns {note, error}. */
  function normalizeNote(raw) {
    const note = String(raw == null ? '' : raw).trim();
    if (_length(note) > NOTE_MAX) return { note, error: `備註不可超過 ${NOTE_MAX} 字` };
    return { note, error: null };
  }

  /** Map an ApiError from SyncClient to a user-facing message. */
  function errorMessage(error) {
    const code = error && error.code;
    const status = error && error.status;
    const messages = {
      current_password_incorrect: '目前密碼不正確',
      password_unchanged: '新密碼不可與目前密碼相同',
      invalid_password: `新密碼需 ${PASSWORD_MIN}–${PASSWORD_MAX} 字`,
      rate_limited: '嘗試過於頻繁，請一分鐘後再試',
      password_change_required: '請先變更密碼後再使用其他功能',
      cannot_reset_self: '不能在這裡重設自己的密碼，請使用「變更密碼」',
      cannot_disable_self: '不能停用自己的帳號',
      user_not_found: '帳號不存在或已被處理，請重新整理',
      invalid_state: '帳號狀態已改變，請重新整理後再試',
      user_not_deletable: '只能刪除從未啟用、且沒有任何學習資料的申請',
      registration_not_found: '此申請已被處理或不存在',
      report_not_found: '此回報已被處理或不存在',
      invalid_note: `備註不可超過 ${NOTE_MAX} 字`,
      invalid_limit: '查詢筆數無效',
    };
    if (code && messages[code]) return messages[code];
    if (status === 0 || code === 'network') return '無法連線到伺服器，請稍後再試';
    if (status === 401) return '登入已失效，請重新登入';
    if (status === 403) return '沒有權限執行此操作';
    if (status === 404) return '伺服器尚未支援此功能';
    return (error && error.message) || '未知錯誤';
  }

  function auditTargetText(entry) {
    const e = entry || {};
    if (e.targetType === 'report') {
      const label = String(e.targetLabel || '');
      const sep = label.indexOf(':');
      const kind = sep > 0 ? label.slice(0, sep) : '';
      const target = sep > 0 ? label.slice(sep + 1) : label;
      const kindLabel = kind === 'concept' ? '概念 ' : kind === 'question' ? '題目 ' : '';
      return `回報 #${e.targetId}（${kindLabel}${target}）`;
    }
    return String(e.targetLabel || (e.targetId != null ? `#${e.targetId}` : ''));
  }

  /* ── DOM builders ── */
  function _el(doc, tag, className, text) {
    const el = doc.createElement(tag);
    if (className) el.className = className;
    if (text != null) el.textContent = String(text);
    return el;
  }

  /** One <tr> of the account table: 帳號、狀態、建立時間、最後登入、操作. */
  function renderUserRow(doc, user, selfUsername) {
    const u = user || {};
    const row = _el(doc, 'tr', `user-row user-status-${u.status === 'active' && u.disabledAt ? 'disabled' : String(u.status || 'unknown')}`);
    row.dataset.userId = String(u.id);
    const nameCell = _el(doc, 'td', 'user-name');
    nameCell.appendChild(_el(doc, 'strong', null, u.username || ''));
    if (u.displayName && u.displayName !== u.username) nameCell.appendChild(_el(doc, 'span', 'user-display', `（${u.displayName}）`));
    if (u.role === 'admin') nameCell.appendChild(_el(doc, 'span', 'user-badge', '管理者'));
    if (selfUsername && u.username === selfUsername) nameCell.appendChild(_el(doc, 'span', 'user-badge', '你'));
    row.appendChild(nameCell);
    row.appendChild(_el(doc, 'td', 'user-status', userStatusLabel(u)));
    row.appendChild(_el(doc, 'td', 'user-time', formatTime(u.createdAt)));
    row.appendChild(_el(doc, 'td', 'user-time', u.lastLoginAt ? formatTime(u.lastLoginAt) : '—'));
    const actions = _el(doc, 'td', 'user-actions');
    for (const item of userActions(u, selfUsername)) {
      const button = _el(doc, 'button', item.cls, item.label);
      button.type = 'button';
      button.dataset.userAction = item.action;
      button.dataset.id = String(u.id);
      button.dataset.username = String(u.username || '');
      actions.appendChild(button);
    }
    row.appendChild(actions);
    return row;
  }

  /** One <li> of the audit log: time, actor, action, target, note. */
  function renderAuditItem(doc, entry) {
    const e = entry || {};
    const item = _el(doc, 'li', 'audit-item');
    const head = _el(doc, 'div', 'audit-head');
    head.appendChild(_el(doc, 'span', 'audit-time', formatTime(e.createdAt)));
    head.appendChild(_el(doc, 'strong', 'audit-action', AUDIT_ACTION_LABELS[e.action] || String(e.action || '')));
    head.appendChild(_el(doc, 'span', 'audit-target', auditTargetText(e)));
    head.appendChild(_el(doc, 'span', 'audit-actor', `by ${(e.actor && e.actor.username) || '（帳號已移除）'}`));
    item.appendChild(head);
    if (e.note) item.appendChild(_el(doc, 'p', 'audit-note', `備註：${e.note}`));
    return item;
  }

  function _categoryLabel(value) {
    if (typeof ReportDialog !== 'undefined' && ReportDialog.categoryLabel) return ReportDialog.categoryLabel(value);
    return String(value || '');
  }

  function _targetHref(report) {
    if (typeof ReportDialog !== 'undefined' && ReportDialog.targetHref) return ReportDialog.targetHref(report);
    const id = encodeURIComponent(String(report && report.targetId || ''));
    return report && report.kind === 'concept' ? `#/concept/${id}` : `#/card?qid=${id}`;
  }

  /** One <li> of 「我的回報」: kind + target link, category, status, admin note, time. */
  function renderMyReportItem(doc, report) {
    const r = report || {};
    const item = _el(doc, 'li', `report-item my-report report-status-${r.status === 'open' ? 'open' : 'closed'}`);
    const head = _el(doc, 'div', 'report-item-head');
    const link = _el(doc, 'a', 'report-target', `${r.kind === 'concept' ? '概念' : '題目'} ${r.targetId || ''}`);
    link.setAttribute('href', _targetHref(r));
    head.appendChild(link);
    head.appendChild(_el(doc, 'span', 'report-category', _categoryLabel(r.category)));
    head.appendChild(_el(doc, 'span', `report-status my-report-status-${String(r.status || '')}`, REPORT_STATUS_LABELS[r.status] || String(r.status || '')));
    item.appendChild(head);
    if (r.message) item.appendChild(_el(doc, 'p', 'report-message', r.message));
    if (r.adminNote) item.appendChild(_el(doc, 'p', 'report-admin-note', `管理員備註：${r.adminNote}`));
    const meta = r.resolvedAt ? `回報於 ${formatTime(r.createdAt)}・處理於 ${formatTime(r.resolvedAt)}` : `回報於 ${formatTime(r.createdAt)}`;
    item.appendChild(_el(doc, 'div', 'report-meta', meta));
    return item;
  }

  return {
    PASSWORD_MIN, PASSWORD_MAX, NOTE_MAX, STATUS_LABELS, AUDIT_ACTION_LABELS, REPORT_STATUS_LABELS, FORCED_CHANGE_TEXT,
    formatTime, userStatusLabel, userActions, confirmText, actionDoneText, validatePasswordChange, normalizeNote, errorMessage, auditTargetText,
    renderUserRow, renderAuditItem, renderMyReportItem,
  };
})();
