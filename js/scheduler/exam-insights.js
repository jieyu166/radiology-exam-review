/* =====================================================
   scheduler/exam-insights.js — 模擬考結果彙整（純函式，可 node 測試）
   summarizeExam：總分、次專科正確率（多次專科每科計入）、概念正確率（題數 ≥2、最多 10）、
   錯題清單（答錯＋未作答／逾時，考卷順序）。不計分題不進任何分母。
   suggestConcepts：概念自動完成（id／name／aliases 子字串，前綴優先）。
   ===================================================== */

window.RexScheduler = window.RexScheduler || {};
window.RexScheduler.examInsights = (function () {
  'use strict';

  const UNCATEGORIZED = '未分類';
  const DEFAULT_MIN_CONCEPT_QUESTIONS = 2;
  const DEFAULT_MAX_CONCEPTS = 10;
  const DEFAULT_SUGGEST_LIMIT = 8;

  function _pct(correct, total) {
    return total ? Math.round(correct / total * 100) : 0;
  }

  function _strings(list) {
    if (Array.isArray(list)) return [...new Set(list.map(v => String(v == null ? '' : v).trim()).filter(Boolean))];
    const one = String(list == null ? '' : list).trim();
    return one ? [one] : [];
  }

  function _hasAnswer(chosen) {
    if (Array.isArray(chosen)) return chosen.length > 0;
    return !!chosen;
  }

  /** Sort rows: accuracy ascending, then question count descending, then key. */
  function _sortRows(rows, keyOf) {
    return rows.sort((a, b) => (a.pct - b.pct) || (b.total - a.total) || String(keyOf(a)).localeCompare(String(keyOf(b))));
  }

  /**
   * @param input {items, conceptNames, minConceptQuestions, maxConcepts}
   *   items[i] = {id, subspecialties, conceptIds, scorable, chosen, correct, expired}
   */
  function summarizeExam(input) {
    const o = input || {};
    const items = Array.isArray(o.items) ? o.items : [];
    const names = o.conceptNames || {};
    const minConcept = Number.isFinite(o.minConceptQuestions) ? o.minConceptQuestions : DEFAULT_MIN_CONCEPT_QUESTIONS;
    const maxConcepts = Number.isFinite(o.maxConcepts) ? o.maxConcepts : DEFAULT_MAX_CONCEPTS;
    const score = { total: 0, correct: 0, wrong: 0, skipped: 0, unscored: 0, pct: 0 };
    const subs = new Map();
    const concepts = new Map();
    const missed = [];
    for (const item of items) {
      if (!item || !item.id) continue;
      if (item.scorable === false) { score.unscored++; continue; }
      const answered = _hasAnswer(item.chosen) && item.expired !== true;
      const correct = answered && item.correct === true;
      score.total++;
      if (correct) score.correct++;
      else if (answered) { score.wrong++; missed.push({ id: item.id, chosen: item.chosen, expired: false, kind: 'wrong' }); }
      else { score.skipped++; missed.push({ id: item.id, chosen: null, expired: item.expired === true, kind: 'skipped' }); }
      const subList = _strings(item.subspecialties);
      for (const key of (subList.length ? subList : [UNCATEGORIZED])) {
        const row = subs.get(key) || { key, label: key, total: 0, correct: 0, pct: 0 };
        row.total++; if (correct) row.correct++;
        subs.set(key, row);
      }
      for (const id of _strings(item.conceptIds)) {
        const row = concepts.get(id) || { id, name: (names[id] && String(names[id]).trim()) || id, total: 0, correct: 0, pct: 0 };
        row.total++; if (correct) row.correct++;
        concepts.set(id, row);
      }
    }
    score.pct = _pct(score.correct, score.total);
    const bySubspecialty = _sortRows([...subs.values()].map(r => Object.assign(r, { pct: _pct(r.correct, r.total) })), r => r.key);
    const byConcept = _sortRows([...concepts.values()].filter(r => r.total >= minConcept).map(r => Object.assign(r, { pct: _pct(r.correct, r.total) })), r => r.id).slice(0, Math.max(0, maxConcepts));
    return { score, bySubspecialty, byConcept, missed };
  }

  /** concepts: index entries {id, name, aliases}; returns up to `limit` {id, name, matched}. */
  function suggestConcepts(concepts, query, options) {
    const o = options || {};
    const needle = String(query == null ? '' : query).trim().toLowerCase();
    if (!needle) return [];
    const exclude = new Set(_strings(o.exclude));
    const limit = Number.isFinite(o.limit) && o.limit > 0 ? Math.trunc(o.limit) : DEFAULT_SUGGEST_LIMIT;
    const hits = [];
    for (const entry of concepts || []) {
      if (!entry || !entry.id || exclude.has(entry.id)) continue;
      const id = String(entry.id);
      const name = (entry.name && String(entry.name).trim()) || id;
      const aliases = _strings(entry.aliases);
      const idL = id.toLowerCase();
      const nameL = name.toLowerCase();
      let matched = '';
      if (idL.includes(needle)) matched = 'id';
      else if (nameL.includes(needle)) matched = 'name';
      else if (aliases.some(a => a.toLowerCase().includes(needle))) matched = 'alias';
      if (!matched) continue;
      const prefix = idL.startsWith(needle) || nameL.startsWith(needle);
      hits.push({ id, name, matched, prefix });
    }
    hits.sort((a, b) => (Number(b.prefix) - Number(a.prefix)) || a.name.localeCompare(b.name, 'en', { sensitivity: 'base' }) || a.id.localeCompare(b.id));
    return hits.slice(0, limit).map(h => ({ id: h.id, name: h.name, matched: h.matched }));
  }

  return { UNCATEGORIZED, DEFAULT_MIN_CONCEPT_QUESTIONS, DEFAULT_MAX_CONCEPTS, DEFAULT_SUGGEST_LIMIT, summarizeExam, suggestConcepts };
})();
