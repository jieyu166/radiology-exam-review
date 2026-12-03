/* =====================================================
   scheduler/exam-pacing.js — 依考試日期自動計算每日新卡（純函式，可 node 測試）
   剩餘天數 = 考試日 − 今日學習日（dueWindow.dayKey，UTC+8 + 日界），不含考試當天；
   每日新卡 = ceil(今日開始時未學數 ÷ 剩餘天數)，夾在 5–200；未學數 0 → 0；
   剩餘 ≤0 → expired（停用自動，回到手動 newPerDay）。
   依賴：RexScheduler.dueWindow（需先載入 due-window.js）。
   ===================================================== */

window.RexScheduler = window.RexScheduler || {};
window.RexScheduler.examPacing = (function () {
  'use strict';

  const MIN_NEW_PER_DAY = 5;
  const MAX_NEW_PER_DAY = 200;
  const DAY_MS = 86400000;
  const DATE_RE = /^(\d{4})-(\d{2})-(\d{2})$/;

  function _utc(dateText) {
    const m = DATE_RE.exec(String(dateText == null ? '' : dateText));
    if (!m) return null;
    const y = Number(m[1]); const mo = Number(m[2]); const d = Number(m[3]);
    const t = Date.UTC(y, mo - 1, d);
    const back = new Date(t);
    if (back.getUTCFullYear() !== y || back.getUTCMonth() !== mo - 1 || back.getUTCDate() !== d) return null;
    return t;
  }

  /** Valid YYYY-MM-DD calendar date → same string; anything else → ''. */
  function normalizeExamDate(value) {
    if (typeof value !== 'string') return '';
    const text = value.trim();
    return _utc(text) === null ? '' : text;
  }

  /** Calendar days from dayKey (today) to examDate, exam day excluded. null when either date is invalid. */
  function daysUntil(examDate, dayKey) {
    const exam = _utc(examDate);
    const today = _utc(dayKey);
    if (exam === null || today === null) return null;
    return Math.round((exam - today) / DAY_MS);
  }

  function _manual(settings) {
    const n = Number(settings && settings.newPerDay);
    return Number.isFinite(n) && n >= 0 ? Math.min(MAX_NEW_PER_DAY, Math.floor(n)) : 20;
  }

  function _todayKey(now, settings) {
    const dw = window.RexScheduler && window.RexScheduler.dueWindow;
    if (dw) return dw.dayWindow(now, { dayStartHour: settings && settings.dayStartHour }).dayKey;
    // Fallback (should not happen in the app): UTC+8 with 04:00 day start.
    return new Date(now + 8 * 3600000 - 4 * 3600000).toISOString().slice(0, 10);
  }

  /**
   * @param input {settings, now, unlearned, introducedToday}
   * @returns {{status:'off'|'no-date'|'expired'|'active', daysLeft:number|null, perDay:number|null,
   *            effectiveNewPerDay:number, unlearned:number, min:number, max:number, dayKey:string}}
   */
  function computePacing(input) {
    const o = input || {};
    const settings = o.settings || {};
    const manual = _manual(settings);
    const dayKey = _todayKey(Number.isFinite(o.now) ? o.now : Date.now(), settings);
    const unlearnedNow = Math.max(0, Math.trunc(Number(o.unlearned) || 0));
    const introduced = Math.max(0, Math.trunc(Number(o.introducedToday) || 0));
    const unlearned = unlearnedNow + introduced;
    const base = { status: 'off', daysLeft: null, perDay: null, effectiveNewPerDay: manual, unlearned, min: MIN_NEW_PER_DAY, max: MAX_NEW_PER_DAY, dayKey };
    if (settings.autoNewPerDay !== true) return base;
    const examDate = normalizeExamDate(settings.examDate);
    if (!examDate) return Object.assign(base, { status: 'no-date' });
    const daysLeft = daysUntil(examDate, dayKey);
    if (daysLeft === null || daysLeft <= 0) return Object.assign(base, { status: 'expired', daysLeft });
    const raw = Math.ceil(unlearned / daysLeft);
    const perDay = unlearned === 0 ? 0 : Math.min(MAX_NEW_PER_DAY, Math.max(MIN_NEW_PER_DAY, raw));
    return Object.assign(base, { status: 'active', daysLeft, perDay, effectiveNewPerDay: perDay });
  }

  /** Display text for the review page / settings panel. */
  function label(pacing) {
    if (!pacing) return '';
    if (pacing.status === 'active') return `距考試 ${pacing.daysLeft} 天，預計每日新卡 ${pacing.perDay} 張`;
    if (pacing.status === 'expired') return '考試日期已過';
    return '';
  }

  /** Count scorable entries without a card or with a New (state 0) card. */
  function countUnlearned(entries, cards) {
    const map = cards || {};
    let n = 0;
    for (const entry of entries || []) {
      if (!entry || !entry.id || entry.scorable === false) continue;
      const card = map[entry.id];
      if (!card || card.state === 0) n++;
    }
    return n;
  }

  return { MIN_NEW_PER_DAY, MAX_NEW_PER_DAY, normalizeExamDate, daysUntil, computePacing, label, countUnlearned };
})();
