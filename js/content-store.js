/* =====================================================
   content-store.js — vault-native publication loader
   ===================================================== */

const ContentStore = (function () {
  'use strict';

  const INDEX_FILES = {
    concepts: 'indexes/concepts.json',
    questions: 'indexes/questions.json',
    relations: 'indexes/relations.json',
    search: 'indexes/search.json',
  };
  // Revalidate with ETag/Last-Modified instead of re-downloading unchanged JSON.
  const FETCH_OPTIONS = { cache: 'no-cache' };
  let _base = null;
  let _allowFallback = false;
  let _manifestPromise = null;
  let _indexesPromise = null;
  let _searchPromise = null;
  const _recordCache = new Map();
  const _rawCache = new Map();

  function _normalizeBase(value) {
    const trimmed = String(value).trim().replace(/\\/g, '/').replace(/^\/*/, '').replace(/\/*$/, '');
    return trimmed ? trimmed + '/' : '';
  }

  /**
   * Pure: decide the publication base from the deployment shape.
   * `configured` is window.REX_PUBLICATION_BASE; `meta` is the content of
   * <meta name="rex-publication-base"> (null when the tag is absent).
   * build_static_site.py rewrites the meta to "" for the Pages/dist root, while the
   * source index.html keeps "dist/" for a server started at the repository root.
   */
  function resolvePublicationBase(input) {
    const options = input || {};
    if (typeof options.configured === 'string' && options.configured.trim()) {
      return { base: _normalizeBase(options.configured), allowFallback: false };
    }
    if (typeof options.meta === 'string') {
      return { base: _normalizeBase(options.meta), allowFallback: false };
    }
    return { base: 'dist/', allowFallback: true };
  }

  function _readMeta() {
    if (typeof document === 'undefined' || !document || typeof document.querySelector !== 'function') return null;
    const tag = document.querySelector('meta[name="rex-publication-base"]');
    return tag ? (tag.getAttribute('content') || '') : null;
  }

  function _publicationBase() {
    if (_base !== null) return _base;
    const resolved = resolvePublicationBase({
      configured: typeof window !== 'undefined' ? window.REX_PUBLICATION_BASE : undefined,
      meta: _readMeta(),
    });
    _base = resolved.base;
    _allowFallback = resolved.allowFallback;
    return _base;
  }

  function _safePackagePath(value) {
    if (typeof value !== 'string' || !value || value.startsWith('/') || value.includes('\\')) return false;
    return value.split('/').every(part => part && part !== '..' && part !== '.');
  }

  function _url(path) {
    if (!_safePackagePath(path)) throw new Error('不合法的 publication path：' + path);
    return _publicationBase() + path;
  }

  async function _fetch(path) {
    const requestedBase = _publicationBase();
    const mayProbe = _allowFallback;
    let response = await fetch(_url(path), FETCH_OPTIONS);
    // Legacy probe: only when no deployment marker exists (e.g. an old index.html).
    // Captured per request so concurrent index loads all retry at the root.
    if (!response.ok && response.status === 404 && mayProbe && requestedBase === 'dist/') {
      _base = '';
      response = await fetch(_url(path), FETCH_OPTIONS);
      if (response.ok) _allowFallback = false;
    }
    return response;
  }

  function _failure(kind, path, response) {
    // 503 comes from the service worker when offline and the file was never cached.
    if (response.status === 503) return new Error('目前離線，此內容尚未快取：' + path);
    return new Error('無法載入 publication ' + kind + '：' + path + ' (' + response.status + ')');
  }

  async function _json(path) {
    const response = await _fetch(path);
    if (!response.ok) throw _failure('JSON', path, response);
    return response.json();
  }

  async function _text(path) {
    const response = await _fetch(path);
    if (!response.ok) throw _failure('note', path, response);
    return response.text();
  }

  /** Manifest is only a fallback lookup now: index entries already carry recordPath/rawPath. */
  async function loadManifest() {
    if (!_manifestPromise) _manifestPromise = _json('manifest.json').catch(error => { _manifestPromise = null; throw error; });
    return _manifestPromise;
  }

  async function loadIndexes() {
    if (!_indexesPromise) {
      _indexesPromise = Promise.all([
        _json(INDEX_FILES.concepts),
        _json(INDEX_FILES.questions),
        _json(INDEX_FILES.relations),
      ]).then(([concepts, questions, relations]) => ({
        concepts,
        questions,
        relations,
      })).catch(error => { _indexesPromise = null; throw error; });
    }
    return _indexesPromise;
  }

  /** Search index is not needed for the first screen; load it on demand. */
  async function loadSearchIndex() {
    if (!_searchPromise) _searchPromise = _json(INDEX_FILES.search).catch(error => { _searchPromise = null; throw error; });
    return _searchPromise;
  }

  function _findEntry(entries, id, kind) {
    return (entries || []).find(item => item && item.id === id && (!kind || item.kind === kind)) || null;
  }

  async function _entry(id, kind) {
    const data = await loadIndexes();
    let entry = null;
    if (!kind || kind === 'question') entry = _findEntry(data.questions && data.questions.entries, id, kind);
    if (!entry && (!kind || kind === 'concept')) entry = _findEntry(data.concepts && data.concepts.entries, id, kind);
    // Index entries normally carry recordPath/rawPath; consult the manifest only for an
    // indexed entry without paths (older packages). Unknown ids never pull the manifest.
    if (entry && (!entry.recordPath || !entry.rawPath)) {
      const manifest = await loadManifest();
      entry = _findEntry(manifest.entries, id, kind);
    }
    if (!entry) return null;
    if (!_safePackagePath(entry.recordPath) || !_safePackagePath(entry.rawPath)) {
      throw new Error('publication entry path invalid：' + id);
    }
    return entry;
  }

  async function getRecord(id, kind) {
    const key = (kind || '') + ':' + id;
    if (_recordCache.has(key)) return _recordCache.get(key);
    const entry = await _entry(id, kind);
    if (!entry) return null;
    const record = await _json(entry.recordPath);
    _recordCache.set(key, record);
    return record;
  }

  async function getRawNote(id, kind) {
    const key = (kind || '') + ':' + id;
    if (_rawCache.has(key)) return _rawCache.get(key);
    const entry = await _entry(id, kind);
    if (!entry) return null;
    const text = await _text(entry.rawPath);
    _rawCache.set(key, text);
    return text;
  }

  async function getNote(id, kind) {
    const record = await getRecord(id, kind);
    if (!record) return null;
    const raw = await getRawNote(id, kind);
    return { record, raw };
  }

  async function getConcept(id) {
    return getNote(id, 'concept');
  }

  async function getQuestion(id) {
    return getNote(id, 'question');
  }

  async function getIndexes() {
    return loadIndexes();
  }

  async function getRelations() {
    const data = await loadIndexes();
    return data.relations;
  }

  async function search(query) {
    const data = await loadSearchIndex();
    const needle = String(query || '').trim().toLowerCase();
    if (!needle) return data.entries || [];
    return (data.entries || []).filter(item => JSON.stringify(item).toLowerCase().includes(needle));
  }

  function configure(options) {
    if (options && typeof options.base === 'string') {
      _base = _normalizeBase(options.base);
      _allowFallback = false;
    }
    clearCache();
  }

  function clearCache() {
    _manifestPromise = null;
    _indexesPromise = null;
    _searchPromise = null;
    _recordCache.clear();
    _rawCache.clear();
  }

  return {
    loadManifest,
    loadIndexes,
    loadSearchIndex,
    getIndexes,
    getRecord,
    getRawNote,
    getNote,
    getConcept,
    getQuestion,
    getRelations,
    search,
    getPublicationBase: _publicationBase,
    resolvePublicationBase,
    configure,
    clearCache,
  };
})();
