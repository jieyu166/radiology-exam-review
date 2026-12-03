# exam-result-insights Specification

## Purpose

TBD - created by archiving change 'exam-insights-and-pacing'. Update Purpose after archive.

## Requirements

### Requirement: Exam result summary with per-subspecialty accuracy

After an exam is submitted, the result page SHALL show the total score as `correct / total (pct%)`, where `total` counts only scorable questions (a question is unscorable when its record `sr.scorable` is `false`, its `answerStatus` is `unresolved` or `no_valid_answer`, or its `answerMode` is `none`). Unanswered and expired scorable questions SHALL count in `total` and not in `correct`. The page SHALL show a table grouped by subspecialty with columns question count, correct count and accuracy; a question listing several subspecialties SHALL be counted in every listed subspecialty, and a scorable question with no subspecialty SHALL be counted under `未分類`. Unscorable questions SHALL NOT appear in any denominator. Accuracy SHALL be `round(correct / total × 100)` and rows SHALL be ordered by accuracy ascending, then by question count descending, then by subspecialty name.

#### Scenario: Multi-subspecialty question counted in each group

- **WHEN** an exam contains question A (subspecialties `Neuro`, `Head and Neck`, answered correctly) and question B (`Neuro`, answered wrong)
- **THEN** the `Neuro` row shows 2 questions, 1 correct, 50% and the `Head and Neck` row shows 1 question, 1 correct, 100%

#### Scenario: Unscorable question excluded

- **WHEN** an exam contains one scorable correct question and one question with `answerStatus: unresolved`
- **THEN** the total score is `1 / 1 (100%)` and no subspecialty row counts the unresolved question

##### Example: score edge cases

| exam content | total | correct | pct |
| --- | --- | --- | --- |
| 0 questions | 0 | 0 | 0 |
| 3 scorable, all correct | 3 | 3 | 100 |
| 3 scorable, all wrong | 3 | 0 | 0 |
| 2 scorable, 1 correct, 1 expired | 2 | 1 | 50 |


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

---
### Requirement: Weakest concepts in the exam

The result page SHALL list per-concept accuracy for concepts linked (via the question index `conceptIds`) to at least 2 scorable questions of the exam, ordered by accuracy ascending, then question count descending, then concept id, limited to 10 rows. Each row SHALL display the concept `name` from the concepts index when present and non-empty, otherwise the concept id, and SHALL link to the concept page.

#### Scenario: Concept with a single question is hidden

- **WHEN** concept `abpa` is linked to exactly one scorable question of the exam
- **THEN** `abpa` does not appear in the concept accuracy list

#### Scenario: Name fallback

- **WHEN** concept `brain-abscess` has no `name` in the concepts index and is linked to 2 scorable exam questions
- **THEN** its row is labelled `brain-abscess`

##### Example: ordering and limit

- **GIVEN** 12 concepts each linked to 2 questions with accuracies 0%, 50%, 100% mixed
- **WHEN** the result is computed
- **THEN** exactly 10 rows are listed and every 0% concept precedes every 50% concept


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

---
### Requirement: Review missed questions and drill them

The result page SHALL list every scorable question answered wrong or left unanswered (including expired), each as a collapsible item that, when opened, renders the question in revealed state showing the chosen answer, the correct answer and the explanation, plus a link to open it in card mode. When this list is non-empty, the page SHALL offer a `錯題一鍵練習` button that starts the existing drill queue (card mode with `drill=1`) containing exactly those question ids in exam order. When the list is empty, the button SHALL NOT be shown.

#### Scenario: Drill from wrong answers

- **WHEN** an exam of 5 questions ends with 2 wrong and 1 expired
- **THEN** pressing `錯題一鍵練習` opens card mode with a drill banner of 3 questions in exam order

#### Scenario: Perfect score

- **WHEN** every scorable question is answered correctly
- **THEN** no missed-question list and no `錯題一鍵練習` button are rendered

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