# error-reports Specification

## Purpose

TBD - created by archiving change 'error-reports-and-concept-names'. Update Purpose after archive.

## Requirements

### Requirement: Logged-in users submit error reports

The API SHALL accept `POST /reports` only from a request carrying a valid bearer session; a request without one SHALL be rejected with 401 `unauthorized` and no row SHALL be written. The JSON body SHALL contain `kind` (`question` or `concept`), `targetId` (1–128 characters matching `^[A-Za-z0-9_][A-Za-z0-9_.-]*$`), `category` (one of `answer`, `explanation`, `image`, `layout`, `other`), and `message` (trimmed, 1–1000 characters); the optional fields are `pageUrl` (an `http:` or `https:` URL of at most 500 characters) and `sourceSha256` (64 lowercase hex characters). Any field outside these rules SHALL be rejected with 400 and the field name in `error` (`invalid_kind`, `invalid_target`, `invalid_category`, `invalid_message`, `invalid_page_url`, `invalid_source_sha256`). A valid report SHALL be stored in the D1 table `reports` with `user_id` set to the session user, `status = 'open'`, `created_at` set to the server time, and the API SHALL respond 201 with `{ok: true, id}`.

#### Scenario: Member reports a wrong answer

- **WHEN** an active member posts `{kind: "question", targetId: "2016-001", category: "answer", message: "答案應為 C", pageUrl: "https://jieyu166.github.io/radiology-exam-review/#/card?qid=2016-001", sourceSha256: "<64 hex>"}` to `/reports`
- **THEN** the API responds 201 with an `id`, and the `reports` row has `user_id` of that member, `kind = 'question'`, `target_id = '2016-001'`, `category = 'answer'`, `status = 'open'` and the given `source_sha256`

#### Scenario: Anonymous report is refused

- **WHEN** a client posts a valid report body to `/reports` without an `Authorization` header
- **THEN** the API responds 401 with `error: "unauthorized"` and the `reports` table stays empty

##### Example: field validation

| Field value | Response |
| --- | --- |
| `kind: "page"` | 400 `invalid_kind` |
| `targetId: ""` | 400 `invalid_target` |
| `targetId: "../etc"` | 400 `invalid_target` |
| `category: "typo"` | 400 `invalid_category` |
| `message: "   "` | 400 `invalid_message` |
| `message` of 1001 characters | 400 `invalid_message` |
| `message` of 1000 characters | 201 |
| `pageUrl: "javascript:alert(1)"` | 400 `invalid_page_url` |
| `sourceSha256: "abc"` | 400 `invalid_source_sha256` |
| `sourceSha256` omitted | 201 with `source_sha256` NULL |


<!-- @trace
source: error-reports-and-concept-names
updated: 2026-12-04
code:
  - .github/workflows/deploy-pages.yml
  - README.md
  - css/main.css
  - docs/account-sync.md
  - index.html
  - js/concept-display.js
  - js/report-dialog.js
  - js/sync-client.js
  - js/vault-app.js
  - js/vault-question-view.js
  - scripts/vault_site/compiler.py
  - worker/migrations/0005_reports.sql
  - worker/src/admin.js
  - worker/src/index.js
  - worker/src/reports.js
  - worker/wrangler.jsonc
tests:
  - scripts/test_concept_display.js
  - scripts/test_report_dialog.js
  - scripts/test_sync_client.js
  - scripts/test_vault_question_view.js
  - scripts/test_vault_site.py
  - worker/test/d1-stub.js
  - worker/test/reports.test.js
  - worker/test/smoke.sh
-->

---
### Requirement: Report abuse limits

Before validating the body, the API SHALL call the `REPORT_LIMITER` rate-limit binding with the key `report:<user id>` and SHALL respond 429 `rate_limited` when it refuses (configured as 5 requests per 60 seconds, namespace_id 1003). The API SHALL insert a report only while the user has fewer open reports than `MAX_OPEN_REPORTS_PER_USER` (default 100), using a single conditional statement so concurrent requests cannot exceed the cap; when the cap is reached the API SHALL respond 429 `too_many_open_reports` and write nothing. Resolved and dismissed reports SHALL NOT count toward the cap.

#### Scenario: Rate limiter refuses

- **WHEN** `REPORT_LIMITER.limit` returns `{success: false}` for `report:7`
- **THEN** a report from user 7 gets 429 `rate_limited` and no row is written

#### Scenario: Open report cap

- **WHEN** `MAX_OPEN_REPORTS_PER_USER` is `2` and the user already has 2 open reports
- **THEN** a third report gets 429 `too_many_open_reports`; after an administrator resolves one of them, the next report is accepted with 201


<!-- @trace
source: error-reports-and-concept-names
updated: 2026-12-04
code:
  - .github/workflows/deploy-pages.yml
  - README.md
  - css/main.css
  - docs/account-sync.md
  - index.html
  - js/concept-display.js
  - js/report-dialog.js
  - js/sync-client.js
  - js/vault-app.js
  - js/vault-question-view.js
  - scripts/vault_site/compiler.py
  - worker/migrations/0005_reports.sql
  - worker/src/admin.js
  - worker/src/index.js
  - worker/src/reports.js
  - worker/wrangler.jsonc
tests:
  - scripts/test_concept_display.js
  - scripts/test_report_dialog.js
  - scripts/test_sync_client.js
  - scripts/test_vault_question_view.js
  - scripts/test_vault_site.py
  - worker/test/d1-stub.js
  - worker/test/reports.test.js
  - worker/test/smoke.sh
-->

---
### Requirement: Administrators list and triage reports

`GET /admin/reports` and `POST /admin/reports/:id/resolve` / `POST /admin/reports/:id/dismiss` SHALL require an administrator session: no session SHALL get 401 and a member SHALL get 403. The list SHALL accept `status` = `open` (default), `resolved`, `dismissed` or `all` (any other value 400 `invalid_status`) and SHALL return at most 500 reports newest first as `{reports: [{id, kind, targetId, category, message, pageUrl, sourceSha256, status, createdAt, resolvedAt, resolvedBy, reporter: {id, username, displayName}}]}` without any password hash or token. Resolve and dismiss SHALL change only an `open` report, setting `status`, `resolved_at` and `resolved_by` to the administrator; any other id or status SHALL get 404 `report_not_found`.

#### Scenario: Administrator resolves an open report

- **WHEN** an administrator posts `/admin/reports/3/resolve` for an open report
- **THEN** the API responds 200, the row has `status = 'resolved'`, `resolved_by` equal to the administrator id and a `resolved_at` time, it no longer appears in `GET /admin/reports`, and it appears in `GET /admin/reports?status=resolved`

#### Scenario: Member cannot triage

- **WHEN** a member calls `GET /admin/reports` or `POST /admin/reports/3/dismiss`
- **THEN** the API responds 403 and the report is unchanged

#### Scenario: Second triage is refused

- **WHEN** an administrator dismisses a report that is already resolved
- **THEN** the API responds 404 with `error: "report_not_found"` and the row keeps `status = 'resolved'`


<!-- @trace
source: error-reports-and-concept-names
updated: 2026-12-04
code:
  - .github/workflows/deploy-pages.yml
  - README.md
  - css/main.css
  - docs/account-sync.md
  - index.html
  - js/concept-display.js
  - js/report-dialog.js
  - js/sync-client.js
  - js/vault-app.js
  - js/vault-question-view.js
  - scripts/vault_site/compiler.py
  - worker/migrations/0005_reports.sql
  - worker/src/admin.js
  - worker/src/index.js
  - worker/src/reports.js
  - worker/wrangler.jsonc
tests:
  - scripts/test_concept_display.js
  - scripts/test_report_dialog.js
  - scripts/test_sync_client.js
  - scripts/test_vault_question_view.js
  - scripts/test_vault_site.py
  - worker/test/d1-stub.js
  - worker/test/reports.test.js
  - worker/test/smoke.sh
-->

---
### Requirement: Report button and form on question cards and concept pages

The site SHALL show a 「回報錯誤」 button inside the revealed explanation of every question card and in the header of every concept page. Activating it SHALL open a small form with a category select (答案錯誤／詳解錯誤／圖片錯誤／題目排版／其他) and a required description textarea limited to 1000 characters, and SHALL automatically attach the question or concept id, the current page URL and the record `sourceSha256`. When no session exists the button SHALL NOT open the form; it SHALL show 「請先登入後回報」 and open the settings panel scrolled to the account section. A successful submission SHALL close the form and show 「已收到回報，感謝協助」; a failure SHALL keep the form open with a Traditional Chinese error message (rate limit, open-report cap, session expired, network).

#### Scenario: Logged-in report from a question card

- **WHEN** a logged-in user reveals question 2016-001, presses 「回報錯誤」, picks 詳解錯誤, types a description and submits
- **THEN** the client posts `{kind: "question", targetId: "2016-001", category: "explanation", message, pageUrl: location.href, sourceSha256: record.sourceSha256}` to `/reports` and shows 「已收到回報，感謝協助」

#### Scenario: Logged-out user presses the button

- **WHEN** no session exists and the user presses 「回報錯誤」 on a concept page
- **THEN** no request is sent, the message 「請先登入後回報」 is shown and the settings panel opens at the account section

#### Scenario: Empty description

- **WHEN** the user submits the form with only whitespace in the description
- **THEN** no request is sent and the form shows 「請填寫說明」


<!-- @trace
source: error-reports-and-concept-names
updated: 2026-12-04
code:
  - .github/workflows/deploy-pages.yml
  - README.md
  - css/main.css
  - docs/account-sync.md
  - index.html
  - js/concept-display.js
  - js/report-dialog.js
  - js/sync-client.js
  - js/vault-app.js
  - js/vault-question-view.js
  - scripts/vault_site/compiler.py
  - worker/migrations/0005_reports.sql
  - worker/src/admin.js
  - worker/src/index.js
  - worker/src/reports.js
  - worker/wrangler.jsonc
tests:
  - scripts/test_concept_display.js
  - scripts/test_report_dialog.js
  - scripts/test_sync_client.js
  - scripts/test_vault_question_view.js
  - scripts/test_vault_site.py
  - worker/test/d1-stub.js
  - worker/test/reports.test.js
  - worker/test/smoke.sh
-->

---
### Requirement: Administrator report list in the settings panel

When the logged-in user is an administrator, the settings panel SHALL show an 「錯誤回報」 list loaded from `GET /admin/reports` with a status filter (未處理／已處理／不處理／全部). Each entry SHALL show the target as a link (question → `#/card?qid=<id>`, concept → `#/concept/<id>`), the category label, the description, the reporter username, the report time and, for open reports, 「標記已處理」 and 「不處理」 buttons that call the triage API and reload the list. All user-supplied text SHALL be inserted as text nodes, never as HTML. Members and logged-out users SHALL NOT see the list.

#### Scenario: Administrator resolves from the panel

- **WHEN** an administrator opens the settings panel with one open report and presses 「標記已處理」
- **THEN** the client posts `/admin/reports/<id>/resolve` and the reloaded open list no longer contains the report

#### Scenario: Report text containing markup

- **WHEN** a report message is `<img src=x onerror=alert(1)>`
- **THEN** the administrator list shows the literal text and creates no `img` element

<!-- @trace
source: error-reports-and-concept-names
updated: 2026-12-04
code:
  - .github/workflows/deploy-pages.yml
  - README.md
  - css/main.css
  - docs/account-sync.md
  - index.html
  - js/concept-display.js
  - js/report-dialog.js
  - js/sync-client.js
  - js/vault-app.js
  - js/vault-question-view.js
  - scripts/vault_site/compiler.py
  - worker/migrations/0005_reports.sql
  - worker/src/admin.js
  - worker/src/index.js
  - worker/src/reports.js
  - worker/wrangler.jsonc
tests:
  - scripts/test_concept_display.js
  - scripts/test_report_dialog.js
  - scripts/test_sync_client.js
  - scripts/test_vault_question_view.js
  - scripts/test_vault_site.py
  - worker/test/d1-stub.js
  - worker/test/reports.test.js
  - worker/test/smoke.sh
-->