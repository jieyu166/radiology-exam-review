const fs = require('fs');
const vm = require('vm');

const context = { console, window: {} };
vm.createContext(context);
for (const file of ['due-window', 'exam-pacing']) vm.runInContext(fs.readFileSync(`js/scheduler/${file}.js`, 'utf8'), context);
const P = context.window.RexScheduler.examPacing;

function assert(condition, message) {
  if (!condition) throw new Error(message);
}
function taipei(iso) { return Date.parse(iso + '+08:00'); }
const NOW = taipei('2026-12-04T09:00:00');
function pace(settings, unlearned, introducedToday, now) {
  return P.computePacing({ settings: Object.assign({ newPerDay: 20, dayStartHour: 4, autoNewPerDay: true }, settings), now: now || NOW, unlearned, introducedToday: introducedToday || 0 });
}

// ── normalizeExamDate ──
assert(P.normalizeExamDate('2027-06-01') === '2027-06-01', 'valid date kept');
assert(P.normalizeExamDate(' 2027-06-01 ') === '2027-06-01', 'trimmed');
assert(P.normalizeExamDate('2026-02-30') === '', 'impossible date rejected');
assert(P.normalizeExamDate('2028-02-29') === '2028-02-29', 'leap day accepted');
assert(P.normalizeExamDate('2027-6-1') === '' && P.normalizeExamDate('') === '' && P.normalizeExamDate(null) === '' && P.normalizeExamDate(20270601) === '', 'bad formats rejected');

// ── daysUntil ──
assert(P.daysUntil('2026-12-14', '2026-12-04') === 10, 'daysUntil 10');
assert(P.daysUntil('2026-12-04', '2026-12-04') === 0, 'exam day = 0');
assert(P.daysUntil('2026-12-01', '2026-12-04') === -3, 'past = negative');
assert(P.daysUntil('bad', '2026-12-04') === null, 'invalid → null');

// ── 正常 ──
let p = pace({ examDate: '2026-12-14' }, 1000);
assert(p.status === 'active' && p.daysLeft === 10 && p.perDay === 100 && p.effectiveNewPerDay === 100, 'normal pacing 1000/10');
assert(P.label(p) === '距考試 10 天，預計每日新卡 100 張', 'label: ' + P.label(p));
p = pace({ examDate: '2026-12-14' }, 1001);
assert(p.perDay === 101, 'ceil');

// ── 考試前一天：全部今天學完 ──
p = pace({ examDate: '2026-12-05' }, 37);
assert(p.status === 'active' && p.daysLeft === 1 && p.perDay === 37, 'day before exam');

// ── 考試當天、已過期 → expired，回到手動值 ──
p = pace({ examDate: '2026-12-04' }, 500);
assert(p.status === 'expired' && p.daysLeft === 0 && p.effectiveNewPerDay === 20 && p.perDay === null, 'exam day expired');
assert(P.label(p) === '考試日期已過', 'expired label');
p = pace({ examDate: '2026-12-01', newPerDay: 33 }, 500);
assert(p.status === 'expired' && p.daysLeft === -3 && p.effectiveNewPerDay === 33, 'past date expired, manual applies');

// ── 下限 5、上限 200 ──
p = pace({ examDate: '2027-12-04' }, 100);
assert(p.daysLeft === 365 && p.perDay === 5, 'lower bound 5');
p = pace({ examDate: '2026-12-06' }, 3000);
assert(p.daysLeft === 2 && p.perDay === 200, 'upper bound 200');
p = pace({ examDate: '2026-12-14' }, 0);
assert(p.status === 'active' && p.perDay === 0 && p.effectiveNewPerDay === 0, 'nothing left → 0, not lower bound');

// ── 未設日期／開關關閉／非法日期 ──
p = pace({ examDate: '' }, 500);
assert(p.status === 'no-date' && p.effectiveNewPerDay === 20 && P.label(p) === '', 'no date');
p = pace({ examDate: '2026-02-30' }, 500);
assert(p.status === 'no-date', 'invalid date treated as unset');
p = pace({ examDate: '2026-12-14', autoNewPerDay: false }, 1000);
assert(p.status === 'off' && p.effectiveNewPerDay === 20 && P.label(p) === '', 'toggle off');
p = P.computePacing({ settings: { examDate: '2026-12-14', autoNewPerDay: 'true' }, now: NOW, unlearned: 1000 });
assert(p.status === 'off', 'autoNewPerDay must be boolean true');
p = P.computePacing({ settings: { examDate: '2026-12-14', autoNewPerDay: false, newPerDay: 999 }, now: NOW, unlearned: 1 });
assert(p.effectiveNewPerDay === 200, 'manual clamped to 200');
assert(P.label(null) === '', 'label(null)');

// ── 今日已引入的新卡加回，數字當天穩定 ──
p = pace({ examDate: '2026-12-14' }, 900, 100);
assert(p.unlearned === 1000 && p.perDay === 100, 'introducedToday added back');

// ── 台北 04:00 日界 ──
p = pace({ examDate: '2026-12-06' }, 10, 0, taipei('2026-12-05T03:59:00'));
assert(p.dayKey === '2026-12-04' && p.daysLeft === 2, '03:59 still previous study day');
p = pace({ examDate: '2026-12-06' }, 10, 0, taipei('2026-12-05T04:00:00'));
assert(p.dayKey === '2026-12-05' && p.daysLeft === 1, '04:00 starts the new study day');
p = pace({ examDate: '2026-12-06', dayStartHour: 0 }, 10, 0, taipei('2026-12-05T00:30:00'));
assert(p.dayKey === '2026-12-05', 'dayStartHour 0 uses midnight');

// ── countUnlearned ──
const entries = [{ id: 'a' }, { id: 'b' }, { id: 'c', scorable: false }, { id: 'd' }, { id: 'e' }];
const cards = { b: { state: 2 }, d: { state: 0 }, e: { state: 1 } };
assert(P.countUnlearned(entries, cards) === 2, 'countUnlearned: no card or state 0, scorable only');
assert(P.countUnlearned([], {}) === 0 && P.countUnlearned(null, null) === 0, 'countUnlearned empty');

console.log('exam pacing tests passed');
