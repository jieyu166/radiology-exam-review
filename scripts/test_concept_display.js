// Concept display names / summaries and redundant concept-line cleanup (change error-reports-and-concept-names).
const fs = require('fs');
const vm = require('vm');

const context = { console };
vm.createContext(context);
vm.runInContext(fs.readFileSync('js/concept-display.js', 'utf8') + '\nglobalThis.ConceptDisplay = ConceptDisplay;', context);
const CD = context.ConceptDisplay;

function assert(condition, message) {
  if (!condition) throw new Error(message);
}

// lookup + display name
const lookup = CD.buildLookup({ entries: [
  { id: 'upj-obstruction', name: 'Ureteropelvic junction obstruction', summary: '擴張不等於阻塞。' },
  { id: 'lam', name: 'Lymphangioleiomyomatosis (LAM)' },
  { name: 'no id' },
] });
assert(lookup.size === 2, 'entries without id are skipped');
assert(CD.displayName(lookup, 'UPJ-Obstruction') === 'Ureteropelvic junction obstruction', 'lookup is case-insensitive');
assert(CD.displayName(lookup, 'missing') === 'missing', 'unknown id falls back to the id');
assert(CD.displayName(null, 'x') === 'x', 'no lookup falls back to the id');
assert(CD.buildLookup([{ id: 'a', name: 'A' }]).get('a').name === 'A', 'accepts a bare entries array');
assert(CD.buildLookup({ concepts: { entries: [{ id: 'b' }] } }).get('b').name === 'b', 'accepts the indexes object; name defaults to id');
assert(CD.buildLookup(null).size === 0, 'null source gives an empty lookup');

// related concepts: dedupe in first-seen order, summary only from the index
const related = CD.relatedConcepts(['lam', 'upj-obstruction', 'LAM', '', null, 'unknown'], lookup);
assert(JSON.stringify(related.map(item => item.id)) === JSON.stringify(['lam', 'upj-obstruction', 'unknown']), 'dedupe keeps first-seen order: ' + JSON.stringify(related));
assert(related[0].summary === '' && related[1].summary === '擴張不等於阻塞。' && related[2].known === false && related[2].name === 'unknown', 'related concept fields');
assert(CD.relatedConcepts(undefined, lookup).length === 0, 'missing ids give no concepts');

// redundant concept lines in the explanation
const back = [
  '**Ans: D**',
  '(D) 正確：crossing vessel 影響 endopyelotomy。',
  '概念：[[upj-obstruction]]',
  '',
  '',
  '## 概念',
  '![[upj-obstruction]]',
].join('\n');
const cleaned = CD.stripRedundantConceptLines(back);
assert(cleaned === '**Ans: D**\n(D) 正確：crossing vessel 影響 endopyelotomy。', 'label line and embed-only section removed: ' + JSON.stringify(cleaned));

const variants = [
  ['相關概念：[[lam]]、[[plch]]', ''],
  ['**概念**：[[lam]], [[ipf]]', ''],
  ['概念: [[lam|LAM]]', ''],
  ['概念：[[lam]] 是重點', '概念：[[lam]] 是重點'],
  ['本題概念：[[lam]]', '本題概念：[[lam]]'],
];
for (const [input, expected] of variants) {
  assert(CD.stripRedundantConceptLines(input) === expected, `label variant ${input} -> ${JSON.stringify(CD.stripRedundantConceptLines(input))}`);
}
const multi = '## 概念\n![[lam]]\n![[plch]] ![[ipf]]\n\n## 參考\n- ref';
assert(CD.stripRedundantConceptLines(multi) === '## 參考\n- ref', 'embed-only section with several embeds removed, next section kept');
const withImage = '## 概念\n![[lam]]\n![[lam-ct.png]]';
assert(CD.stripRedundantConceptLines(withImage) === withImage, 'section with an image embed is kept');
const withText = '## 相關概念\n![[lam]]\n補充說明文字';
assert(CD.stripRedundantConceptLines(withText) === withText, 'section with prose is kept');
const empty = 'Body\n### 概念\n\n';
assert(CD.stripRedundantConceptLines(empty) === 'Body', 'empty concept heading removed');
const otherHeading = '## 概念整理\n![[lam]]';
assert(CD.stripRedundantConceptLines(otherHeading) === otherHeading, 'only an exact 概念/相關概念 heading is collapsed');
assert(CD.stripRedundantConceptLines(null) === '', 'null text');

// leading title of a concept note
const raw = '---\nname: upj-obstruction\n---\n\n# upj-obstruction\n\n**Lead.**\n# upj-obstruction again';
const stripped = CD.stripLeadingTitle(raw, 'upj-obstruction', 'Ureteropelvic junction obstruction');
assert(stripped.split('\n').length === raw.split('\n').length, 'line count preserved');
assert(!/^# upj-obstruction$/m.test(stripped) && stripped.includes('# upj-obstruction again'), 'only the first matching H1 is blanked: ' + JSON.stringify(stripped));
assert(CD.stripLeadingTitle('# Ureteropelvic Junction Obstruction\nBody', 'upj-obstruction', 'Ureteropelvic junction obstruction') === '\nBody', 'H1 equal to the display name (case-insensitive) is blanked');
const keep = '# A different title\nBody';
assert(CD.stripLeadingTitle(keep, 'upj-obstruction', 'UPJ') === keep, 'different H1 is kept');
const notFirst = 'Intro\n# upj-obstruction';
assert(CD.stripLeadingTitle(notFirst, 'upj-obstruction', '') === notFirst, 'H1 that is not the first content line is kept');
assert(CD.stripLeadingTitle('## upj-obstruction', 'upj-obstruction', '') === '## upj-obstruction', 'only level-1 headings are considered');

console.log('concept display tests passed');
