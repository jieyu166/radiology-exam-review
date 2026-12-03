const fs = require('fs');
const vm = require('vm');

const code = fs.readFileSync('js/content-store.js', 'utf8') + '\nglobalThis.ContentStore = ContentStore;';
const calls = [];
const payloads = {
  'dist/manifest.json': { entries: [{ id: 'brain-abscess', kind: 'concept', recordPath: 'records/concept/brain-abscess.json', rawPath: 'notes/concepts/brain-abscess.md' }] },
  'dist/indexes/concepts.json': { entries: [{ id: 'brain-abscess', kind: 'concept' }] },
  'dist/indexes/questions.json': { entries: [] },
  'dist/indexes/relations.json': { entries: [] },
  'dist/indexes/search.json': { entries: [{ id: 'brain-abscess', kind: 'concept', title: 'Brain abscess' }] },
  'dist/records/concept/brain-abscess.json': { id: 'brain-abscess', kind: 'concept', rawPath: 'notes/concepts/brain-abscess.md' },
  'dist/notes/concepts/brain-abscess.md': '# Brain abscess\n\n## Teaching Pearls\n',
};
const context = {
  console,
  window: { REX_PUBLICATION_BASE: 'dist/' },
  fetch: async (url) => {
    calls.push(url);
    if (!(url in payloads)) return { ok: false, status: 404, json: async () => ({}), text: async () => '' };
    const value = payloads[url];
    return { ok: true, status: 200, json: async () => value, text: async () => value };
  },
};
vm.createContext(context);
vm.runInContext(code, context);

function assert(condition, message) {
  if (!condition) throw new Error(message);
}

(async () => {
  const note = await context.ContentStore.getConcept('brain-abscess');
  assert(note.record.id === 'brain-abscess', 'selected concept record should load');
  assert(note.raw.includes('Teaching Pearls'), 'selected raw note should load');
  assert(calls.filter(url => url.includes('/notes/')).length === 1, 'only selected raw note should load');
  assert(calls.filter(url => url.includes('/records/')).length === 1, 'only selected record should load');
  assert(!calls.some(url => url.includes('data/')), 'legacy data JSON must not be requested');
  // Pages uploads the contents of dist at the site root. The loader's 404
  // fallback and the renderer must agree on that same publication directory.
  for (const prefix of ['dist/', '']) {
    const deployed = {};
    for (const [path, value] of Object.entries(payloads)) deployed[prefix + path.slice(5)] = value;
    deployed[prefix + 'records/concept/brain-abscess.json'] = {
      id: 'brain-abscess', kind: 'concept', rawPath: 'notes/concepts/brain-abscess.md',
      embeds: [{ target: 'brain.png', resolvedPath: 'assets/abc-brain.png' }],
    };
    deployed[prefix + 'notes/concepts/brain-abscess.md'] = '![[brain.png]]';
    deployed[prefix + 'assets/abc-brain.png'] = 'image bytes';
    const site = { console, window: {}, fetch: async url => ({
      ok: url in deployed, status: url in deployed ? 200 : 404,
      json: async () => deployed[url], text: async () => deployed[url],
    }) };
    vm.createContext(site);
    vm.runInContext(code, site);
    vm.runInContext(fs.readFileSync('js/note-renderer.js', 'utf8') + '\nglobalThis.NoteRenderer = NoteRenderer;', site);
    const loaded = await site.ContentStore.getConcept('brain-abscess');
    const html = site.NoteRenderer.render(loaded.raw, { record: loaded.record });
    const imageUrl = html.match(/src="([^"]+)"/)[1];
    assert((await site.fetch(imageUrl)).ok, 'rendered image must exist in ' + (prefix || 'root') + ' deployment: ' + imageUrl);
    assert(imageUrl === prefix + 'assets/abc-brain.png', 'image URL must follow the resolved publication base');
    assert(site.NoteRenderer.render('![remote](https://example.com/a.png)').includes('src="https://example.com/a.png"'), 'external image URL must remain unchanged');
  }
  // First load only needs questions/concepts/relations; entries carry their own paths,
  // so manifest.json and search.json stay unrequested until something needs them.
  {
    const lazyCalls = [];
    const lazyPayloads = {
      'indexes/concepts.json': { entries: [{ id: 'brain-abscess', kind: 'concept', recordPath: 'records/concept/brain-abscess.json', rawPath: 'notes/concepts/brain-abscess.md' }] },
      'indexes/questions.json': { entries: [{ id: '2016-001', kind: 'question', recordPath: 'records/question/2016-001.json', rawPath: 'notes/questions/2016/2016-001.md' }] },
      'indexes/relations.json': { entries: [] },
      'indexes/search.json': { entries: [{ id: 'brain-abscess', kind: 'concept', title: 'Brain abscess' }] },
      'records/concept/brain-abscess.json': { id: 'brain-abscess' },
      'notes/concepts/brain-abscess.md': '# Brain abscess',
      'records/question/2016-001.json': { id: '2016-001' },
      'notes/questions/2016/2016-001.md': '# Q1',
    };
    const options = [];
    const lazy = {
      console,
      window: {},
      document: { querySelector: selector => selector === 'meta[name="rex-publication-base"]' ? { getAttribute: () => '' } : null },
      fetch: async (url, init) => {
        lazyCalls.push(url);
        options.push(init);
        const ok = url in lazyPayloads;
        return { ok, status: ok ? 200 : 404, json: async () => lazyPayloads[url], text: async () => lazyPayloads[url] };
      },
    };
    vm.createContext(lazy);
    vm.runInContext(code, lazy);
    const indexes = await lazy.ContentStore.loadIndexes();
    assert(indexes.questions && indexes.concepts && indexes.relations, 'first load exposes questions, concepts and relations');
    assert(!('manifest' in indexes) && !('search' in indexes), 'first load must not carry manifest or search');
    assert((await lazy.ContentStore.getConcept('brain-abscess')).raw.includes('Brain abscess'), 'concept resolves from index entry paths');
    assert((await lazy.ContentStore.getQuestion('2016-001')).record.id === '2016-001', 'question resolves from index entry paths');
    assert(await lazy.ContentStore.getConcept('missing-concept') === null, 'unknown id returns null');
    assert(!lazyCalls.includes('manifest.json'), 'manifest.json must not be requested: ' + lazyCalls.join(','));
    assert(!lazyCalls.includes('indexes/search.json'), 'search index must be lazy');
    assert(lazyCalls.every(url => !url.startsWith('dist/')), 'meta base "" must not probe dist/');
    assert(options.every(init => init && init.cache === 'no-cache'), 'publication requests revalidate with no-cache');
    const hits = await lazy.ContentStore.search('abscess');
    assert(hits.length === 1 && lazyCalls.filter(url => url === 'indexes/search.json').length === 1, 'search() loads search index once on demand');
    await lazy.ContentStore.search('brain');
    assert(lazyCalls.filter(url => url === 'indexes/search.json').length === 1, 'search index is memoised');
  }
  console.log('content store lazy-load tests passed');
})().catch(error => { console.error(error); process.exitCode = 1; });
