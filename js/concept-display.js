/* =====================================================
   concept-display.js — concept display names / summaries and presentation-only cleanup
   of redundant concept references (change error-reports-and-concept-names).
   Pure functions; raw notes are never modified.
   ===================================================== */

const ConceptDisplay = (function () {
  'use strict';

  const IMAGE_EXT = /\.(?:png|jpe?g|gif|webp|svg)$/i;
  // 「概念：[[a]]、[[b]]」 — a label followed only by wikilinks (optionally bold label).
  const LABEL_LINE = /^\s*(?:\*\*)?(?:相關)?概念(?:\*\*)?\s*[:：]\s*(?:\*\*)?\s*(?:\[\[[^\]]+\]\][\s,、，;；/]*)+\s*$/;
  const CONCEPT_HEADING = /^\s{0,3}#{1,6}\s+(?:相關)?概念\s*#*\s*$/;
  const ANY_HEADING = /^\s{0,3}#{1,6}\s+/;
  const EMBED_LINE = /^\s*(?:!\[\[([^\]]+)\]\]\s*)+$/;
  const EMBED_TARGETS = /!\[\[([^\]|#]+)(?:[#|][^\]]*)?\]\]/g;

  function _entries(source) {
    if (!source) return [];
    if (Array.isArray(source)) return source;
    if (Array.isArray(source.entries)) return source.entries;
    if (source.concepts && Array.isArray(source.concepts.entries)) return source.concepts.entries;
    return [];
  }

  /** Map lower-case concept id → {id, name, summary} from a concepts index (entries array or {entries}). */
  function buildLookup(source) {
    const map = new Map();
    for (const entry of _entries(source)) {
      if (!entry || !entry.id) continue;
      const id = String(entry.id);
      map.set(id.toLowerCase(), { id, name: String(entry.name || id), summary: typeof entry.summary === 'string' ? entry.summary : '' });
    }
    return map;
  }

  function displayName(lookup, id) {
    const hit = lookup && lookup.get(String(id || '').toLowerCase());
    return hit ? hit.name : String(id || '');
  }

  /** Deduplicate concept ids case-insensitively, keeping first-seen order, and attach name/summary. */
  function relatedConcepts(ids, lookup) {
    const seen = new Set();
    const out = [];
    for (const raw of Array.isArray(ids) ? ids : []) {
      const id = String(raw == null ? '' : raw).trim();
      if (!id) continue;
      const key = id.toLowerCase();
      if (seen.has(key)) continue;
      seen.add(key);
      const hit = lookup && lookup.get(key);
      out.push(hit ? { id: hit.id, name: hit.name, summary: hit.summary, known: true } : { id, name: id, summary: '', known: false });
    }
    return out;
  }

  function _embedOnlyLine(line) {
    if (!EMBED_LINE.test(line)) return false;
    const targets = [...line.matchAll(EMBED_TARGETS)].map(match => match[1].trim());
    return targets.length > 0 && targets.every(target => !IMAGE_EXT.test(target));
  }

  /**
   * Remove explanation lines that only repeat the related-concept list:
   *  - 「概念：[[slug]]」 label lines made of wikilinks only;
   *  - a 「概念」/「相關概念」 heading whose section holds only non-image note embeds (or nothing).
   * Any section with other text, images or lists is kept verbatim.
   */
  function stripRedundantConceptLines(text) {
    const lines = String(text == null ? '' : text).split('\n');
    const keep = lines.map(() => true);
    for (let index = 0; index < lines.length; index++) {
      if (LABEL_LINE.test(lines[index])) { keep[index] = false; continue; }
      if (!CONCEPT_HEADING.test(lines[index])) continue;
      let end = index + 1;
      while (end < lines.length && !ANY_HEADING.test(lines[end])) end++;
      const body = lines.slice(index + 1, end);
      if (body.every(line => !line.trim() || _embedOnlyLine(line) || LABEL_LINE.test(line))) {
        for (let row = index; row < end; row++) keep[row] = false;
        index = end - 1;
      }
    }
    return lines.filter((_, index) => keep[index]).join('\n').replace(/\s+$/, '');
  }

  /** Blank the first `# Title` after the frontmatter when it only repeats the concept id or display name. */
  function stripLeadingTitle(raw, id, name) {
    const lines = String(raw == null ? '' : raw).split(/\r?\n/);
    let start = 0;
    if (lines[0] && lines[0].trim() === '---') {
      const end = lines.findIndex((line, index) => index > 0 && line.trim() === '---');
      if (end >= 0) start = end + 1;
    }
    let first = start;
    while (first < lines.length && !lines[first].trim()) first++;
    const match = first < lines.length ? /^\s{0,3}#\s+(.+?)\s*#*\s*$/.exec(lines[first]) : null;
    if (!match) return lines.join('\n');
    const title = match[1].trim().toLowerCase();
    const candidates = [id, name].filter(Boolean).map(value => String(value).trim().toLowerCase());
    if (candidates.includes(title)) lines[first] = '';
    return lines.join('\n');
  }

  return { buildLookup, displayName, relatedConcepts, stripRedundantConceptLines, stripLeadingTitle };
})();
