// Error-report button / form / admin list item (change error-reports-and-concept-names).
// Runs ReportDialog against a minimal fake DOM: innerHTML is forbidden so any HTML injection path fails loudly.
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
    this.listeners = {};
    this.className = '';
    this.hidden = false;
    this.disabled = false;
    this.value = '';
    this._text = '';
  }
  set innerHTML(value) { throw new Error('innerHTML must not be used: ' + value); }
  get innerHTML() { throw new Error('innerHTML must not be read'); }
  set textContent(value) { this._text = String(value); this.children = []; }
  get textContent() { return this._text + this.children.map(child => child.textContent).join(''); }
  appendChild(child) { child.parentNode = this; this.children.push(child); return child; }
  removeChild(child) { this.children = this.children.filter(item => item !== child); child.parentNode = null; return child; }
  setAttribute(name, value) { this.attributes[name] = String(value); }
  getAttribute(name) { return Object.prototype.hasOwnProperty.call(this.attributes, name) ? this.attributes[name] : null; }
  addEventListener(type, handler) { (this.listeners[type] = this.listeners[type] || []).push(handler); }
  removeEventListener(type, handler) { this.listeners[type] = (this.listeners[type] || []).filter(item => item !== handler); }
  async dispatch(type, event) {
    const evt = Object.assign({ type, target: this, preventDefault() { this.defaultPrevented = true; } }, event || {});
    for (const handler of this.listeners[type] || []) await handler(evt);
    return evt;
  }
  focus() { this.ownerDocument.activeElement = this; }
  closest(selector) {
    const attr = /^\[data-([a-z0-9-]+)\]$/.exec(selector);
    const key = attr ? attr[1].replace(/-([a-z])/g, (_, c) => c.toUpperCase()) : null;
    let node = this;
    while (node) {
      if (key && node.dataset && node.dataset[key] !== undefined) return node;
      node = node.parentNode;
    }
    return null;
  }
  all() { return [this].concat(...this.children.map(child => child.all())); }
}

class FakeDocument {
  constructor() {
    this.listeners = {};
    this.body = new FakeElement('body', this);
    this.toast = new FakeElement('div', this);
    this.toast.id = 'toast-container';
    this.body.appendChild(this.toast);
  }
  createElement(tag) { return new FakeElement(tag, this); }
  getElementById(id) { return this.body.all().find(node => node.id === id) || null; }
  addEventListener(type, handler) { (this.listeners[type] = this.listeners[type] || []).push(handler); }
  removeEventListener(type, handler) { this.listeners[type] = (this.listeners[type] || []).filter(item => item !== handler); }
  async dispatch(type, event) {
    for (const handler of this.listeners[type] || []) await handler(event);
  }
}

const timers = [];
const context = { console, setTimeout: (fn, ms) => { timers.push({ fn, ms }); return timers.length; } };
vm.createContext(context);
vm.runInContext(fs.readFileSync('js/report-dialog.js', 'utf8') + '\nglobalThis.ReportDialog = ReportDialog;', context);
const RD = context.ReportDialog;

(async () => {
  // labels
  assert(RD.CATEGORIES.map(c => c.label).join('／') === '答案錯誤／詳解錯誤／圖片錯誤／題目排版／其他', 'five categories in order');
  assert(RD.categoryLabel('image') === '圖片錯誤' && RD.categoryLabel('zzz') === 'zzz', 'category labels');
  assert(RD.statusLabel('resolved') === '已處理' && RD.statusLabel('dismissed') === '不處理' && RD.statusLabel('open') === '未處理', 'status labels');

  // payload normalization
  const sha = 'C'.repeat(64);
  const payload = RD.buildPayload({ kind: 'question', targetId: ' 2016-001 ', category: 'answer', message: '  答案應為 C  ', pageUrl: 'http://localhost:8777/#/card?qid=2016-001', sourceSha256: sha });
  assert(payload.targetId === '2016-001' && payload.message === '答案應為 C' && payload.sourceSha256 === 'c'.repeat(64) && payload.pageUrl.startsWith('http://'), 'payload normalized: ' + JSON.stringify(payload));
  const noExtras = RD.buildPayload({ kind: 'concept', targetId: 'lam', category: 'other', message: 'x', pageUrl: 'file:///C:/x.html', sourceSha256: 'abc' });
  assert(!('pageUrl' in noExtras) && !('sourceSha256' in noExtras), 'non-http page URL and malformed sha are omitted');
  assert(RD.buildPayload({ kind: 'concept', targetId: 'lam', category: 'other', message: 'x', pageUrl: 'https://x.test/' + 'a'.repeat(600) }).pageUrl.length === 500, 'page URL capped at 500');

  // validation
  assert(RD.validate(payload) === null, 'valid payload');
  assert(RD.validate(Object.assign({}, payload, { message: '' })) === '請填寫說明', 'empty description');
  assert(RD.validate(RD.buildPayload(Object.assign({}, payload, { message: '   ' }))) === '請填寫說明', 'whitespace-only description');
  assert(RD.validate(Object.assign({}, payload, { message: '字'.repeat(1001) })) === '說明不可超過 1000 字', 'too long');
  assert(RD.validate(Object.assign({}, payload, { message: '字'.repeat(1000) })) === null, '1000 characters allowed');
  assert(RD.validate(Object.assign({}, payload, { category: 'typo' })) === '請選擇錯誤類型', 'bad category');
  assert(RD.validate(Object.assign({}, payload, { targetId: '' })) !== null && RD.validate(Object.assign({}, payload, { kind: 'page' })) !== null, 'missing target / bad kind');

  // error messages
  assert(RD.errorMessage({ status: 429, code: 'rate_limited' }).includes('過於頻繁'), 'rate limit message');
  assert(RD.errorMessage({ status: 429, code: 'too_many_open_reports' }).includes('等待處理'), 'open cap message');
  assert(RD.errorMessage({ status: 401, code: 'unauthorized' }).includes('重新登入'), 'expired session message');
  assert(RD.errorMessage({ status: 0, code: 'network' }).includes('無法連線'), 'network message');
  assert(RD.errorMessage({ status: 404, code: 'not_found' }).includes('尚未啟用'), 'backend not deployed message');

  // admin list item: links, labels, text-only rendering
  const doc = new FakeDocument();
  const evil = '<img src=x onerror=alert(1)>';
  const item = RD.renderReportItem(doc, { id: 5, kind: 'question', targetId: '2016-001', category: 'explanation', message: evil, status: 'open', createdAt: Date.UTC(2026, 11, 4, 1, 2), reporter: { id: 2, username: 'r2.wang' } });
  const nodes = item.all();
  assert(!nodes.some(node => node.tagName === 'IMG'), 'no img element is created from report text');
  const message = nodes.find(node => node.className === 'report-message');
  assert(message.textContent === evil, 'message shown as literal text');
  const link = nodes.find(node => node.tagName === 'A');
  assert(link.getAttribute('href') === '#/card?qid=2016-001' && link.getAttribute('target') === '_blank' && link.textContent === '題目 2016-001', 'question link');
  assert(nodes.some(node => node.className === 'report-category' && node.textContent === '詳解錯誤'), 'category label shown');
  assert(nodes.some(node => node.className === 'report-meta' && node.textContent.includes('r2.wang')), 'reporter shown');
  const buttons = nodes.filter(node => node.tagName === 'BUTTON');
  assert(buttons.map(b => `${b.dataset.reportAction}:${b.dataset.id}:${b.textContent}`).join('|') === 'resolve:5:標記已處理|dismiss:5:不處理', 'open item has resolve/dismiss buttons');
  const closed = RD.renderReportItem(doc, { id: 6, kind: 'concept', targetId: 'upj-obstruction', category: 'image', message: 'm', status: 'resolved', createdAt: 1, reporter: null });
  const closedNodes = closed.all();
  assert(!closedNodes.some(node => node.tagName === 'BUTTON'), 'handled item has no triage buttons');
  assert(closedNodes.find(node => node.tagName === 'A').getAttribute('href') === '#/concept/upj-obstruction', 'concept link');
  assert(closedNodes.some(node => node.className === 'report-status' && node.textContent === '已處理'), 'status label for handled report');
  assert(closedNodes.some(node => node.className === 'report-meta' && node.textContent.includes('帳號已移除')), 'null reporter handled');
  // change account-admin-tools: open items carry a triage note input; handled items show the admin note as text
  const noteInput = nodes.find(node => node.tagName === 'INPUT');
  assert(noteInput && noteInput.dataset.noteFor === '5' && noteInput.maxLength === 500 && noteInput.className.includes('report-note-input'), 'open item has a note input bound to its id');
  assert(!closedNodes.some(node => node.tagName === 'INPUT'), 'handled item has no note input');
  const noted = RD.renderReportItem(doc, { id: 7, kind: 'question', targetId: '2016-002', category: 'answer', message: 'm', status: 'dismissed', adminNote: evil, createdAt: 1, reporter: null });
  const notedNodes = noted.all();
  assert(!notedNodes.some(node => node.tagName === 'IMG'), 'admin note never becomes HTML');
  assert(notedNodes.some(node => node.className === 'report-admin-note' && node.textContent === `管理員備註：${evil}`), 'admin note shown as literal text');

  // install: logged-out click shows login hint and opens the account section, no request
  const submitted = [];
  let loginPrompts = 0;
  let loggedIn = false;
  const client = { submitReport: async body => { submitted.push(body); if (body.message === 'boom') { const e = new Error('x'); e.status = 429; e.code = 'rate_limited'; throw e; } return { ok: true, id: 1 }; } };
  RD.install(doc, { client, isLoggedIn: () => loggedIn, onLoginRequired: () => { loginPrompts++; }, getLocation: () => 'http://localhost:8777/#/card?qid=2016-001' });
  const article = doc.createElement('article');
  article.dataset.sourceSha256 = 'd'.repeat(64);
  const button = doc.createElement('button');
  button.dataset.reportKind = 'question';
  button.dataset.reportTarget = '2016-001';
  article.appendChild(button);
  await doc.dispatch('click', { target: button, preventDefault() {} });
  assert(loginPrompts === 1 && submitted.length === 0, 'logged-out click asks for login and sends nothing');
  assert(doc.toast.children.some(node => node.textContent === '請先登入後回報'), 'login hint toast');
  assert(!doc.body.all().some(node => node.className === 'report-dialog'), 'no form opened while logged out');

  // logged-in click opens the form with target metadata
  loggedIn = true;
  await doc.dispatch('click', { target: button, preventDefault() {} });
  const form = doc.body.all().find(node => node.className === 'report-dialog');
  assert(form, 'form opened');
  assert(doc.body.all().some(node => node.className === 'report-dialog-target' && node.textContent === '題目：2016-001'), 'form shows the target');
  const select = form.all().find(node => node.tagName === 'SELECT');
  const textarea = form.all().find(node => node.tagName === 'TEXTAREA');
  const errorEl = form.all().find(node => node.className === 'report-dialog-error');
  assert(textarea.maxLength === 1000 && select.children.length === 5, 'textarea limited to 1000, five categories');

  // empty description: no request, inline error
  textarea.value = '   ';
  await form.dispatch('submit');
  assert(submitted.length === 0 && errorEl.hidden === false && errorEl.textContent === '請填寫說明', 'empty description blocked');

  // server refusal keeps the form open with a message
  select.value = 'explanation';
  textarea.value = 'boom';
  await form.dispatch('submit');
  assert(submitted.length === 1 && errorEl.textContent.includes('過於頻繁') && doc.body.all().includes(form), 'rate-limited submit keeps the form open');

  // success: payload carries id, page URL and the article sha; dialog closes; success toast
  textarea.value = '詳解第二段的數值錯誤';
  await form.dispatch('submit');
  const sent = submitted[1];
  assert(sent.kind === 'question' && sent.targetId === '2016-001' && sent.category === 'explanation' && sent.message === '詳解第二段的數值錯誤', 'payload fields: ' + JSON.stringify(sent));
  assert(sent.pageUrl === 'http://localhost:8777/#/card?qid=2016-001' && sent.sourceSha256 === 'd'.repeat(64), 'page URL and sha attached');
  assert(!doc.body.all().some(node => node.className === 'report-dialog'), 'dialog closed after success');
  assert(doc.toast.children.some(node => node.textContent === '已收到回報，感謝協助'), 'success toast');

  // concept button: explicit sha attribute wins, default category is 詳解錯誤
  const conceptButton = doc.createElement('button');
  conceptButton.dataset.reportKind = 'concept';
  conceptButton.dataset.reportTarget = 'upj-obstruction';
  conceptButton.dataset.reportSha = 'e'.repeat(64);
  const target = RD.targetFromElement(conceptButton, 'https://x.test/#/concept/upj-obstruction');
  assert(target.kind === 'concept' && target.sourceSha256 === 'e'.repeat(64) && target.pageUrl.endsWith('upj-obstruction'), 'concept target');
  const opened = RD.open(doc, target, { client });
  assert(opened.select.value === 'explanation', 'concept form defaults to 詳解錯誤');
  await doc.dispatch('keydown', { key: 'Escape' });
  assert(!doc.body.all().some(node => node.className === 'report-dialog'), 'Escape closes the form');

  // expired session during submit: dialog closes and the login section is requested
  const expired = RD.open(doc, target, { client: { submitReport: async () => { const e = new Error('x'); e.status = 401; e.code = 'unauthorized'; throw e; } }, onLoginRequired: () => { loginPrompts++; } });
  expired.textarea.value = 'x';
  await expired.form.dispatch('submit');
  assert(loginPrompts === 2 && !doc.body.all().some(node => node.className === 'report-dialog'), '401 closes the form and asks for login');

  console.log('report dialog tests passed');
})().catch(error => { console.error(error); process.exitCode = 1; });
