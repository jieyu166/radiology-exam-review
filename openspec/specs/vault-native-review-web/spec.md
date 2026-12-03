# vault-native-review-web Specification

## Purpose

TBD - created by archiving change 'vault-native-review-site'. Update Purpose after archive.

## Requirements

### Requirement: Load vault-native publication data lazily

The review website SHALL load the lightweight `questions`, `concepts` and `relations` indexes before loading an individual record or raw Markdown note, and SHALL resolve each entry's `recordPath` and `rawPath` from those index entries. The manifest SHALL be loaded only when an indexed entry lacks `recordPath` or `rawPath`; an id missing from both indexes SHALL resolve to no note without loading the manifest, and the `search` index SHALL be loaded only when `ContentStore.loadSearchIndex()` or `ContentStore.search()` is called. Publication JSON requests SHALL use `cache: 'no-cache'` so unchanged files revalidate with a conditional request instead of re-downloading. A concept route and question route SHALL lazy-load only the selected record and raw note. The website SHALL not require legacy concept detail JSON or legacy year JSON to render a vault-native route.

#### Scenario: Open a concept route

- **WHEN** a user navigates to the published concept `brain-abscess`
- **THEN** the website loads its index metadata and the selected concept record/raw note without loading every concept raw note

#### Scenario: First load skips manifest and search index

- **WHEN** the card route loads for the first time
- **THEN** the browser requests `indexes/questions.json`, `indexes/concepts.json` and `indexes/relations.json` and does not request `manifest.json` or `indexes/search.json`


<!-- @trace
source: load-performance-and-offline
updated: 2026-12-04
code:
  - .github/workflows/deploy-pages.yml
  - css/main.css
  - index.html
  - js/content-store.js
  - js/note-renderer.js
  - js/offline.js
  - js/sw-strategy.js
  - scripts/build_static_site.py
  - sw.js
tests:
  - scripts/test_content_store.js
  - scripts/test_note_renderer.js
  - scripts/test_publication_path.js
  - scripts/test_static_site_build.py
  - scripts/test_sw_strategy.js
-->

---
### Requirement: Render raw note content without silent omission

The website SHALL render supported headings, paragraphs, lists, tables, footnotes, callouts, wikilinks, supported image embeds, and math from the published raw Markdown. For an unsupported safe source block, the website SHALL display the original block in an explicit degraded rendering and show a non-content warning. The website SHALL not omit a source block solely because it lacks a website schema mapping.

#### Scenario: Render an unmapped heading

- **WHEN** a concept raw note contains `## Teaching Pearls`
- **THEN** the rendered note contains the heading and its source body even though no specialized concept field exists


<!-- @trace
source: vault-native-review-site
updated: 2026-10-10
code:
  - scripts/vault_site/compiler.py
  - scripts/build_static_site.py
  - start-image-manager.cmd
  - js/content-store.js
  - scripts/image_asset_manager.js
  - scripts/rewrite_phase2b_summary.py
  - scripts/audit_vault_native_cutover.py
  - docs/image-asset-manager.md
  - js/vault-app.js
  - js/exam-mode.js
  - scripts/build_phase2b_evidence.py
  - scripts/start_image_asset_manager.ps1
  - scripts/nr_summary_audit.py
  - js/data-loader.js
  - .github/workflows/deploy-pages.yml
  - scripts/validate_vault_site.py
  - index.html
  - scripts/vault_site/__init__.py
  - README.md
  - scripts/image_asset_manager.html
  - css/main.css
  - scripts/build_vault_site.py
  - docs/concept-summary-review-publication.md
  - js/vault-question-view.js
  - scripts/accept_vault_native_migration.py
  - scripts/image_asset_manager.py
  - output/imagegen/adrenoleukodystrophy-background-draft.png
  - js/note-renderer.js
  - scripts/build_concepts.py
tests:
  - scripts/test_build_concepts.py
  - scripts/test_image_asset_manager.js
  - scripts/test_study_progress.js
  - scripts/test_deploy_workflow.py
  - scripts/test_vault_question_view.js
  - scripts/test_image_asset_manager.py
  - scripts/test_legacy_isolation.py
  - scripts/test_vault_site.py
  - scripts/test_content_store.js
  - scripts/test_nr_summary_audit.py
  - scripts/test_note_renderer.js
-->

---
### Requirement: Provide question review and examination from SR projections

The website SHALL render a question front from the published SR projection, reveal the projected back on answer review, record selected answers against the current question source hash, and show linked concepts through the relation index. After reveal, when `sr.reference` is non-empty, the website SHALL render a `vault-question-reference` block after the answer badge with the HTML-escaped reference text; when empty it SHALL render no such block. Exam scoring SHALL use the projected correct answer and SHALL not mutate published question content. The website MUST NOT fetch any path under `data/`.

#### Scenario: Review a question answer

- **WHEN** a user chooses option `C` for a question whose projected correct answer is `B`
- **THEN** the website marks the attempt incorrect, records the current source hash with the attempt, and can reveal the source back content

#### Scenario: Show the reference after reveal

- **WHEN** a user reveals the answer of a question whose `sr.reference` is `AJR 2008;190:S18-S22`
- **THEN** the back content includes a `vault-question-reference` block reading `參考來源：AJR 2008;190:S18-S22`

#### Scenario: Omit the reference block when empty

- **WHEN** a user reveals the answer of a question whose `sr.reference` is the empty string
- **THEN** no `vault-question-reference` block is rendered


<!-- @trace
source: remove-legacy-data-json
updated: 2026-10-10
code:
  - scripts/image_asset_manager.js
  - output/imagegen/adrenoleukodystrophy-background-draft.png
  - scripts/image_asset_manager.py
  - scripts/start_image_asset_manager.ps1
  - start-image-manager.cmd
  - docs/image-asset-manager.md
  - scripts/image_asset_manager.html
  - docs/concept-summary-review-publication.md
tests:
  - scripts/test_image_asset_manager.py
  - scripts/test_image_asset_manager.js
-->

---
### Requirement: Preserve existing study progress without content overrides

The website SHALL continue to use `rex_progress` for seen, starred, answers, and exam history. The website SHALL not read, merge, write, or display `rex_edits_*` as published question or concept content. The website SHALL NOT offer any control that exports, applies or discards `rex_edits_*` data, and the settings panel SHALL NOT show the legacy 「編輯模式」, 「匯出舊版內容 patch」 or 「放棄所有編輯」 controls.

#### Scenario: Ignore a legacy content patch

- **WHEN** browser storage contains `rex_edits_concepts` with a replacement title for `brain-abscess`
- **THEN** the concept route displays the title from the published vault-native record and raw note, the legacy patch is not merged, and the stored entry is left untouched

#### Scenario: Settings panel without legacy editor controls

- **WHEN** the user opens the settings panel
- **THEN** no element with id `edit-mode-toggle`, `pending-badge`, `export-btn` or `discard-btn` exists in the document


<!-- @trace
source: mobile-layout-and-navigation
updated: 2026-12-04
code:
  - .github/workflows/deploy-pages.yml
  - css/main.css
  - index.html
  - js/data-loader.js
  - js/filter-summary.js
  - js/list-search.js
  - js/vault-app.js
  - scripts/vault_site/compiler.py
tests:
  - scripts/test_filter_summary.js
  - scripts/test_list_search.js
  - scripts/test_study_progress.js
  - scripts/test_vault_site.py
-->

---
### Requirement: Render answer states without false scoring

The question view SHALL render `answerMode: single` and `answerMode: any` as single-choice controls, `answerMode: all` as multi-select controls, and `answerMode: none` as a review-only question. Exam pools SHALL exclude questions with `scorable: false` and SHALL include `corrected` questions; card and concept routes MAY display unscorable questions with an explicit unresolved/no-valid-answer badge. Scoring SHALL compare the selected set with `acceptedAnswers` according to `answerMode`. For `corrected` questions the revealed back SHALL show the official-answer correction text. Every revealed answer in card mode SHALL be recorded as an attempt event carrying the elapsed time and the optional confidence rating; exam answers SHALL be recorded as `exam` attempts when the exam is submitted.

#### Scenario: Do not score an unresolved question

- **WHEN** a question record has `scorable: false` and `answerStatus: unresolved`
- **THEN** the exam pool excludes it and the card view shows that it is pending review rather than marking a guessed option correct

#### Scenario: Corrected question is scored by the reviewed answer

- **WHEN** a question record has `answerStatus: corrected`, `officialAnswer: "B"`, `acceptedAnswers: ["D"]` and the user chooses `D`
- **THEN** the attempt is correct and the revealed back shows `官方公布 B 有誤，依覆核答案 D 計分`

#### Scenario: Confidence control only in card mode

- **WHEN** a question is rendered in card mode before reveal
- **THEN** three optional confidence buttons (猜／普通／有把握) are shown; in exam mode they are not rendered

<!-- @trace
source: account-progress-sync
updated: 2026-10-10
code:
  - output/imagegen/adrenoleukodystrophy-background-draft.png
  - scripts/start_image_asset_manager.ps1
  - start-image-manager.cmd
  - scripts/image_asset_manager.js
  - scripts/image_asset_manager.py
  - scripts/image_asset_manager.html
  - docs/concept-summary-review-publication.md
  - docs/image-asset-manager.md
tests:
  - scripts/test_image_asset_manager.js
  - scripts/test_image_asset_manager.py
-->

---
### Requirement: Navigation exposes review and statistics routes

The top navigation and the bottom navigation SHALL include `今日複習` (`#/review`) and `概念` (`#/concepts`); the bottom navigation SHALL also include `設定`, which toggles the settings panel and reflects its state in `aria-expanded`; the settings panel and the `#/review` page SHALL each link to `#/stats` with the label 「統計與弱點」; the mock-exam setup route SHALL present the exam builder filters instead of a bare question count; concept pages SHALL offer `練這個概念的題（跨年交錯）`. Existing routes `#/card`, `#/list`, `#/exam`, `#/concepts`, `#/concept/<id>` SHALL keep their behaviour. Activating any navigation tab SHALL close an open settings panel.

#### Scenario: Reach the review route

- **WHEN** the user taps `今日複習` in the bottom navigation on a phone
- **THEN** the hash becomes `#/review` and the review queue renders

#### Scenario: Reach the concept list from the bottom navigation

- **WHEN** the user taps `概念` in the bottom navigation on a phone
- **THEN** the hash becomes `#/concepts`, the concept list renders and the `概念` tab is marked active

#### Scenario: Open settings from the bottom navigation

- **WHEN** the user taps `設定` in the bottom navigation while the settings panel is hidden
- **THEN** the settings panel becomes visible and the tab has `aria-expanded="true"`

#### Scenario: Statistics from the review page

- **WHEN** the user taps 「統計與弱點」 on `#/review`
- **THEN** the hash becomes `#/stats` and the statistics view renders

#### Scenario: Concept drill entry

- **WHEN** the user opens a concept with 7 related questions across three years and taps the drill entry
- **THEN** card mode starts with an interleaved queue drawn from those 7 questions


<!-- @trace
source: mobile-layout-and-navigation
updated: 2026-12-04
code:
  - .github/workflows/deploy-pages.yml
  - css/main.css
  - index.html
  - js/data-loader.js
  - js/filter-summary.js
  - js/list-search.js
  - js/vault-app.js
  - scripts/vault_site/compiler.py
tests:
  - scripts/test_filter_summary.js
  - scripts/test_list_search.js
  - scripts/test_study_progress.js
  - scripts/test_vault_site.py
-->

---
### Requirement: Show explanation review status on revealed questions

After a question is revealed, the website SHALL render a review-status label inside the `vault-question-back` block, after the answer badge and correction notice and before the reference block and the explanation body. When the record frontmatter `checked` is boolean `true` or the string `true` (case-insensitive), the label SHALL be a small `vault-explanation-status reviewed` element reading `醫師已覆核`. Otherwise (`false`, absent, or any other value) the label SHALL be a `vault-explanation-status unreviewed` badge reading `AI 詳解・未覆核`. Before reveal, no review-status label SHALL be rendered. Concept pages SHALL NOT render this label.

#### Scenario: Unchecked explanation

- **WHEN** a user reveals a question whose record frontmatter has `checked: false`
- **THEN** the back block contains `AI 詳解・未覆核` before the explanation body

#### Scenario: Reviewed explanation

- **WHEN** a user reveals a question whose record frontmatter has `checked: true`
- **THEN** the back block contains `醫師已覆核` and does not contain `AI 詳解・未覆核`

##### Example: checked values

| frontmatter `checked` | Label |
| --------------------- | ----- |
| `true` | 醫師已覆核 |
| `"TRUE"` | 醫師已覆核 |
| `false` | AI 詳解・未覆核 |
| absent | AI 詳解・未覆核 |

#### Scenario: Not yet revealed

- **WHEN** a question is rendered with `revealed` false
- **THEN** the output contains neither `AI 詳解・未覆核` nor `醫師已覆核`

<!-- @trace
source: content-review-signals
updated: 2026-12-04
code:
  - .github/workflows/deploy-pages.yml
  - css/main.css
  - index.html
  - js/vault-question-view.js
  - scripts/vault_site/compiler.py
tests:
  - scripts/test_publication_filter.py
  - scripts/test_question_review_badge.js
-->