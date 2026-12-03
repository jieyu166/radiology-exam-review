# exam-builder Specification

## Purpose

TBD - created by archiving change 'study-scheduler'. Update Purpose after archive.

## Requirements

### Requirement: Exam pool from status, scope and count filters

The exam setup SHALL accept filters `{status[], years[], subspecialties[], concepts[], count, tutor, timed}` where status values are limited to `unseen`, `wrong`, `correct`, `bookmarked` (unknown values dropped, duplicates removed, order kept), empty lists mean no restriction, `count` is clamped to 1–100 with default 20, `tutor` is true only when strictly `true`, and `timed` is true unless strictly `false`. The pool SHALL contain scorable questions matching any selected status (OR) and every selected scope dimension (AND). The pool size SHALL be shown live as filters change. Sampling SHALL use a seeded Fisher–Yates shuffle whose seed is stored with the exam so the paper can be reproduced.

#### Scenario: OR between statuses, AND across dimensions

- **WHEN** status is `[wrong, bookmarked]`, years is `[2020]`, subspecialties is `[CH]`
- **THEN** the pool is every scorable 2020 CH question that is currently wrong or starred

##### Example: Filter normalization

| raw | normalized |
| --- | --- |
| `{status: ["wrong","wrong","nope"], count: 500}` | `{status: ["wrong"], count: 100, tutor: false, timed: true}` |
| `{count: 0, tutor: "yes", timed: false}` | `{count: 1, tutor: false, timed: false}` |


<!-- @trace
source: study-scheduler
updated: 2026-10-10
code:
  - scripts/start_image_asset_manager.ps1
  - scripts/image_asset_manager.js
  - scripts/image_asset_manager.py
  - docs/concept-summary-review-publication.md
  - scripts/image_asset_manager.html
  - docs/image-asset-manager.md
  - output/imagegen/adrenoleukodystrophy-background-draft.png
  - start-image-manager.cmd
tests:
  - scripts/test_image_asset_manager.js
  - scripts/test_image_asset_manager.py
-->

---
### Requirement: Tutor and timed modes

In tutor mode each answer SHALL be revealed and scored immediately; in timed mode each question SHALL show a countdown (default 90 seconds per question, configurable in settings) and SHALL advance as unanswered when it reaches zero. Both modes SHALL record `exam` attempts and one exam result.

#### Scenario: Timed question expires

- **WHEN** the countdown reaches zero on question 3
- **THEN** question 3 is recorded as unanswered and question 4 is shown


<!-- @trace
source: study-scheduler
updated: 2026-10-10
code:
  - scripts/start_image_asset_manager.ps1
  - scripts/image_asset_manager.js
  - scripts/image_asset_manager.py
  - docs/concept-summary-review-publication.md
  - scripts/image_asset_manager.html
  - docs/image-asset-manager.md
  - output/imagegen/adrenoleukodystrophy-background-draft.png
  - start-image-manager.cmd
tests:
  - scripts/test_image_asset_manager.js
  - scripts/test_image_asset_manager.py
-->

---
### Requirement: Resume an in-progress exam

An in-progress exam (`entryIds, answers, index, startedAt, filters, seed`) SHALL persist in `rex_progress.activeExam`; reloading SHALL resume at the first unanswered question, or at index 0 when every question is answered. Questions whose id no longer exists in the current index SHALL be skipped and noted on the result page.

#### Scenario: Resume after reload

- **WHEN** questions 1–4 are answered, question 5 is not, and the page reloads
- **THEN** the exam resumes at question 5

#### Scenario: All answered

- **WHEN** every question has an answer and the page reloads before submission
- **THEN** the exam resumes at index 0 with a submit control available

<!-- @trace
source: study-scheduler
updated: 2026-10-10
code:
  - scripts/start_image_asset_manager.ps1
  - scripts/image_asset_manager.js
  - scripts/image_asset_manager.py
  - docs/concept-summary-review-publication.md
  - scripts/image_asset_manager.html
  - docs/image-asset-manager.md
  - output/imagegen/adrenoleukodystrophy-background-draft.png
  - start-image-manager.cmd
tests:
  - scripts/test_image_asset_manager.js
  - scripts/test_image_asset_manager.py
-->

---
### Requirement: Multi-subspecialty questions match any selected subspecialty

The exam pool, the card/list subspecialty filter and the weakness grouping SHALL treat a question's `subspecialty` as a set: a question matches a subspecialty filter when any of its subspecialties is selected, the filter pills SHALL be derived from the flattened set of all question subspecialties, and the weakness grouping SHALL add one row per subspecialty for a wrong question.

#### Scenario: GI question also counts as ABD

- **WHEN** a question has `subspecialty: ["GI", "ABD"]` and the exam filter selects only `ABD`
- **THEN** the question is in the pool; selecting only `GI` also includes it

#### Scenario: Weakness rows per subspecialty

- **WHEN** two currently-wrong questions have `["GI", "ABD"]` and `["GU", "ABD"]`
- **THEN** the weakness grouping yields an `ABD` group of size 2 (GI and GU each have one question and are omitted)

<!-- @trace
source: question-subspecialty-list
updated: 2026-10-11
code:
  - scripts/image_asset_manager.py
  - scripts/start_image_asset_manager.ps1
  - scripts/image_asset_manager.html
  - scripts/image_asset_manager.js
  - output/imagegen/adrenoleukodystrophy-background-draft.png
  - docs/image-asset-manager.md
  - docs/concept-summary-review-publication.md
  - start-image-manager.cmd
tests:
  - scripts/test_image_asset_manager.py
  - scripts/test_image_asset_manager.js
-->

---
### Requirement: Concept filter autocomplete

The exam setup form SHALL replace the free-text concept id field with an autocomplete input backed by the concepts index. Typing at least one character SHALL list up to 8 suggestions whose id, name or aliases contain the typed text case-insensitively, ranked with prefix matches (id or name starting with the text) before other matches, then by display name. Each suggestion SHALL display the concept name (falling back to id) and the id. Selecting a suggestion (click, or Enter on the highlighted item, with ArrowUp/ArrowDown to move the highlight) SHALL add the concept id as a removable chip and clear the text; already selected concepts SHALL NOT be suggested again. Backspace in an empty input SHALL remove the last chip. The selected chip ids SHALL be the `concepts` filter used for the pool size and for the exam.

#### Scenario: Search by name fragment

- **WHEN** the user types `absc` and the concepts index contains `brain-abscess` named `Brain abscess`
- **THEN** the suggestion list shows `Brain abscess` with id `brain-abscess`, and choosing it adds a chip and updates the pool size

#### Scenario: Multiple selection

- **WHEN** the user selects `brain-abscess` and then `abpa`
- **THEN** both chips are shown, the filter `concepts` is `["brain-abscess", "abpa"]`, and neither is suggested again

##### Example: ranking

- **GIVEN** concepts `abpa` (name `ABPA`), `brain-abscess` (name `Brain abscess`), `lung-abscess` (name `Lung abscess`, alias `pulmonary abscess`)
- **WHEN** the user types `ab`
- **THEN** suggestions are ordered `ABPA`, `Brain abscess`, `Lung abscess` (prefix match on `ABPA` first, then the substring matches by name)

<!-- @trace
source: exam-insights-and-pacing
updated: 2026-12-04
code:
  - .github/workflows/deploy-pages.yml
  - README.md
  - css/main.css
  - index.html
  - js/data-loader.js
  - js/review-view.js
  - js/scheduler/exam-insights.js
  - js/scheduler/exam-pacing.js
  - js/vault-app.js
  - worker/migrations/0005_settings_exam_date.sql
  - worker/src/fsrs-sync.js
tests:
  - scripts/test_exam_insights.js
  - scripts/test_exam_pacing.js
  - scripts/test_review_view.js
  - scripts/test_study_progress.js
  - worker/test/fsrs-sync.test.js
-->