const fs = require('fs');
const vm = require('vm');

const code = fs.readFileSync('js/note-renderer.js', 'utf8') + '\nglobalThis.NoteRenderer = NoteRenderer;';
const context = { console, window: { REX_PUBLICATION_BASE: 'dist/' } };
vm.createContext(context);
vm.runInContext(code, context);

function assert(condition, message) {
  if (!condition) throw new Error(message);
}

const raw = `---\nid: brain-abscess\n---\n# Brain abscess\n\n## Teaching Pearls\n\n- one\n1. two\n\n| A | B |\n| --- | --- |\n| 1 | 2 |\n\n> [!note] Callout\n> body\n\nA [[other-concept|link]], ![[brain.png]], $x^2$, and [source](https://example.com).\n\n[^1]: footnote\n==unknown==`;
const result = context.NoteRenderer.renderDocument(raw, {
  record: { embeds: [{ target: 'brain.png', resolvedPath: 'assets/abc-brain.png' }] },
});
assert(result.html.includes('<h2>Teaching Pearls</h2>'), 'unmapped headings should render');
assert(result.html.includes('<ul'), 'unordered lists should render');
assert(result.html.includes('<ol'), 'ordered lists should render');
assert(result.html.includes('<table'), 'tables should render');
assert(result.html.includes('note-callout'), 'callouts should render');
assert(result.html.includes('href="#/concept/other-concept"'), 'wikilinks should become internal links');
assert(result.html.includes('dist/assets/abc-brain.png'), 'resolved image embeds should render');
assert(result.html.includes('note-math'), 'math should render');
assert(result.html.includes('note-degraded'), 'unknown blocks should be explicit degraded content');
assert(result.warnings.length === 1, 'unknown block should produce one warning');
assert(!result.html.includes('<script>'), 'raw HTML must not execute');
const clinicalRaw = fs.readFileSync('vault/concepts/acute-mesenteric-ischemia.md', 'utf8');
const clinicalResult = context.NoteRenderer.renderDocument(clinicalRaw);
assert(!clinicalResult.html.includes('list from #交換'), 'Obsidian queries must not appear on the website');
assert(!clinicalResult.html.includes('<h2>考題</h2>'), 'query-only question headings should be hidden');
assert(!clinicalResult.html.includes('渲染提示'), 'a supported hidden query should not produce a warning');
assert(clinicalResult.html.includes('臨床重點') && clinicalResult.html.includes('2021-194'), 'clinical prose and real question content must remain');

const mixed = context.NoteRenderer.renderDocument('## 考題\n\n請先閱讀病例。\n\n```dataview\nlist from #交換\n```\n\n## 下一節\n保留正文');
assert(mixed.html.includes('<h2>考題</h2>') && mixed.html.includes('請先閱讀病例。'), 'question headings with actual content must remain');
assert(mixed.html.includes('<h2>下一節</h2>') && mixed.html.includes('保留正文'), 'content following a query must remain');
for (const fence of ['```dataview', '~~~dataviewjs']) {
  const hidden = context.NoteRenderer.renderDocument('## 考題\n' + fence + '\nquery code\n' + fence.slice(0, 3));
  assert(!hidden.html.trim() && hidden.warnings.length === 0, 'closed Dataview blocks should be omitted without warnings');
}
const unknownCode = context.NoteRenderer.renderDocument('```python\nprint("keep")\n```');
assert(unknownCode.html.includes('print') && unknownCode.warnings.length === 1, 'other fenced content must retain its fallback rendering');
const unclosedQuery = context.NoteRenderer.renderDocument('```dataview\n請勿遺失後續內容');
assert(unclosedQuery.html.includes('請勿遺失後續內容') && unclosedQuery.warnings.length === 1, 'unclosed fences must not silently discard content');
const quoted = context.NoteRenderer.renderDocument('正文\n> 引用\n>\n> - **重點**\n> - 第二點');
assert(quoted.html.includes('<blockquote') && quoted.html.includes('<ul') && quoted.html.includes('<strong>重點</strong>'), 'quoted paragraphs and lists must render as blocks');
assert(!quoted.html.includes('&gt;'), 'quote markers must not leak into prose');
const folded = context.NoteRenderer.renderDocument('> [!quote]- 出處\n> ## 判讀\n> - 重點\n>\n> ![[scan.png]]', {record:{embeds:[{target:'scan.png',resolvedPath:'assets/scan.png'}]},assetBase:''});
assert(folded.html.includes('<details') && !folded.html.includes(' open') && folded.html.includes('<summary>出處</summary>'), 'minus callouts should be collapsed with a clean title');
assert(folded.html.includes('<h2>判讀</h2>') && folded.html.includes('src="assets/scan.png"'), 'callout block content and images must render');
const expanded = context.NoteRenderer.renderDocument('> [!note]+ 提示\n> 內容');
assert(expanded.html.includes(' open') && !expanded.html.includes('+ 提示'), 'plus callouts should start expanded');
console.log('note renderer tests passed');

// Wikilinks must resolve against the published indexes: questions open as cards, concepts stay concept pages.
const linkIndexes = {
  questions: { entries: [{ id: '2018-419', sourcePath: 'questions/2018/2018-419.md' }] },
  concepts: { entries: [{ id: 'aspergilloma', sourcePath: 'concepts/aspergilloma.md' }] },
};
const linked = context.NoteRenderer.renderDocument('[[2018-419]] [[questions/2018/2018-419|題 419]] [[questions/2018/2018-419.md]] [[../questions/2018/2018-419|相對]] [[Aspergilloma|麴菌球]] [[concepts/aspergilloma|路徑概念]] [[aspergilloma#影像|段落]] [[not-published|缺]]', { linkIndexes });
assert(linked.html.includes('href="#/card?qid=2018-419">2018-419</a>'), 'bare question ids should open the question card');
assert(linked.html.includes('href="#/card?qid=2018-419">題 419</a>'), 'path-style question links should open the question card');
assert(!linked.html.includes('#/concept/2018-419') && !linked.html.includes('#/concept/questions'), 'question targets must not become concept links');
assert((linked.html.match(/#\/card\?qid=2018-419/g) || []).length === 4, '.md suffixed and relative question paths should resolve too');
assert(linked.html.includes('href="#/concept/aspergilloma">麴菌球</a>'), 'concept links should keep the concept route');
assert(linked.html.includes('href="#/concept/aspergilloma">路徑概念</a>'), 'path-style concept links should resolve to the concept id');
assert(linked.html.includes('href="#/concept/aspergilloma">段落</a>'), 'heading anchors should resolve to the concept');
assert(/class="note-wikilink note-wikilink-unresolved" href="#\/concept\/not-published"/.test(linked.html), 'unknown targets keep the legacy route and are marked unresolved');
context.NoteRenderer.setLinkIndexes(linkIndexes);
const configured = context.NoteRenderer.render('[[2018-419]] [[aspergilloma]]');
assert(configured.includes('#/card?qid=2018-419') && configured.includes('#/concept/aspergilloma'), 'configured indexes should apply without per-call options');
context.NoteRenderer.setLinkIndexes(null);
assert(context.NoteRenderer.render('[[2018-419]]').includes('href="#/concept/2018-419"'), 'without indexes the legacy behaviour is retained');
console.log('note renderer wikilink tests passed');

// Reviewed summary figures are labelled as AI illustrations below the image.
const aiCaption = 'AI 示意圖，非真實影像';
const reviewed = context.NoteRenderer.render('> [!info] Summary 圖・醫師已覆核（v2）\n> ![Summary 圖：腹部 Sarcoidosis](https://img-hosting.jieyu166.workers.dev/i/f0uggmc.png)\n> [開啟原尺寸圖片](https://img-hosting.jieyu166.workers.dev/i/f0uggmc.png)');
assert(reviewed.includes('<span class="note-ai-figure"><img class="note-image" src="https://img-hosting.jieyu166.workers.dev/i/f0uggmc.png"'), 'reviewed summary image is wrapped');
assert(reviewed.includes(`<small class="note-ai-caption">${aiCaption}</small></span>`), 'caption follows the image');
assert((reviewed.match(/note-ai-caption/g) || []).length === 1, 'link to the full-size image is not captioned');
const reviewedEmbed = context.NoteRenderer.render('> [!INFO] Summary 圖・醫師已覆核\n> ![[sum.png]]', { record: { embeds: [{ target: 'sum.png', resolvedPath: 'assets/sum.png' }] }, assetBase: '' });
assert(reviewedEmbed.includes('src="assets/sum.png"') && reviewedEmbed.includes(aiCaption), 'embedded reviewed summary image is captioned');
for (const plain of [
  '![一般圖](https://example.com/a.png)',
  '> [!info] 參考圖\n> ![x](https://example.com/a.png)',
  '> [!info] Summary 圖・待覆核\n> ![x](https://example.com/a.png)',
  '> [!note] Summary 圖・醫師已覆核\n> ![x](https://example.com/a.png)',
]) {
  assert(!context.NoteRenderer.render(plain).includes('note-ai-caption'), 'no caption outside reviewed summary callouts: ' + plain);
}
const after = context.NoteRenderer.render('> [!info] Summary 圖・醫師已覆核\n> ![a](https://example.com/a.png)\n\n![b](https://example.com/b.png)');
assert((after.match(/note-ai-caption/g) || []).length === 1, 'images after the callout are not captioned');
console.log('note renderer summary figure tests passed');
