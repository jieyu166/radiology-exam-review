// Account self-service / administrator helpers (change account-admin-tools).
// Runs AccountAdmin against a minimal fake DOM: innerHTML is forbidden so any HTML injection path fails loudly.
const fs = require('fs');
const vm = require('vm');

function assert(condition, message) {
  if (!condition) throw new Error(message);
}

class FakeElement {
  constructor(tag, doc) {
    this.tagName = tag.toUpperCase();
    this.ownerDocument = doc;
    this.children = [];
    this.parentNode = null;
    this.dataset = {};
    this.attributes = {};
    this.className = '';
    this._text = '';
  }
  set innerHTML(value) { throw new Error('innerHTML must not be used: ' + value); }
  get innerHTML() { throw new Error('innerHTML must not be read'); }
  set textContent(value) { this._text = String(value); this.children = []; }
  get textContent() { return this._text + this.children.map(child => child.textContent).join(''); }
  appendChild(child) { child.parentNode = this; this.children.push(child); return child; }
  setAttribute(name, value) { this.attributes[name] = String(value); }
  getAttribute(name) { return Object.prototype.hasOwnProperty.call(this.attributes, name) ? this.attributes[name] : null; }
  all() { return [this].concat(...this.children.map(child => child.all())); }
}

class FakeDocument {
  createElement(tag) { return new FakeElement(tag, this); }
}

const context = { console, setTimeout };
vm.createContext(context);
vm.runInContext(
  fs.readFileSync('js/report-dialog.js', 'utf8') + '\nglobalThis.ReportDialog = ReportDialog;\n'
  + fs.readFileSync('js/account-admin.js', 'utf8') + '\nglobalThis.AccountAdmin = AccountAdmin;',
  context,
);
const AA = context.AccountAdmin;
const doc = new FakeDocument();
const evil = '<img src=x onerror=alert(1)>';

// labels
assert(AA.userStatusLabel({ status: 'active' }) === '啟用', 'active label');
assert(AA.userStatusLabel({ status: 'active', disabledAt: 5 }) === '已停用', 'disabled label');
assert(AA.userStatusLabel({ status: 'pending' }) === '審核中', 'pending label');
assert(AA.userStatusLabel({ status: 'rejected' }) === '已拒絕', 'rejected label');
assert(AA.userStatusLabel({ status: 'active', mustChangePassword: true }) === '啟用・需改密碼', 'must-change qualifier');
assert(AA.formatTime(null) === '—' && AA.formatTime('x') === '—', 'missing time');
assert(/^\d{4}-\d{2}-\d{2} \d{2}:\d{2}$/.test(AA.formatTime(Date.UTC(2026, 11, 4, 1, 2))), 'time format');
assert(Object.keys(AA.AUDIT_ACTION_LABELS).length === 9, 'nine audit actions labelled');

// allowed actions per row
const acts = user => AA.userActions(user, 'boss').map(a => a.action).join(',');
assert(acts({ username: 'boss', status: 'active' }) === '', 'own row has no actions');
assert(acts({ username: 'r2', status: 'active' }) === 'disable,reset-password', 'active row');
assert(acts({ username: 'r2', status: 'active', disabledAt: 9 }) === 'enable,reset-password', 'disabled row');
assert(acts({ username: 'p', status: 'pending' }) === 'delete', 'pending row');
assert(acts({ username: 'x', status: 'rejected' }) === 'unreject,delete', 'rejected row');
assert(acts({ username: 'x', status: 'weird' }) === '', 'unknown status has no actions');
assert(AA.confirmText('delete', 'typo.name').includes('無法復原'), 'delete needs confirmation');
assert(AA.confirmText('reset-password', 'r2').includes('臨時密碼'), 'reset needs confirmation');
assert(AA.confirmText('disable', 'r2') && AA.confirmText('enable', 'r2') === null && AA.confirmText('unreject', 'r2') === null, 'only destructive actions confirm');
assert(AA.actionDoneText('delete', 'typo.name').includes('釋出'), 'done text');

// password form validation
const v = (current, next, confirm) => AA.validatePasswordChange({ current, next, confirm });
assert(v('', 'abcdefgh', 'abcdefgh').includes('目前密碼'), 'current required');
assert(v('old pass 1', 'short', 'short').includes('8–128'), 'min length');
assert(v('old pass 1', 'x'.repeat(129), 'x'.repeat(129)).includes('8–128'), 'max length');
assert(v('old pass 1', 'new pass 12', 'new pass 13').includes('不一致'), 'confirmation mismatch');
assert(v('same pass 1', 'same pass 1', 'same pass 1').includes('不可與目前密碼相同'), 'unchanged');
assert(v('ABCD-EFGH-JKLM-NPQR', 'new pass 12', 'new pass 12') === null, 'valid change');
assert(v('old pass 1', '密碼密碼密碼密碼', '密碼密碼密碼密碼') === null, '8 CJK characters accepted');

// notes
assert(AA.normalizeNote('  hi  ').note === 'hi' && AA.normalizeNote('  ').note === '', 'note trimmed');
assert(AA.normalizeNote('字'.repeat(501)).error.includes('500'), 'note max');

// error messages
assert(AA.errorMessage({ status: 400, code: 'current_password_incorrect' }) === '目前密碼不正確', 'wrong current');
assert(AA.errorMessage({ status: 409, code: 'user_not_deletable' }).includes('沒有任何學習資料'), 'not deletable');
assert(AA.errorMessage({ status: 403, code: 'password_change_required' }).includes('變更密碼'), 'change required');
assert(AA.errorMessage({ status: 404, code: 'not_found' }).includes('尚未支援'), 'old backend');
assert(AA.errorMessage({ status: 0, code: 'network' }).includes('無法連線'), 'network');
assert(AA.errorMessage({ status: 429, code: 'rate_limited' }).includes('頻繁'), 'rate limited');

// account table row: text only, actions carry id + username
const row = AA.renderUserRow(doc, { id: 4, username: 'r2.wang', displayName: evil, role: 'member', status: 'active', createdAt: 1, lastLoginAt: null, mustChangePassword: true }, 'boss');
const rowNodes = row.all();
assert(row.tagName === 'TR' && rowNodes.filter(n => n.tagName === 'TD').length === 5, 'five cells');
assert(!rowNodes.some(n => n.tagName === 'IMG'), 'display name is text');
assert(rowNodes.some(n => n.className === 'user-display' && n.textContent === `（${evil}）`), 'display name shown literally');
assert(rowNodes.some(n => n.className === 'user-status' && n.textContent === '啟用・需改密碼'), 'status cell');
assert(rowNodes.filter(n => n.className === 'user-time')[1].textContent === '—', 'never logged in');
const rowButtons = rowNodes.filter(n => n.tagName === 'BUTTON');
assert(rowButtons.map(b => `${b.dataset.userAction}:${b.dataset.id}:${b.dataset.username}:${b.textContent}`).join('|') === 'disable:4:r2.wang:停用|reset-password:4:r2.wang:重設密碼', 'row buttons');
assert(rowButtons.every(b => b.type === 'button'), 'buttons do not submit forms');
const selfRow = AA.renderUserRow(doc, { id: 1, username: 'boss', role: 'admin', status: 'active', createdAt: 1, lastLoginAt: 2 }, 'boss');
assert(!selfRow.all().some(n => n.tagName === 'BUTTON'), 'own row has no buttons');
assert(selfRow.all().filter(n => n.className === 'user-badge').map(n => n.textContent).join(',') === '管理者,你', 'badges');

// audit item
const audit = AA.renderAuditItem(doc, { id: 1, actor: { id: 1, username: 'boss' }, action: 'dismiss_report', targetType: 'report', targetId: 3, targetLabel: 'question:2016-001', note: evil, createdAt: 1 });
const auditNodes = audit.all();
assert(!auditNodes.some(n => n.tagName === 'IMG'), 'audit note is text');
assert(auditNodes.some(n => n.className === 'audit-action' && n.textContent === '回報不處理'), 'action label');
assert(auditNodes.some(n => n.className === 'audit-target' && n.textContent === '回報 #3（題目 2016-001）'), 'report target text');
assert(auditNodes.some(n => n.className === 'audit-note' && n.textContent === `備註：${evil}`), 'note text');
assert(auditNodes.some(n => n.className === 'audit-actor' && n.textContent === 'by boss'), 'actor');
assert(AA.auditTargetText({ targetType: 'user', targetLabel: 'spam.bot', targetId: 9 }) === 'spam.bot', 'user target');
const orphan = AA.renderAuditItem(doc, { action: 'approve', targetType: 'user', targetLabel: 'x', actor: { id: null, username: '' }, createdAt: 1 });
assert(orphan.all().some(n => n.className === 'audit-actor' && n.textContent.includes('帳號已移除')), 'missing actor');
assert(!orphan.all().some(n => n.className === 'audit-note'), 'no note element when note is empty');

// my report item
const mine = AA.renderMyReportItem(doc, { id: 3, kind: 'concept', targetId: 'abpa', category: 'image', message: evil, status: 'dismissed', adminNote: '已於 2026-12 版修正', createdAt: 1, resolvedAt: 2 });
const mineNodes = mine.all();
assert(!mineNodes.some(n => n.tagName === 'IMG'), 'my report message is text');
assert(mineNodes.find(n => n.tagName === 'A').getAttribute('href') === '#/concept/abpa', 'concept link');
assert(mineNodes.some(n => n.className === 'report-category' && n.textContent === '圖片錯誤'), 'category label via ReportDialog');
assert(mineNodes.some(n => n.className.startsWith('report-status') && n.textContent === '不處理'), 'status label');
assert(mineNodes.some(n => n.className === 'report-admin-note' && n.textContent === '管理員備註：已於 2026-12 版修正'), 'admin note');
assert(mineNodes.some(n => n.className === 'report-meta' && n.textContent.includes('處理於')), 'handled time');
const openMine = AA.renderMyReportItem(doc, { id: 4, kind: 'question', targetId: '2016-001', category: 'answer', status: 'open', createdAt: 1 });
assert(openMine.all().find(n => n.tagName === 'A').getAttribute('href') === '#/card?qid=2016-001', 'question link');
assert(!openMine.all().some(n => n.className === 'report-admin-note'), 'no note element for open report');
assert(openMine.all().some(n => n.textContent === '未處理'), 'open label');

console.log('account admin tests passed');
