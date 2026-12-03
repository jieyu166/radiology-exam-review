/* =====================================================
   sw.js — offline cache for the review site (scope: site root)
   Shell (index.html, js/, css/) and viewed publication files use
   stale-while-revalidate. Cross-origin (rex-api, CDN, images), non-GET and
   Authorization-bearing requests are never intercepted or cached.
   build_static_site.py replaces the build token below on every build.
   ===================================================== */
/* global RexSwStrategy */
importScripts('js/sw-strategy.js');

const S = self.RexSwStrategy;
const BUILD_ID = '__REX_BUILD_ID__';
// An unbuilt worker (served from the repository root) prefers the network for the shell
// so local edits show up immediately; the built worker serves the shell from cache first.
const DEV_BUILD = BUILD_ID.startsWith('__');
const SHELL_CACHE = S.shellCacheName(DEV_BUILD ? 'dev' : BUILD_ID);
const CONTENT_CACHE = S.CONTENT_CACHE;
const SCOPE = self.registration.scope;

async function precacheShell() {
  const cache = await caches.open(SHELL_CACHE);
  const documentResponse = await fetch(new Request(SCOPE, { cache: 'no-cache' }));
  if (!S.shouldStore(documentResponse)) return;
  const html = await documentResponse.clone().text();
  await cache.put(S.cacheKey(SCOPE, SCOPE), documentResponse);
  await Promise.all(S.extractShellUrls(html).map(async path => {
    const url = new URL(path, SCOPE).href;
    try {
      const response = await fetch(url);
      if (S.shouldStore(response)) await cache.put(url, response);
    } catch (error) {
      // A missing optional asset must not block installation.
    }
  }));
}

self.addEventListener('install', event => {
  event.waitUntil(precacheShell().catch(() => undefined).then(() => self.skipWaiting()));
});

self.addEventListener('activate', event => {
  event.waitUntil((async () => {
    const stale = S.cachesToDelete(await caches.keys(), DEV_BUILD ? 'dev' : BUILD_ID);
    await Promise.all(stale.map(name => caches.delete(name)));
    await self.clients.claim();
  })());
});

async function trimContent(cache) {
  const keys = await cache.keys();
  const victims = S.trimCandidates(keys.map(request => request.url), SCOPE, S.CONTENT_LIMIT);
  await Promise.all(victims.map(url => cache.delete(url)));
}

function offlineResponse(category) {
  return new Response(category === 'content' ? '{"error":"offline"}' : '離線中，且此頁面尚未快取', {
    status: 503,
    headers: { 'Content-Type': category === 'content' ? 'application/json; charset=utf-8' : 'text/plain; charset=utf-8' },
  });
}

/** Returns { response, done } so the caller can keep the worker alive for the cache write. */
function handle(request, category) {
  const cacheName = category === 'content' ? CONTENT_CACHE : SHELL_CACHE;
  const key = S.cacheKey(request.url, SCOPE);
  const cachePromise = caches.open(cacheName);
  const network = cachePromise.then(cache => fetch(request).then(response => {
    const stored = S.shouldStore(response)
      ? cache.put(key, response.clone()).then(() => (category === 'content' ? trimContent(cache) : undefined))
      : Promise.resolve();
    return { response, stored };
  }));
  const cached = cachePromise.then(cache => cache.match(key)).catch(() => undefined);
  const networkFirst = category === 'shell' && DEV_BUILD;
  const response = networkFirst
    ? network.then(result => result.response).catch(() => cached.then(hit => hit || offlineResponse(category)))
    : cached.then(hit => hit || network.then(result => result.response)).catch(() => cached.then(hit => hit || offlineResponse(category)));
  const done = network.then(result => result.stored).catch(() => undefined);
  return { response, done };
}

self.addEventListener('fetch', event => {
  const request = event.request;
  const category = S.classifyRequest({
    url: request.url,
    method: request.method,
    mode: request.mode,
    hasAuthorization: request.headers.has('Authorization'),
    scope: SCOPE,
  });
  if (category === 'bypass') return;
  const result = handle(request, category);
  event.respondWith(result.response);
  event.waitUntil(result.done);
});

// The page reports publication/shell URLs it fetched before this worker took control.
self.addEventListener('message', event => {
  const data = event.data || {};
  if (data.type !== 'warm' || !Array.isArray(data.urls)) return;
  event.waitUntil(Promise.all(data.urls.slice(0, 200).map(async url => {
    const category = S.classifyRequest({ url, method: 'GET', mode: 'cors', hasAuthorization: false, scope: SCOPE });
    if (category === 'bypass') return;
    const cache = await caches.open(category === 'content' ? CONTENT_CACHE : SHELL_CACHE);
    const key = S.cacheKey(url, SCOPE);
    if (await cache.match(key)) return;
    try {
      const response = await fetch(url);
      if (S.shouldStore(response)) await cache.put(key, response);
    } catch (error) {
      // Offline while warming: the next visit will fill the cache.
    }
  })));
});
