// Explanation review badge on revealed question cards (change content-review-signals).
const fs = require('fs');
const vm = require('vm');

const code = fs.readFileSync('js/question-timer.js', 'utf8') + '\nglobalThis.QuestionTimer = QuestionTimer;\n'
  + fs.readFileSync('js/note-renderer.js', 'utf8') + '\nglobalThis.NoteRenderer = NoteRenderer;\n'
  + fs.readFileSync('js/vault-question-view.js', 'utf8') + '\nglobalThis.VaultQuestionView = VaultQuestionView;';
const context = { console, window: { REX_PUBLICATION_BASE: 'dist/' } };
vm.createContext(context);
vm.runInContext(code, context);
const View = context.VaultQuestionView;

function assert(condition, message) {
  if (!condition) throw new Error(message);
}

const UNREVIEWED = 'AI 詳解・未覆核';
const REVIEWED = '醫師已覆核';

function makeNote(frontmatter, extraSr) {
  return {
    record: {
      id: '2016-001', sourceSha256: 'source-hash', embeds: [], frontmatter,
      sr: Object.assign({
        front: { startLine: 1, endLine: 7 },
        back: { startLine: 9, endLine: 11 },
        options: [
          { letter: 'A', startLine: 3, endLine: 3 }, { letter: 'B', startLine: 4, endLine: 4 },
          { letter: 'C', startLine: 5, endLine: 5 }, { letter: 'D', startLine: 6, endLine: 6 },
          { letter: 'E', startLine: 7, endLine: 7 },
        ],
        correctAnswer: 'B', acceptedAnswers: ['B'], answerMode: 'single', answerStatus: 'confirmed', conceptIds: [],
      }, extraSr || {}),
    },
    raw: 'Question text\n\n(A) One\n(B) Two\n(C) Three\n(D) Four\n(E) Five\n??\n**Ans: B**\nExplanation body\n',
  };
}

// Unchecked explanation shows the AI badge after reveal, before the explanation body.
{
  const html = View.renderHtml(makeNote({ checked: false }), { selected: 'B', revealed: true });
  assert(html.includes(UNREVIEWED), 'unchecked explanation shows AI badge');
  assert(!html.includes(`>${REVIEWED}<`), 'unchecked explanation does not show reviewed label');
  assert(html.includes('vault-explanation-status unreviewed'), 'unreviewed class present');
  const back = html.slice(html.indexOf('vault-question-back'));
  assert(back.indexOf(UNREVIEWED) > back.indexOf('答案：B'), 'badge follows answer badge');
  assert(back.indexOf(UNREVIEWED) < back.indexOf('Explanation body'), 'badge precedes explanation body');
}

// Missing checked field is treated as unreviewed.
{
  const html = View.renderHtml(makeNote({}), { selected: 'B', revealed: true });
  assert(html.includes(UNREVIEWED), 'missing checked shows AI badge');
  const noFrontmatter = makeNote(undefined);
  delete noFrontmatter.record.frontmatter;
  assert(View.renderHtml(noFrontmatter, { selected: 'B', revealed: true }).includes(UNREVIEWED), 'missing frontmatter shows AI badge');
}

// checked: true shows the reviewed label only.
{
  const html = View.renderHtml(makeNote({ checked: true }), { selected: 'B', revealed: true });
  assert(html.includes(REVIEWED) && html.includes('vault-explanation-status reviewed'), 'checked explanation shows reviewed label');
  assert(!html.includes(UNREVIEWED), 'checked explanation hides AI badge');
}

// Before reveal no status label is rendered.
{
  const html = View.renderHtml(makeNote({ checked: false }), { selected: '', revealed: false });
  assert(!html.includes(UNREVIEWED) && !html.includes('vault-explanation-status'), 'no badge before reveal');
}

// Unresolved answers still show the explanation status after reveal, with the reference after it.
{
  const html = View.renderHtml(makeNote({ checked: false }, { answerStatus: 'unresolved', answerMode: 'none', scorable: false, acceptedAnswers: [], correctAnswer: null, reference: 'AJR 2008' }), { selected: 'A', revealed: true });
  assert(html.includes(UNREVIEWED), 'unresolved question shows AI badge');
  assert(html.indexOf(UNREVIEWED) < html.indexOf('參考來源：AJR 2008'), 'badge precedes reference block');
}

// Decision table for checked values.
const cases = [
  [true, true], ['true', true], ['TRUE', true], [' True ', true],
  [false, false], ['false', false], [undefined, false], [null, false], [1, false], ['yes', false],
];
for (const [value, expected] of cases) {
  assert(View.isExplanationReviewed({ frontmatter: { checked: value } }) === expected, `checked=${String(value)} → ${expected}`);
}
assert(View.isExplanationReviewed(null) === false, 'null record is unreviewed');

// Merged duplicates: repeatedAs shows a "重複出題" line before the stem, even before reveal.
{
  const html = View.renderHtml(makeNote({ checked: false, repeatedAs: ['2016-190', '2018-433'] }), { revealed: false });
  assert(html.includes('重複出題 3 次：2016-001、2016-190、2018-433'), 'repeat line lists own id then merged ids');
  assert(html.indexOf('vault-question-repeat') < html.indexOf('vault-question-front'), 'repeat line precedes the stem');
  const single = View.renderHtml(makeNote({ checked: false, repeatedAs: '2018-433' }), { revealed: false });
  assert(single.includes('重複出題 2 次：2016-001、2018-433'), 'scalar repeatedAs accepted');
  for (const none of [undefined, [], '', null]) {
    assert(!View.renderHtml(makeNote({ checked: false, repeatedAs: none }), { revealed: false }).includes('vault-question-repeat'), `no repeat line for ${JSON.stringify(none)}`);
  }
  // year list and repeatedAs agree with the list's year column (2018-033 case).
  const both = View.renderHtml(makeNote({ checked: false, year: [2016, 2019, 2022], repeatedAs: ['2016-446'] }), { revealed: false });
  assert(both.includes('重複出題 4 次：2016-001、2016-446、2019、2022'), 'years without own card id are listed as bare years');
  const yearsOnly = View.renderHtml(makeNote({ checked: false, year: [2016, 2024] }), { revealed: false });
  assert(yearsOnly.includes('重複出題 2 次：2016-001、2024'), 'multi-year card without repeatedAs still shows the line');
  assert(!View.renderHtml(makeNote({ checked: false, year: [2016] }), { revealed: false }).includes('vault-question-repeat'), 'single year, no merge: no line');
}

console.log('question review badge tests passed');
