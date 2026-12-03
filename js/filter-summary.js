/* =====================================================
   filter-summary.js — 手機版篩選摘要文字（純函式）
   規格：openspec/changes/mobile-layout-and-navigation
         specs/mobile-responsive-layout「Filter bar collapses…」
   ===================================================== */

const FilterSummary = (function () {
  'use strict';

  const SEPARATOR = '・';
  const TOGGLES = [['checked', '已確認'], ['starred', '收藏'], ['wrong', '最近答錯']];

  /**
   * @param {{year?: string, sub?: string, checked?: boolean, starred?: boolean, wrong?: boolean}} filters
   * @returns {{text: string, activeCount: number}}
   */
  function describe(filters) {
    const f = filters || {};
    const year = f.year == null ? '' : String(f.year).trim();
    const sub = f.sub == null ? '' : String(f.sub).trim();
    const parts = [year ? `${year} 年` : '全部年份', sub || '全部次專科'];
    let activeCount = (year ? 1 : 0) + (sub ? 1 : 0);
    for (const [key, label] of TOGGLES) {
      if (f[key] === true) { parts.push(label); activeCount += 1; }
    }
    return { text: parts.join(SEPARATOR), activeCount };
  }

  return { describe, SEPARATOR };
})();
