/* =====================================================
   list-search.js — 題目列表全文搜尋、命中片段與分頁（純函式）
   規格：openspec/changes/mobile-layout-and-navigation
         specs/question-list-search
   - 搜尋：空白（含全形空白）切詞、轉小寫、全部詞皆出現才算命中（AND）
   - 片段：題幹優先，否則第一個命中的選項（前綴「(B) 」），約 100 字窗
   - 分頁：每次 50 筆
   ===================================================== */

const ListSearch = (function () {
  'use strict';

  const PAGE_SIZE = 50;
  const SNIPPET_LEAD = 30;
  const SNIPPET_LENGTH = 100;
  const PREVIEW_LENGTH = 80;
  const ELLIPSIS = '…';

  function _str(value) {
    return value == null ? '' : String(value);
  }

  function _list(value) {
    if (Array.isArray(value)) return value;
    return value == null || value === '' ? [] : [value];
  }

  /** Split a query on ASCII / full-width whitespace into lower-cased, non-empty terms. */
  function tokenize(query) {
    return _str(query).toLowerCase().split(/[\s　]+/).filter(Boolean);
  }

  /**
   * Lower-cased searchable text of one question.
   * @param entry questions.json entry ({id, years, subspecialty, conceptIds})
   * @param text  question-text.json entry ({stem, options:[{letter,text}]}) or null
   * @param conceptLabels display names of the entry's concepts
   */
  function buildHaystack(entry, text, conceptLabels) {
    const e = entry || {};
    const parts = [e.id]
      .concat(_list(e.repeatedAs).map(_str))
      .concat(_list(e.years).map(_str))
      .concat(_list(e.subspecialty).map(_str))
      .concat(_list(e.conceptIds).map(_str))
      .concat(_list(conceptLabels).map(_str));
    if (text) {
      parts.push(_str(text.stem));
      for (const option of _list(text.options)) parts.push(_str(option && option.text));
    }
    return parts.filter(Boolean).join('\n').toLowerCase();
  }

  /** True when every term occurs in the (already lower-cased) haystack; no terms → true. */
  function matches(haystack, terms) {
    const hay = _str(haystack);
    return (terms || []).every(term => hay.includes(term));
  }

  function _firstHit(lower, terms) {
    let best = -1;
    for (const term of terms) {
      const index = lower.indexOf(term);
      if (index >= 0 && (best < 0 || index < best)) best = index;
    }
    return best;
  }

  /** Split `text` into [{text, hit}] with every occurrence of every term marked (overlaps merged). */
  function highlight(text, terms) {
    const source = _str(text);
    const lower = source.toLowerCase();
    const ranges = [];
    for (const term of terms || []) {
      if (!term) continue;
      let from = 0;
      while (from <= lower.length) {
        const index = lower.indexOf(term, from);
        if (index < 0) break;
        ranges.push([index, index + term.length]);
        from = index + term.length;
      }
    }
    ranges.sort((a, b) => a[0] - b[0] || a[1] - b[1]);
    const merged = [];
    for (const range of ranges) {
      const last = merged[merged.length - 1];
      if (last && range[0] <= last[1]) last[1] = Math.max(last[1], range[1]);
      else merged.push(range.slice());
    }
    const segments = [];
    let cursor = 0;
    for (const [start, end] of merged) {
      if (start > cursor) segments.push({ text: source.slice(cursor, start), hit: false });
      segments.push({ text: source.slice(start, end), hit: true });
      cursor = end;
    }
    if (cursor < source.length) segments.push({ text: source.slice(cursor), hit: false });
    return segments;
  }

  function _window(text, hitIndex, terms) {
    const source = _str(text);
    let start = Math.max(0, hitIndex - SNIPPET_LEAD);
    const end = Math.min(source.length, start + SNIPPET_LENGTH);
    if (end - start < SNIPPET_LENGTH) start = Math.max(0, end - SNIPPET_LENGTH);
    const segments = highlight(source.slice(start, end), terms);
    if (start > 0) segments.unshift({ text: ELLIPSIS, hit: false });
    if (end < source.length) segments.push({ text: ELLIPSIS, hit: false });
    return segments;
  }

  /**
   * Snippet around the first hit: stem first, then the first option containing a term.
   * @returns {Array<{text: string, hit: boolean}> | null} null when no stem/option text contains a term
   */
  function snippet(text, terms) {
    if (!text || !terms || !terms.length) return null;
    const stem = _str(text.stem);
    const stemHit = _firstHit(stem.toLowerCase(), terms);
    if (stemHit >= 0) return _window(stem, stemHit, terms);
    for (const option of _list(text.options)) {
      const optionText = _str(option && option.text);
      const hit = _firstHit(optionText.toLowerCase(), terms);
      if (hit >= 0) return [{ text: `(${_str(option.letter)}) `, hit: false }].concat(_window(optionText, hit, terms));
    }
    return null;
  }

  function _escape(value) {
    return _str(value)
      .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;').replace(/'/g, '&#39;');
  }

  /** Render segments to HTML; every piece is escaped and hits are wrapped in <mark>. */
  function segmentsToHtml(segments, esc) {
    const escape = typeof esc === 'function' ? esc : _escape;
    return (segments || []).map(segment => (segment.hit ? `<mark>${escape(segment.text)}</mark>` : escape(segment.text))).join('');
  }

  /** First `max` characters of the plain-text stem, with an ellipsis when truncated. */
  function stemPreview(stem, max) {
    const limit = Number.isFinite(max) && max > 0 ? max : PREVIEW_LENGTH;
    const value = _str(stem).replace(/\s+/g, ' ').trim();
    return value.length > limit ? value.slice(0, limit) + ELLIPSIS : value;
  }

  /** Number of items to show after loading one more page. */
  function nextShown(total, shown, pageSize) {
    const size = Number.isFinite(pageSize) && pageSize > 0 ? pageSize : PAGE_SIZE;
    const t = Math.max(0, Number(total) || 0);
    const s = Math.max(0, Number(shown) || 0);
    return Math.min(t, s + size);
  }

  return { PAGE_SIZE, tokenize, buildHaystack, matches, highlight, snippet, segmentsToHtml, stemPreview, nextShown };
})();
