const fs = require('fs');
const vm = require('vm');

const context = { console };
vm.createContext(context);
vm.runInContext(fs.readFileSync('js/list-search.js', 'utf8') + '\nglobalThis.ListSearch = ListSearch;', context);
const LS = context.ListSearch;

function assert(condition, message) {
  if (!condition) throw new Error(message);
}
const json = value => JSON.stringify(value);

// ── tokenize ──
assert(json(LS.tokenize('  DBT　錯 ')) === json(['dbt', '錯']), 'full-width space splits terms and lower-cases');
assert(json(LS.tokenize('')) === '[]' && json(LS.tokenize(null)) === '[]', 'empty query → no terms');
assert(json(LS.tokenize('UPJ   Obstruction')) === json(['upj', 'obstruction']), 'collapses runs of spaces');

// ── haystack + matches (spec example table) ──
const entry = { id: '2016-001', years: [2016], subspecialty: ['ABD', 'PED'], conceptIds: ['upj-obstruction'] };
const text = {
  id: '2016-001',
  stem: 'Concerning congenital ureteropelvic junction (UPJ) obstruction, which one of the following is TRUE?',
  options: [
    { letter: 'A', text: 'It is an uncommon cause of hydronephrosis in children.' },
    { letter: 'B', text: 'Urinary tract infection is the most common presentation.' },
  ],
};
const hay = LS.buildHaystack(entry, text, ['Ureteropelvic junction obstruction']);
assert(hay === hay.toLowerCase(), 'haystack is lower-cased');
assert(hay.includes('2016-001') && hay.includes('abd') && hay.includes('upj-obstruction') && hay.includes('hydronephrosis'), 'haystack covers id, sub, concept id, options');
assert(LS.matches(hay, LS.tokenize('upj obstruction')), 'AND of two present terms');
assert(!LS.matches(hay, LS.tokenize('upj kidney')), 'missing term fails AND');
assert(LS.matches(hay, LS.tokenize('')), 'empty query matches everything');
assert(LS.matches(hay, LS.tokenize('HYDRONEPHROSIS Children')), 'case-insensitive, options searched');
assert(!LS.matches(LS.buildHaystack(entry, null, []), LS.tokenize('hydronephrosis')), 'without text index only index fields match');
const zh = LS.buildHaystack({ id: '2020-010' }, { stem: '下列 DBT 何者為錯?', options: [] }, []);
assert(LS.matches(zh, LS.tokenize('  dbt　錯 ')), 'Chinese + English terms with full-width space');
assert(LS.matches(LS.buildHaystack({ id: 'x', subspecialty: 'NR' }, null, null), ['nr']), 'string subspecialty accepted');

// ── highlight ──
const hl = LS.highlight('Tomosynthesis tomo', ['tomo', 'synthesis']);
assert(json(hl) === json([{ text: 'Tomosynthesis', hit: true }, { text: ' ', hit: false }, { text: 'tomo', hit: true }]), 'adjacent/overlapping hits merge: ' + json(hl));

// ── snippet ──
const stemSnippet = LS.snippet(text, ['upj']);
const stemHtml = LS.segmentsToHtml(stemSnippet);
assert(stemHtml.includes('<mark>UPJ</mark>'), 'stem hit marked with original case: ' + stemHtml);
assert(text.stem.length <= 100 ? stemSnippet[0].text !== '…' : stemSnippet[0].text === '…', 'window that fits the stem has no leading ellipsis');
const visible = stemSnippet.map(s => s.text).join('');
assert(visible.replace(/…/g, '').length <= 100, 'snippet window ≤ 100 characters');
const optionSnippet = LS.snippet(text, ['infection']);
assert(optionSnippet[0].text === '(B) ', 'option-only hit starts with option letter');
assert(LS.segmentsToHtml(optionSnippet).includes('<mark>infection</mark>'), 'option hit marked');
assert(LS.snippet(text, ['kidney']) === null, 'no text hit → null');
assert(LS.snippet(text, []) === null && LS.snippet(null, ['x']) === null, 'no terms / no text → null');
const short = LS.snippet({ stem: '何者為錯?', options: [] }, ['何者為錯']);
assert(LS.segmentsToHtml(short) === '<mark>何者為錯</mark>?', 'short stem has no ellipsis: ' + LS.segmentsToHtml(short));
const long = 'x'.repeat(200) + 'needle' + 'y'.repeat(200);
const longSnippet = LS.snippet({ stem: long, options: [] }, ['needle']);
assert(longSnippet[0].text === '…' && longSnippet[longSnippet.length - 1].text === '…', 'both ends cut');
const tail = LS.snippet({ stem: 'a'.repeat(150) + 'end', options: [] }, ['end']);
assert(tail[tail.length - 1].hit === true && tail.map(s => s.text).join('').length === 101, 'window shifts left at the end of text');

// ── escaping ──
const xss = LS.segmentsToHtml(LS.highlight('<img src=x onerror=alert(1)> & "q"', ['img']));
assert(!xss.includes('<img') && xss.includes('&lt;<mark>img</mark>') && xss.includes('&amp;') && xss.includes('&quot;'), 'HTML escaped: ' + xss);
assert(LS.segmentsToHtml([{ text: '<b>', hit: true }], v => `[${v}]`) === '<mark>[<b>]</mark>', 'custom escaper used');

// ── preview ──
assert(LS.stemPreview('short stem') === 'short stem', 'short stem unchanged');
assert(LS.stemPreview('a'.repeat(81)) === 'a'.repeat(80) + '…', 'truncate at 80 with ellipsis');
assert(LS.stemPreview('a  b\nc', 80) === 'a b c', 'whitespace collapsed');
assert(LS.stemPreview(null) === '', 'null stem → empty');

// ── paging (spec example table) ──
assert(LS.PAGE_SIZE === 50, 'page size 50');
assert(LS.nextShown(3009, 0) === 50, '3009/0 → 50');
assert(LS.nextShown(3009, 3000) === 3009, '3009/3000 → 3009');
assert(LS.nextShown(30, 0) === 30, '30/0 → 30');
assert(LS.nextShown(0, 0) === 0, '0/0 → 0');
assert(LS.nextShown(100, 50, 10) === 60, 'custom page size');

// Old ids of merged duplicates still find the surviving card.
const merged = LS.buildHaystack({ id: '2016-001', repeatedAs: ['2016-190', '2018-433'], years: ['2016', '2018'] }, null, []);
assert(LS.matches(merged, LS.tokenize('2018-433')), 'search by merged old id');
assert(!LS.matches(LS.buildHaystack({ id: '2016-002' }, null, []), LS.tokenize('2018-433')), 'unrelated card does not match old id');

console.log('list search tests passed');
