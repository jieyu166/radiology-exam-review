# exam-date-pacing Specification

## Purpose

TBD - created by archiving change 'exam-insights-and-pacing'. Update Purpose after archive.

## Requirements

### Requirement: Exam date and automatic daily new-card setting

The scheduler settings SHALL include `examDate` (a `YYYY-MM-DD` calendar date string, or empty string when unset) and `autoNewPerDay` (boolean). Normalisation SHALL turn any value that is not a valid `YYYY-MM-DD` date into the empty string and any value other than boolean `true` into `false`; progress data without these fields SHALL default to `examDate: ""` and `autoNewPerDay: false`. The settings panel section `複習排程` SHALL offer a date input for the exam date that can be cleared and a toggle labelled `依考試日期自動調整每日新卡`, and SHALL state the 5–200 bounds.

#### Scenario: Legacy progress without new fields

- **WHEN** stored settings are `{ newPerDay: 30, dayStartHour: 4, examSecondsPerQuestion: 90, updatedAt: 5 }`
- **THEN** normalised settings have `examDate: ""` and `autoNewPerDay: false` and keep `newPerDay: 30`

#### Scenario: Invalid date rejected

- **WHEN** settings are saved with `examDate: "2026-02-30"`
- **THEN** the stored `examDate` is `""`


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
### Requirement: Automatic daily new-card computation

When `autoNewPerDay` is `true` and `examDate` is set, the remaining study days SHALL be the number of calendar days from the current study day key (UTC+8 with the configured day-start hour, from the due-window helper) to `examDate`, excluding the exam day itself. When remaining days are greater than 0, the effective daily new-card limit SHALL be `ceil(unlearned / remainingDays)` clamped to the range 5–200, where `unlearned` is the number of scorable published questions without an FSRS card or with card state New, plus the questions introduced earlier in the same study day (so the value stays stable within a day). When `unlearned` is 0 the effective limit SHALL be 0. When remaining days are 0 or negative, automatic mode SHALL be inactive, the manual `newPerDay` SHALL apply, and the UI SHALL show `考試日期已過`. When automatic mode is off or no exam date is set, the manual `newPerDay` SHALL apply unchanged.

#### Scenario: Normal pacing

- **WHEN** the study day key is `2026-12-04`, `examDate` is `2026-12-14`, and 1000 questions are unlearned
- **THEN** remaining days are 10 and the effective daily new-card limit is 100

##### Example: boundaries

| study day | examDate | unlearned | remaining days | effective limit | status |
| --- | --- | --- | --- | --- | --- |
| 2026-12-04 | 2026-12-05 | 37 | 1 | 37 | active |
| 2026-12-04 | 2026-12-04 | 500 | 0 | manual | expired |
| 2026-12-04 | 2026-12-01 | 500 | -3 | manual | expired |
| 2026-12-04 | 2027-12-04 | 100 | 365 | 5 | active (lower bound) |
| 2026-12-04 | 2026-12-06 | 3000 | 2 | 200 | active (upper bound) |
| 2026-12-04 | 2026-12-14 | 0 | 10 | 0 | active (nothing left) |
| 2026-12-04 | "" | 500 | — | manual | no date |

#### Scenario: Day boundary at 04:00 Taiwan time

- **WHEN** the current time is 2026-12-05 03:59 in UTC+8 with day-start hour 4 and `examDate` is `2026-12-06`
- **THEN** the study day key is `2026-12-04` and remaining days are 2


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
### Requirement: Pacing display and manual setting override

When automatic mode is active, the today-review page and the settings panel SHALL show `距考試 N 天，預計每日新卡 M 張`, the review queue SHALL use M as its daily new-card limit, and the manual `每日新卡上限` input SHALL be read-only with a note that the automatic value overrides it while keeping the stored manual value. When the exam date has passed, both places SHALL show `考試日期已過` and the manual input SHALL be editable again.

#### Scenario: Review page uses the automatic limit

- **WHEN** automatic mode is active with M = 100 and manual `newPerDay` is 20
- **THEN** the review page shows `距考試 10 天，預計每日新卡 100 張` and the counts line shows the daily new-card limit 100

#### Scenario: Turning automatic mode off restores manual

- **WHEN** the user switches the automatic toggle off
- **THEN** the manual input becomes editable showing its stored value and the review queue uses it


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
### Requirement: Exam-date settings sync across devices

`examDate` and `autoNewPerDay` SHALL be part of the settings object uploaded to `/sync/settings` and returned by `/sync/snapshot`, following the existing whole-object last-write-wins rule on `updatedAt`. The backend SHALL persist them in `user_settings` columns added by a new migration with defaults `''` and `0`. When an uploaded settings item omits either field, the backend SHALL keep the stored value of that field. When a downloaded snapshot settings object omits either field, the client SHALL keep its local value of that field.

#### Scenario: Round trip

- **WHEN** a client uploads `{ newPerDay: 20, dayStartHour: 4, examSecondsPerQuestion: 90, examDate: "2027-06-01", autoNewPerDay: true, updatedAt: 300 }`
- **THEN** the snapshot returns `examDate: "2027-06-01"` and `autoNewPerDay: true`

#### Scenario: Older client omits fields

- **WHEN** stored settings have `examDate: "2027-06-01"` and a newer upload omits `examDate` and `autoNewPerDay`
- **THEN** the snapshot still returns `examDate: "2027-06-01"` and the stored `autoNewPerDay`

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