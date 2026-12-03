// Service worker caching rules (pure functions shared with sw.js).
const fs = require('fs');
const vm = require('vm');
const S = require('../js/sw-strategy.js');

function assert(condition, message) {
  if (!condition) throw new Error(message);
}

const scope = 'https://h/app/';
const cases = [
  ['GET', 'https://h/app/', 'navigate', false, 'shell'],
  ['GET', 'https://h/app/?utm=1', 'navigate', false, 'shell'],
  ['GET', 'https://h/app/index.html', 'navigate', false, 'shell'],
  ['GET', 'https://h/app/js/vault-app.js?v=1', 'no-cors', false, 'shell'],
  ['GET', 'https://h/app/css/main.css?v=perf-20261204', 'no-cors', false, 'shell'],
  ['GET', 'https://h/app/indexes/questions.json', 'cors', false, 'content'],
  ['GET', 'https://h/app/manifest.json', 'cors', false, 'content'],
  ['GET', 'https://h/app/dist/notes/questions/2016/2016-001.md', 'cors', false, 'content'],
  ['GET', 'https://h/app/records/question/2016-001.json', 'cors', false, 'content'],
  ['GET', 'https://h/app/assets/abc-brain.png', 'no-cors', false, 'content'],
  ['GET', 'https://h/app/records/question/2016-001.json', 'cors', true, 'bypass'],
  ['POST', 'https://h/app/indexes/questions.json', 'cors', false, 'bypass'],
  ['GET', 'https://rex-api.jieyu166.workers.dev/progress', 'cors', false, 'bypass'],
  ['GET', 'https://rex-api.jieyu166.workers.dev/auth/me', 'cors', true, 'bypass'],
  ['GET', 'http://127.0.0.1:8787/progress', 'cors', false, 'bypass'],
  ['GET', 'https://cdn.jsdelivr.net/npm/ts-fsrs@5.4.2/dist/index.umd.js', 'cors', false, 'bypass'],
  ['GET', 'https://img-hosting.jieyu166.workers.dev/i/f0uggmc.png', 'no-cors', false, 'bypass'],
  ['GET', 'https://h/app/sw.js', 'same-origin', false, 'bypass'],
  ['GET', 'https://h/app/build-report.json', 'cors', false, 'bypass'],
  ['GET', 'https://h/app/dist/build-report.json', 'cors', false, 'bypass'],
  ['GET', 'https://h/other/indexes/questions.json', 'cors', false, 'bypass'],
  ['GET', 'https://h/app/notes/questions/2016/2016-001.md', 'navigate', false, 'bypass'],
  ['GET', 'https://h/app/README.md', 'cors', false, 'bypass'],
  ['GET', 'https://h/app/js/../sw.js', 'cors', false, 'bypass'],
];
for (const [method, url, mode, hasAuthorization, expected] of cases) {
  const actual = S.classifyRequest({ method, url, mode, hasAuthorization, scope });
  assert(actual === expected, `${method} ${url} auth=${hasAuthorization} -> expected ${expected}, got ${actual}`);
}
assert(S.classifyRequest({ url: 'not a url', scope }) === 'bypass', 'malformed URL is bypassed');

// Navigation document is stored once under the scope URL.
assert(S.cacheKey('https://h/app/index.html', scope) === 'https://h/app/', 'index.html maps to scope key');
assert(S.cacheKey('https://h/app/?x=1', scope) === 'https://h/app/', 'query on root maps to scope key');
assert(S.cacheKey('https://h/app/js/a.js?v=2', scope) === 'https://h/app/js/a.js?v=2', 'versioned assets keep their query');

// Version cleanup keeps only the current shell and the content cache.
const stale = S.cachesToDelete(['rex-shell-a', 'rex-content-v1', 'rex-shell-b', 'rex-content-v0', 'other-app'], 'b');
assert(JSON.stringify(stale) === JSON.stringify(['rex-shell-a', 'rex-content-v0']), 'cachesToDelete: ' + stale);
assert(S.shellCacheName('b') === 'rex-shell-b', 'shell cache name carries build id');

// Shell URLs come from index.html script/link tags; CDN and inline references are ignored.
const html = fs.readFileSync('index.html', 'utf8');
const shell = S.extractShellUrls(html);
assert(shell.includes('js/vault-app.js?v=perf-20261204') || shell.some(url => url.startsWith('js/vault-app.js')), 'vault-app.js is precached');
assert(shell.some(url => url.startsWith('css/main.css')), 'main.css is precached');
assert(shell.some(url => url.startsWith('js/offline.js')), 'offline.js is precached');
assert(!shell.some(url => /^https?:/.test(url)), 'CDN script is not precached');
assert(new Set(shell).size === shell.length, 'shell URLs are unique');
assert(S.extractShellUrls('<script src="js/../x.js"></script><script src="/js/a.js"></script><a href="css/x.css?v=1&amp;b=2">').join() === 'css/x.css?v=1&b=2', 'unsafe or absolute paths are skipped');

// Only basic 200 responses are stored.
assert(S.shouldStore({ status: 200, type: 'basic' }), 'basic 200 stored');
assert(!S.shouldStore({ status: 200, type: 'opaque' }), 'opaque not stored');
assert(!S.shouldStore({ status: 404, type: 'basic' }), '404 not stored');
assert(!S.shouldStore({ status: 206, type: 'basic' }), 'partial not stored');
assert(!S.shouldStore(null), 'missing response not stored');

// Trimming keeps the newest unpinned entries and never evicts indexes/manifest.
const urls = ['https://h/app/indexes/questions.json', 'https://h/app/notes/a.md', 'https://h/app/notes/b.md', 'https://h/app/manifest.json', 'https://h/app/notes/c.md'];
assert(JSON.stringify(S.trimCandidates(urls, scope, 2)) === JSON.stringify(['https://h/app/notes/a.md']), 'trim oldest unpinned first');
assert(S.trimCandidates(urls, scope, 5).length === 0, 'no trim under the limit');

// sw.js wires the strategy: it must not bypass the bypass rule or cache anything cross-origin.
const sw = fs.readFileSync('sw.js', 'utf8');
assert(sw.includes("importScripts('js/sw-strategy.js')"), 'sw.js imports the strategy');
assert(/if \(category === 'bypass'\) return;/.test(sw), 'bypassed requests are not answered by the worker');
assert((sw.match(/__REX_BUILD_ID__/g) || []).length === 1, 'exactly one build token in sw.js');

// The strategy also loads as a classic worker script (importScripts) and exposes RexSwStrategy.
const ctx = { self: {}, URL };
vm.createContext(ctx);
vm.runInContext(fs.readFileSync('js/sw-strategy.js', 'utf8'), ctx);
assert(ctx.self.RexSwStrategy && typeof ctx.self.RexSwStrategy.classifyRequest === 'function', 'worker global is exposed');

console.log('sw strategy tests passed');
