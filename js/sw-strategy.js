/* =====================================================
   sw-strategy.js — pure caching rules shared by sw.js and node tests
   Loaded by the service worker through importScripts(); never by the page.
   ===================================================== */
(function (root) {
  'use strict';

  const CACHE_PREFIX = 'rex-';
  const SHELL_CACHE_PREFIX = 'rex-shell-';
  const CONTENT_CACHE = 'rex-content-v1';
  const CONTENT_LIMIT = 1000;
  const PUBLICATION_PATH = /^(?:dist\/)?(?:manifest\.json$|(?:indexes|records|notes|assets)\/)/;
  const PINNED_CONTENT = /^(?:dist\/)?(?:manifest\.json$|indexes\/)/;
  const NEVER_CACHE = /^(?:sw\.js|(?:dist\/)?build-report\.json)$/;

  function _scopeUrl(scope) {
    const url = new URL(scope);
    if (!url.pathname.endsWith('/')) url.pathname = url.pathname.replace(/[^/]*$/, '');
    url.search = '';
    url.hash = '';
    return url;
  }

  /** Path of `url` relative to the worker scope, or null when outside the scope/origin. */
  function relativePath(url, scope) {
    let target;
    let base;
    try {
      target = new URL(url);
      base = _scopeUrl(scope);
    } catch (error) {
      return null;
    }
    if (target.origin !== base.origin) return null;
    if (!target.pathname.startsWith(base.pathname)) return null;
    try {
      return decodeURIComponent(target.pathname.slice(base.pathname.length));
    } catch (error) {
      return null;
    }
  }

  function isPublicationPath(path) {
    return typeof path === 'string' && PUBLICATION_PATH.test(path) && !path.split('/').includes('..');
  }

  function isPinnedContent(url, scope) {
    const path = relativePath(url, scope);
    return path !== null && PINNED_CONTENT.test(path);
  }

  /**
   * Decide how the worker treats a request.
   * @param {{url:string, method?:string, mode?:string, hasAuthorization?:boolean, scope:string}} request
   * @returns {'shell'|'content'|'bypass'}
   */
  function classifyRequest(request) {
    const req = request || {};
    if (String(req.method || 'GET').toUpperCase() !== 'GET') return 'bypass';
    if (req.hasAuthorization) return 'bypass';
    const path = relativePath(req.url, req.scope);
    if (path === null) return 'bypass';
    if (NEVER_CACHE.test(path)) return 'bypass';
    if (path === '' || path === 'index.html') return 'shell';
    if (req.mode === 'navigate') return 'bypass';
    if (/^(?:js|css)\/[^?#]+\.(?:js|css)$/.test(path)) return 'shell';
    if (isPublicationPath(path)) return 'content';
    return 'bypass';
  }

  /** The navigation document is stored once under the scope URL regardless of query/index.html. */
  function cacheKey(url, scope) {
    const path = relativePath(url, scope);
    if (path === '' || path === 'index.html') return _scopeUrl(scope).href;
    return url;
  }

  function shellCacheName(buildId) {
    return SHELL_CACHE_PREFIX + String(buildId || 'dev');
  }

  /** Caches owned by this site that the worker with `buildId` no longer uses. */
  function cachesToDelete(names, buildId) {
    const keep = new Set([shellCacheName(buildId), CONTENT_CACHE]);
    return (names || []).filter(name => typeof name === 'string' && name.startsWith(CACHE_PREFIX) && !keep.has(name));
  }

  /** Same-origin relative js/ and css/ URLs referenced by index.html, in order, deduplicated. */
  function extractShellUrls(html) {
    const urls = [];
    const pattern = /\b(?:src|href)\s*=\s*"([^"]+)"/g;
    let match;
    while ((match = pattern.exec(String(html || '')))) {
      const value = match[1].replace(/&amp;/g, '&');
      if (!/^(?:js|css)\/[A-Za-z0-9._/-]+\.(?:js|css)(?:\?[A-Za-z0-9._=&-]*)?$/.test(value)) continue;
      if (value.includes('..')) continue;
      if (!urls.includes(value)) urls.push(value);
    }
    return urls;
  }

  /** Only complete, same-origin, successful responses may enter Cache Storage. */
  function shouldStore(response) {
    return !!response && response.status === 200 && response.type === 'basic';
  }

  /** Oldest-first keys to delete so the content cache keeps at most `limit` unpinned entries. */
  function trimCandidates(urls, scope, limit) {
    const max = typeof limit === 'number' ? limit : CONTENT_LIMIT;
    const unpinned = (urls || []).filter(url => !isPinnedContent(url, scope));
    return unpinned.length > max ? unpinned.slice(0, unpinned.length - max) : [];
  }

  const api = {
    CACHE_PREFIX,
    CONTENT_CACHE,
    CONTENT_LIMIT,
    relativePath,
    isPublicationPath,
    isPinnedContent,
    classifyRequest,
    cacheKey,
    shellCacheName,
    cachesToDelete,
    extractShellUrls,
    shouldStore,
    trimCandidates,
  };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.RexSwStrategy = api;
})(typeof self !== 'undefined' ? self : this);
