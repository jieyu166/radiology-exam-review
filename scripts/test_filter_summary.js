const fs = require('fs');
const vm = require('vm');

const context = { console };
vm.createContext(context);
vm.runInContext(fs.readFileSync('js/filter-summary.js', 'utf8') + '\nglobalThis.FilterSummary = FilterSummary;', context);
const FS = context.FilterSummary;

function assert(condition, message) {
  if (!condition) throw new Error(message);
}

function check(filters, text, count) {
  const result = FS.describe(filters);
  assert(result.text === text, `text for ${JSON.stringify(filters)}: expected ${text}, got ${result.text}`);
  assert(result.activeCount === count, `count for ${JSON.stringify(filters)}: expected ${count}, got ${result.activeCount}`);
}

// spec example table (mobile-responsive-layout: Filter bar collapses into a summary row)
check({ year: '', sub: '', checked: false, starred: false, wrong: false }, '全部年份・全部次專科', 0);
check({ year: '2020', sub: '', checked: false, starred: false, wrong: false }, '2020 年・全部次專科', 1);
check({ year: '', sub: 'H&N', checked: true, starred: false, wrong: false }, '全部年份・H&N・已確認', 2);
check({ year: '2018', sub: 'NR', checked: true, starred: true, wrong: true }, '2018 年・NR・已確認・收藏・最近答錯', 5);

// robustness
check(undefined, '全部年份・全部次專科', 0);
check({ year: 2016 }, '2016 年・全部次專科', 1);
check({ year: '  ', sub: null, checked: 'yes' }, '全部年份・全部次專科', 0);
check({ starred: true }, '全部年份・全部次專科・收藏', 1);
assert(FS.SEPARATOR === '・', 'separator exported');

console.log('filter summary tests passed');
