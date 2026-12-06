/* Read-only regression evidence. Successful exit means bugs were REPRODUCED,
 * not that the application is correct. No files or network are accessed beyond
 * reading the three JavaScript source files under this repository. */
'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const root = path.resolve(__dirname, '../..');
function load(context, filename, exportedName) {
  vm.runInContext(fs.readFileSync(path.join(root, 'js', filename), 'utf8') +
    `\nglobalThis.${exportedName} = ${exportedName};`, context);
}
async function main() {
  let checks = 0;
  const report = (name, evidence) => {
    checks++;
    console.log(`REPRODUCED ${checks}: ${name}\n  ${evidence}`);
  };
  const requested = [];
  const context = vm.createContext({ console, window: {}, fetch: async url => {
    requested.push(url);
    const missing = url.startsWith('dist/');
    return { ok: !missing, status: missing ? 404 : 200, json: async () => ({ entries: [] }) };
  } });
  load(context, 'content-store.js', 'ContentStore');
  load(context, 'note-renderer.js', 'NoteRenderer');
  load(context, 'vault-question-view.js', 'VaultQuestionView');
  await assert.rejects(context.ContentStore.loadIndexes(), /indexes\/concepts\.json \(404\)/);
  assert(requested.includes('manifest.json'));
  assert(!requested.includes('indexes/concepts.json'));
  report('root publication fallback race', 'manifest fallback succeeds, concurrent concept index 404 is not retried');

  const image = context.NoteRenderer.render('![[img.png]]', {
    record: { embeds: [{ target: 'img.png', resolvedPath: 'assets/hash-img.png' }] },
  });
  assert(image.includes('src="dist/assets/hash-img.png"'));
  report('image base differs from root publication', image);

  const link = context.NoteRenderer.render('[source](https://example.org/?a=1&b=2)');
  assert(link.includes('href="https://example.org/?a=1&amp;amp;b=2"'));
  report('URL query double escaping', link);

  const score = context.VaultQuestionView.scoreAnswers([
    { id: 'q', sr: { answerMode: 'all', acceptedAnswers: ['A', 'B'] } },
  ], { q: [] });
  assert.equal(score.wrong, 1);
  assert.equal(score.skipped, 0);
  report('empty multiple-answer selection counted wrong', JSON.stringify(score));

  const table = context.NoteRenderer.render('| DDx | Feature |\n|---|---|\n| [[brain-abscess|Abscess]] | DWI bright |');
  assert.equal((table.match(/<td>/g) || []).length, 3);
  assert(table.includes('<td>[[brain-abscess</td><td>Abscess]]</td>'));
  report('synthetic table wikilink alias splits a cell', '2 headers but 3 data cells; not confirmed in current vault tables');
  console.log(`checks=${checks}; REPRODUCED=${checks}; PRODUCT_HEALTH=NOT_VERIFIED`);
}
main().catch(error => { console.error('Reproduction assertion failed; source behavior may have changed:', error); process.exitCode = 1; });
