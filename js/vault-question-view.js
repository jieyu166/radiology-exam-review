/* =====================================================
   vault-question-view.js — question card/exam projection view
   ===================================================== */

const VaultQuestionView = (function () {
  'use strict';

  function _esc(value) {
    return String(value == null ? '' : value)
      .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;').replace(/'/g, '&#39;');
  }

  function _lines(raw) {
    return String(raw || '').split(/\r?\n/);
  }

  function _sliceLines(raw, range) {
    const lines = _lines(raw);
    return lines.slice(Math.max(0, (range.startLine || 1) - 1), range.endLine || lines.length).join('\n');
  }

  function _acceptedAnswers(sr) {
    if (Array.isArray(sr.acceptedAnswers)) return [...new Set(sr.acceptedAnswers.map(value => String(value).toUpperCase()))].sort();
    if (sr.correctAnswer) return [String(sr.correctAnswer).toUpperCase()];
    return [];
  }

  function _chosenAnswers(chosen) {
    if (Array.isArray(chosen)) return [...new Set(chosen.map(value => String(value).toUpperCase()))].sort();
    if (chosen == null || chosen === '') return [];
    return [String(chosen).toUpperCase()];
  }

  function _isScorable(sr) {
    return sr.scorable !== false && sr.answerStatus !== 'unresolved' && sr.answerStatus !== 'no_valid_answer' && (sr.answerMode || 'single') !== 'none';
  }

  function _isCorrect(sr, chosen) {
    if (!_isScorable(sr)) return false;
    const accepted = _acceptedAnswers(sr);
    const selected = _chosenAnswers(chosen);
    const mode = sr.answerMode || (accepted.length > 1 ? 'all' : 'single');
    if (mode === 'any' || mode === 'single') return selected.length === 1 && accepted.includes(selected[0]);
    if (mode === 'all') return selected.length === accepted.length && selected.every(value => accepted.includes(value));
    return false;
  }

  function _optionParts(raw, sr) {
    const lines = _lines(raw);
    const frontLines = lines.slice(Math.max(0, sr.front.startLine - 1), sr.front.endLine || lines.length);
    const optionRanges = sr.options || [];
    const firstOption = optionRanges.length ? Math.max(0, optionRanges[0].startLine - sr.front.startLine) : frontLines.length;
    const questionLines = frontLines.slice(0, firstOption);
    const options = optionRanges.map((range, index) => {
      const source = lines.slice(range.startLine - 1, range.endLine);
      const first = source.shift() || '';
      const match = /^\s*(?:\(([A-E])\)|([A-E])[.)])\s*(.*)$/i.exec(first);
      const text = [match ? match[3] : first].concat(source).join('\n').trim();
      return { letter: range.letter || (match && (match[1] || match[2]).toUpperCase()) || String.fromCharCode(65 + index), text };
    });
    const questionText = questionLines.join('\n').replace(/^(?:\s*#\S+\s*)+/, '').trim();
    return { questionText, options };
  }

  // checked: true (or the string "true") marks a physician-reviewed explanation; anything else
  // (false, missing, unknown) is treated as an unreviewed AI explanation.
  function _isExplanationReviewed(record) {
    const value = record && record.frontmatter ? record.frontmatter.checked : undefined;
    return value === true || (typeof value === 'string' && value.trim().toLowerCase() === 'true');
  }

  // Recurrence line, shown before reveal (it says the question recurs, not what the answer is).
  // Two sources must agree with the list's year column: `year` (every exam year the question
  // appeared in) and `repeatedAs` (ids of identical cards merged into this one). Each year counts
  // once per card id from that year; a year with no card id of its own is shown as the bare year.
  function _asList(raw) {
    return (Array.isArray(raw) ? raw : (raw == null || raw === '' ? [] : [raw])).map(v => String(v).trim()).filter(Boolean);
  }

  function _repeatHtml(record) {
    const fm = (record && record.frontmatter) || {};
    const ids = [String((record && record.id) || '')].filter(Boolean).concat(_asList(fm.repeatedAs));
    const years = _asList(fm.year);
    ids.forEach(id => { const y = id.slice(0, 4); if (/^\d{4}$/.test(y) && !years.includes(y)) years.push(y); });
    years.sort();
    const items = [];
    years.forEach(y => {
      const inYear = ids.filter(id => id.slice(0, 4) === y);
      if (inYear.length) items.push(...inYear); else items.push(y);
    });
    ids.forEach(id => { if (!items.includes(id)) items.push(id); });
    if (items.length < 2) return '';
    return `<div class="vault-question-repeat" title="依出題年份與已合併的相同題目統計">重複出題 ${items.length} 次：${_esc(items.join('、'))}</div>`;
  }

  function _explanationStatusHtml(record) {
    return _isExplanationReviewed(record)
      ? '<div class="vault-explanation-status reviewed">醫師已覆核</div>'
      : '<div class="vault-explanation-status unreviewed" title="此詳解由 AI 產製，尚未經醫師覆核">AI 詳解・未覆核</div>';
  }

  const CONFIDENCE_LEVELS =[{ value: 1, label: '猜' }, { value: 2, label: '普通' }, { value: 3, label: '有把握' }];

  /* ── 相關概念：名稱＋摘要（change error-reports-and-concept-names） ── */
  let _conceptLookup = null;

  function _display() {
    return typeof ConceptDisplay !== 'undefined' ? ConceptDisplay : null;
  }

  /** Register the concepts index (entries array or {entries}) used to label related concepts. */
  function setConceptIndex(source) {
    const display = _display();
    _conceptLookup = display ? display.buildLookup(source) : null;
  }

  function _lookup(options) {
    const display = _display();
    if (options && options.conceptIndex && display) return display.buildLookup(options.conceptIndex);
    return _conceptLookup;
  }

  function _relatedConceptsHtml(sr, options) {
    const display = _display();
    const ids = sr.conceptIds || [];
    const items = display
      ? display.relatedConcepts(ids, _lookup(options))
      : [...new Set(ids.map(String))].map(id => ({ id, name: id, summary: '' }));
    if (!items.length) return '';
    const chips = items.map(item => `<a class="concept-link vault-concept-chip" href="#/concept/${encodeURIComponent(item.id)}" target="_blank" rel="noopener"><strong class="vault-concept-chip-name">${_esc(item.name)}</strong>${item.summary ? `<span class="vault-concept-chip-summary">${_esc(item.summary)}</span>` : ''}</a>`).join('');
    return `<div class="vault-question-relations"><div class="vault-question-relations-title">相關概念</div><div class="vault-concept-chips">${chips}</div></div>`;
  }

  function _explanationText(note, sr) {
    const text = _sliceLines(note.raw, sr.back);
    const display = _display();
    return display ? display.stripRedundantConceptLines(text) : text;
  }

  function _reportButtonHtml(record) {
    return `<div class="vault-report-row"><button type="button" class="btn btn-outline btn-sm vault-report-btn" data-report-kind="question" data-report-target="${_esc(record.id)}" data-report-sha="${_esc(record.sourceSha256 || '')}">回報錯誤</button></div>`;
  }

  function _timer() {
    return typeof QuestionTimer !== 'undefined' ? QuestionTimer : null;
  }

  /** 組出作答結果（供 onAnswer 與 DataLoader.recordAnswer 使用）；純函式，便於測試。 */
  function buildResult(note, state, config, now) {
    const sr = note.record.sr;
    const timer = _timer();
    const reading = timer && state.timer ? timer.read(state.timer, now) : { elapsedMs: null, outlier: false };
    return {
      id: note.record.id,
      sourceSha256: note.record.sourceSha256,
      chosen: state.selected,
      correct: _isCorrect(sr, state.selected),
      scorable: _isScorable(sr),
      source: config && config.mode === 'exam' ? 'exam' : 'card',
      elapsedMs: reading.elapsedMs,
      elapsedOutlier: reading.outlier === true,
      confidence: [1, 2, 3].includes(state.confidence) ? state.confidence : null,
      clientTs: now,
    };
  }

  function _noteRenderer(raw, note, options) {
    // 做題中的概念連結一律開新分頁，避免蓋掉目前的題目／考試
    if (typeof NoteRenderer !== 'undefined') return NoteRenderer.render(raw, Object.assign({ linkTarget: '_blank' }, options || {}, { record: note.record }));
    return _esc(raw).replace(/\n/g, '<br />');
  }

  function renderHtml(note, state, options) {
    if (!note || !note.record || !note.record.sr) return '<div class="vault-question-empty">題目缺少 SR projection</div>';
    const sr = note.record.sr;
    const current = state || {};
    const mode = (options && options.mode) || 'card';
    const parts = _optionParts(note.raw, sr);
    const selected = current.selected || (sr.answerMode === 'all' ? [] : '');
    const revealed = current.revealed === true;
    const accepted = _acceptedAnswers(sr);
    const selectedAnswers = _chosenAnswers(selected);
    const correct = accepted.join(',');
    const scorable = _isScorable(sr);
    const reviewBadge = !scorable ? `<div class="vault-question-review-status">${_esc(sr.answerStatus === 'no_valid_answer' ? '無可接受答案' : '待覆核，不計分')}</div>` : '';
    const optionHtml = parts.options.map(option => {
      const selectedClass = selectedAnswers.includes(option.letter) ? ' selected' : '';
      const answerClass = revealed && accepted.includes(option.letter) ? ' correct' : (revealed && selectedAnswers.includes(option.letter) ? ' incorrect' : '');
      const tag = mode === 'exam' ? 'button' : 'button';
      return `<${tag} type="button" class="vault-question-option${selectedClass}${answerClass}" data-option="${_esc(option.letter)}"><span class="option-letter">${_esc(option.letter)}.</span><span>${_noteRenderer(option.text, note, options)}</span></${tag}>`;
    }).join('');
    const reference = typeof sr.reference === 'string' ? sr.reference.trim() : '';
    const referenceHtml = revealed && reference ? `<div class="vault-question-reference">參考來源：${_esc(reference)}</div>` : '';
    const officialAnswer = typeof sr.officialAnswer === 'string' ? sr.officialAnswer.trim() : '';
    const correctionHtml = revealed && sr.answerStatus === 'corrected' && officialAnswer
      ? `<div class="vault-question-correction">官方公布 ${_esc(officialAnswer)} 有誤，依覆核答案 ${_esc(correct || '?')} 計分</div>`
      : '';
    // Related concepts appear only after reveal (names/summaries would otherwise hint the answer).
    const backHtml = revealed ? `<div class="vault-question-back"><div class="vault-answer-badge">${_esc(scorable ? `答案：${correct || '?'}` : (sr.answerStatus === 'no_valid_answer' ? '無可接受答案' : '答案待覆核'))}</div>${correctionHtml}${_explanationStatusHtml(note.record)}${referenceHtml}${_noteRenderer(_explanationText(note, sr), note, options)}${_relatedConceptsHtml(sr, options)}${_reportButtonHtml(note.record)}</div>` : '';
    const confidenceHtml = mode === 'card' && !revealed && scorable
      ? `<div class="vault-question-confidence"><span>答前信心（可略過）：</span>${CONFIDENCE_LEVELS.map(level => `<button type="button" class="vault-confidence-btn${current.confidence === level.value ? ' selected' : ''}" data-confidence="${level.value}">${_esc(level.label)}</button>`).join('')}</div>`
      : '';
    return `<article class="vault-question" data-question-id="${_esc(note.record.id)}" data-source-sha256="${_esc(note.record.sourceSha256 || '')}">
      ${_repeatHtml(note.record)}
      <div class="vault-question-front">${_noteRenderer(parts.questionText, note, options)}</div>
      ${reviewBadge}
      ${confidenceHtml}
      <div class="vault-question-options">${optionHtml}</div>
      ${revealed && scorable ? `<div class="vault-question-result ${_isCorrect(sr, selected) ? 'correct' : 'incorrect'}">${_isCorrect(sr, selected) ? '答對' : '答錯'}</div>` : ''}
      ${backHtml}
    </article>`;
  }

  function scoreAnswers(records, answers) {
    const scorableRecords = records.filter(record => record.sr && _isScorable(record.sr));
    const result = { total: scorableRecords.length, correct: 0, wrong: 0, skipped: 0, unscored: records.length - scorableRecords.length };
    for (const record of scorableRecords) {
      const chosen = answers && answers[record.id];
      if (!chosen) result.skipped++;
      else if (_isCorrect(record.sr, chosen)) result.correct++;
      else result.wrong++;
    }
    result.pct = result.total ? Math.round(result.correct / result.total * 100) : 0;
    return result;
  }

  function bind(container, note, options) {
    if (!container || !note) return null;
    const config = Object.assign({ mode: 'card' }, options || {});
    const timer = _timer();
    const state = { selected: note.record.sr && note.record.sr.answerMode === 'all' ? [] : '', revealed: false, confidence: null, timer: timer ? timer.startTimer(Date.now()) : null };
    const render = () => { container.innerHTML = renderHtml(note, state, config); };
    if (timer && typeof document !== 'undefined' && typeof document.addEventListener === 'function') {
      const onVisibility = () => {
        if (!container.isConnected) { document.removeEventListener('visibilitychange', onVisibility); return; }
        state.timer = document.visibilityState === 'visible' ? timer.show(state.timer, Date.now()) : timer.hide(state.timer, Date.now());
      };
      document.addEventListener('visibilitychange', onVisibility);
    }
    container.addEventListener('click', event => {
      const confidenceButton = event.target.closest && event.target.closest('[data-confidence]');
      if (confidenceButton) {
        const level = Number(confidenceButton.dataset.confidence);
        state.confidence = state.confidence === level ? null : level;
        render();
        return;
      }
      const option = event.target.closest && event.target.closest('[data-option]');
      if (!option) return;
      const mode = note.record.sr && note.record.sr.answerMode;
      if (mode === 'all') {
        const next = _chosenAnswers(state.selected);
        const letter = option.dataset.option || '';
        state.selected = next.includes(letter) ? next.filter(value => value !== letter) : next.concat(letter).sort();
      } else {
        state.selected = option.dataset.option || '';
      }
      if (config.mode === 'card') state.revealed = true;
      const result = buildResult(note, state, config, Date.now());
      if (typeof config.onAnswer === 'function') config.onAnswer(result, note);
      render();
    });
    render();
    return { state, render };
  }

  return { renderHtml, scoreAnswers, bind, buildResult, setConceptIndex, isCorrect: _isCorrect, isScorable: _isScorable, isExplanationReviewed: _isExplanationReviewed, CONFIDENCE_LEVELS };
})();
