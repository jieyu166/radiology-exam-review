// Publication base resolution: deployment marker decides the path, no 404 probing.
const fs = require('fs');
const vm = require('vm');

const code = fs.readFileSync('js/content-store.js', 'utf8') + '\nglobalThis.ContentStore = ContentStore;';

function assert(condition, message) {
  if (!condition) throw new Error(message);
}

function load(windowValue, metaContent, files) {
  const calls = [];
  const context = {
    console,
    window: windowValue,
    document: {
      querySelector: selector => (selector === 'meta[name="rex-publication-base"]' && metaContent !== null)
        ? { getAttribute: name => (name === 'content' ? metaContent : null) } : null,
    },
    fetch: async url => {
      calls.push(url);
      const ok = files.includes(url);
      return { ok, status: ok ? 200 : 404, json: async () => ({ entries: [] }), text: async () => '' };
    },
  };
  vm.createContext(context);
  vm.runInContext(code, context);
  return { store: context.ContentStore, calls };
}

const { store } = load({}, null, []);
const cases = [
  [{ configured: 'cdn/', meta: '' }, 'cdn/', false],
  [{ configured: undefined, meta: '' }, '', false],
  [{ configured: undefined, meta: 'dist/' }, 'dist/', false],
  [{ configured: undefined, meta: null }, 'dist/', true],
  [{ configured: '  ', meta: 'dist' }, 'dist/', false],
  [{ configured: '\\pub\\', meta: null }, 'pub/', false],
];
for (const [input, base, fallback] of cases) {
  const result = store.resolvePublicationBase(input);
  assert(result.base === base, `base for ${JSON.stringify(input)} should be "${base}", got "${result.base}"`);
  assert(result.allowFallback === fallback, `fallback for ${JSON.stringify(input)} should be ${fallback}`);
}

const indexFiles = ['indexes/concepts.json', 'indexes/questions.json', 'indexes/relations.json'];

(async () => {
  // Pages / server rooted at dist: built index.html carries content="".
  const pages = load({}, '', indexFiles);
  await pages.store.loadIndexes();
  assert(pages.calls.length === 3 && pages.calls.every(url => indexFiles.includes(url)), 'Pages shape requests root indexes only: ' + pages.calls);

  // Server rooted at the repository: source index.html carries content="dist/".
  const repo = load({}, 'dist/', indexFiles.map(f => 'dist/' + f));
  await repo.store.loadIndexes();
  assert(repo.calls.length === 3 && repo.calls.every(url => url.startsWith('dist/')), 'repo-root shape requests dist/ indexes only: ' + repo.calls);

  // A marker means a 404 is a real error, not a cue to probe another base.
  const strict = load({}, 'dist/', indexFiles);
  let failed = false;
  try { await strict.store.loadIndexes(); } catch (error) { failed = /404/.test(error.message); }
  assert(failed, 'missing file under a declared base must fail');
  assert(strict.calls.every(url => url.startsWith('dist/')), 'declared base must not retry at root: ' + strict.calls);

  // No marker at all (legacy page): keep the dist/ -> root probe.
  const legacy = load({}, null, indexFiles);
  await legacy.store.loadIndexes();
  assert(legacy.store.getPublicationBase() === '', 'legacy probe settles on the root');

  // Explicit window setting wins over the meta tag.
  const explicit = load({ REX_PUBLICATION_BASE: 'cdn' }, '', indexFiles.map(f => 'cdn/' + f));
  await explicit.store.loadIndexes();
  assert(explicit.calls.every(url => url.startsWith('cdn/')), 'window.REX_PUBLICATION_BASE wins: ' + explicit.calls);

  assert(pages.store.getPublicationBase() === '' && repo.store.getPublicationBase() === 'dist/', 'getPublicationBase mirrors the resolution');
  console.log('publication path tests passed');
})().catch(error => { console.error(error); process.exitCode = 1; });
