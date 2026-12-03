const fs = require('fs');
const vm = require('vm');

const context = { console, window: {} };
vm.createContext(context);
vm.runInContext(fs.readFileSync('js/scheduler/exam-insights.js', 'utf8'), context);
const X = context.window.RexScheduler.examInsights;

function assert(condition, message) {
  if (!condition) throw new Error(message);
}
function item(id, extra) {
  return Object.assign({ id, subspecialties: ['Neuro'], conceptIds: [], scorable: true, chosen: 'A', correct: true, expired: false }, extra || {});
}

// ── 0 題 ──
let r = X.summarizeExam({ items: [] });
assert(r.score.total === 0 && r.score.correct === 0 && r.score.pct === 0, 'empty exam score');
assert(r.bySubspecialty.length === 0 && r.byConcept.length === 0 && r.missed.length === 0, 'empty exam groups');
r = X.summarizeExam();
assert(r.score.total === 0, 'missing input tolerated');

// ── 全對 ──
r = X.summarizeExam({ items: [item('q1'), item('q2'), item('q3')] });
assert(r.score.total === 3 && r.score.correct === 3 && r.score.pct === 100 && r.missed.length === 0, 'all correct');
assert(r.bySubspecialty.length === 1 && r.bySubspecialty[0].pct === 100, 'all correct subspecialty');

// ── 全錯 ──
r = X.summarizeExam({ items: [item('q1', { correct: false }), item('q2', { correct: false, chosen: 'B' }), item('q3', { correct: false })] });
assert(r.score.total === 3 && r.score.correct === 0 && r.score.wrong === 3 && r.score.pct === 0, 'all wrong');
assert(r.missed.map(m => m.id).join(',') === 'q1,q2,q3' && r.missed.every(m => m.kind === 'wrong'), 'missed keeps exam order');
assert(r.missed[1].chosen === 'B', 'missed keeps chosen answer');

// ── 多次專科：每科計入 ──
r = X.summarizeExam({ items: [
  item('a', { subspecialties: ['Neuro', 'Head and Neck'], correct: true }),
  item('b', { subspecialties: ['Neuro'], correct: false }),
] });
const neuro = r.bySubspecialty.find(row => row.key === 'Neuro');
const hn = r.bySubspecialty.find(row => row.key === 'Head and Neck');
assert(neuro.total === 2 && neuro.correct === 1 && neuro.pct === 50, 'Neuro row 2/1/50');
assert(hn.total === 1 && hn.correct === 1 && hn.pct === 100, 'Head and Neck row 1/1/100');
assert(r.bySubspecialty[0].key === 'Neuro', 'rows sorted by accuracy ascending');
assert(r.score.total === 2, 'multi-subspecialty question counted once in total');

// ── 舊版單一字串次專科、無次專科 → 未分類 ──
r = X.summarizeExam({ items: [item('a', { subspecialties: 'Chest' }), item('b', { subspecialties: [] }), item('c', { subspecialties: null, correct: false })] });
assert(r.bySubspecialty.some(row => row.key === 'Chest' && row.total === 1), 'string subspecialty accepted');
const unc = r.bySubspecialty.find(row => row.key === X.UNCATEGORIZED);
assert(unc && unc.total === 2 && unc.correct === 1, 'uncategorised bucket');

// ── 不計分題不進分母 ──
r = X.summarizeExam({ items: [item('ok'), item('bad', { scorable: false, chosen: 'C', correct: false, conceptIds: ['x'] })] });
assert(r.score.total === 1 && r.score.correct === 1 && r.score.pct === 100 && r.score.unscored === 1, 'unscorable excluded from score');
assert(r.bySubspecialty.length === 1 && r.bySubspecialty[0].total === 1, 'unscorable excluded from subspecialty');
assert(r.missed.length === 0, 'unscorable never missed');

// ── 逾時、提早交卷未作答 ──
r = X.summarizeExam({ items: [item('q1'), item('q2', { chosen: null, correct: false, expired: true }), item('q3', { chosen: '', correct: false }), item('q4', { chosen: [], correct: false })] });
assert(r.score.total === 4 && r.score.correct === 1 && r.score.skipped === 3 && r.score.pct === 25, 'unanswered counted in total');
assert(r.missed.length === 3 && r.missed[0].id === 'q2' && r.missed[0].expired === true && r.missed[0].kind === 'skipped', 'expired is missed');
assert(r.missed[1].expired === false, 'blank (not expired) is missed too');
// expired flag wins even if a stale chosen value is present
r = X.summarizeExam({ items: [item('q1', { chosen: 'A', correct: true, expired: true })] });
assert(r.score.correct === 0 && r.missed.length === 1, 'expired answer never counts as correct');
// 2 scorable: 1 correct + 1 expired → 50
r = X.summarizeExam({ items: [item('q1'), item('q2', { chosen: null, correct: false, expired: true })] });
assert(r.score.pct === 50, '1 correct + 1 expired = 50%');

// ── 多選 all 題型：陣列作答 ──
r = X.summarizeExam({ items: [item('m', { chosen: ['A', 'C'], correct: true })] });
assert(r.score.correct === 1, 'array answers count as answered');

// ── 概念：題數 ≥2、正確率升冪、上限 10、名稱退回 id ──
r = X.summarizeExam({ items: [item('q1', { conceptIds: ['abpa', 'brain-abscess'] }), item('q2', { conceptIds: ['brain-abscess'], correct: false })], conceptNames: { abpa: 'ABPA' } });
assert(!r.byConcept.some(row => row.id === 'abpa'), 'concept with one question hidden');
assert(r.byConcept.length === 1 && r.byConcept[0].name === 'brain-abscess' && r.byConcept[0].pct === 50, 'name falls back to id');
r = X.summarizeExam({ items: [item('q1', { conceptIds: ['c1'] }), item('q2', { conceptIds: ['c1'] })], conceptNames: { c1: '  ' } });
assert(r.byConcept[0].name === 'c1', 'blank name falls back to id');
r = X.summarizeExam({ items: [item('q1', { conceptIds: ['c1'] }), item('q2', { conceptIds: ['c1'] })], conceptNames: { c1: 'Concept One' } });
assert(r.byConcept[0].name === 'Concept One', 'uses index name');

const many = [];
for (let i = 0; i < 12; i++) {
  const id = 'k' + String(i).padStart(2, '0');
  const pattern = i % 3; // 0 → 0%, 1 → 50%, 2 → 100%
  many.push(item(`${id}-a`, { conceptIds: [id], correct: pattern >= 1 }));
  many.push(item(`${id}-b`, { conceptIds: [id], correct: pattern === 2 }));
}
r = X.summarizeExam({ items: many });
assert(r.byConcept.length === 10, 'concept list capped at 10');
const firstFifty = r.byConcept.findIndex(row => row.pct === 50);
const lastZero = r.byConcept.map(row => row.pct).lastIndexOf(0);
assert(lastZero < firstFifty, 'every 0% concept precedes every 50% concept');
assert(r.byConcept.slice(0, 4).every(row => row.pct === 0) && r.byConcept[0].id === 'k00', 'ties ordered by id');
// count desc tie-break
r = X.summarizeExam({ items: [item('a', { conceptIds: ['small'], correct: false }), item('b', { conceptIds: ['small'], correct: false }), item('c', { conceptIds: ['big'], correct: false }), item('d', { conceptIds: ['big'], correct: false }), item('e', { conceptIds: ['big'], correct: false })] });
assert(r.byConcept[0].id === 'big', 'equal accuracy → more questions first');
// unscorable questions do not count toward concept threshold
r = X.summarizeExam({ items: [item('a', { conceptIds: ['z'] }), item('b', { conceptIds: ['z'], scorable: false })] });
assert(r.byConcept.length === 0, 'unscorable question does not count toward concept threshold');

// ── suggestConcepts ──
const concepts = [
  { id: 'lung-abscess', name: 'Lung abscess', aliases: ['pulmonary abscess'] },
  { id: 'brain-abscess', name: 'Brain abscess' },
  { id: 'abpa', name: 'ABPA' },
  { id: 'no-name-concept' },
  { id: 'moyamoya', name: 'Moyamoya disease', aliases: ['puff of smoke'] },
];
let s = X.suggestConcepts(concepts, 'ab');
assert(s.map(x => x.name).join('|') === 'ABPA|Brain abscess|Lung abscess', 'ranking: ' + s.map(x => x.name).join('|'));
s = X.suggestConcepts(concepts, 'ABSC');
assert(s.length === 2 && s.every(x => x.matched === 'id'), 'case-insensitive id match');
s = X.suggestConcepts(concepts, 'smoke');
assert(s.length === 1 && s[0].id === 'moyamoya' && s[0].matched === 'alias', 'alias match');
s = X.suggestConcepts(concepts, 'Moyamoya dis');
assert(s.length === 1 && s[0].matched === 'name', 'name match with space');
s = X.suggestConcepts(concepts, 'no-name');
assert(s[0].name === 'no-name-concept', 'missing name falls back to id');
s = X.suggestConcepts(concepts, 'abscess', { exclude: ['brain-abscess'] });
assert(s.length === 1 && s[0].id === 'lung-abscess', 'exclude selected');
assert(X.suggestConcepts(concepts, '   ').length === 0 && X.suggestConcepts(concepts, '').length === 0, 'empty query → nothing');
const bulk = [];
for (let i = 0; i < 30; i++) bulk.push({ id: 'x-' + i, name: 'X ' + i });
assert(X.suggestConcepts(bulk, 'x').length === 8, 'default limit 8');
assert(X.suggestConcepts(bulk, 'x', { limit: 3 }).length === 3, 'custom limit');
assert(X.suggestConcepts(null, 'x').length === 0, 'null concepts tolerated');

console.log('exam insights tests passed');
