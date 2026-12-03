# account-administration Specification

## Purpose

TBD - created by archiving change 'account-admin-tools'. Update Purpose after archive.

## Requirements

### Requirement: Administrator endpoints require an administrator session

Every new administrator endpoint (`POST /admin/users/:id/enable`, `POST /admin/users/:id/unreject`, `POST /admin/users/:id/reset-password`, `DELETE /admin/users/:id`, `GET /admin/audit`) and the existing ones SHALL pass `requireAdmin`: a request without a valid session SHALL get 401 `unauthorized` and a member session SHALL get 403 `forbidden`, and neither SHALL change any row. Optional request bodies on administrator actions SHALL accept `{note}`, a string trimmed to at most 500 characters (otherwise 400 `invalid_note`).

#### Scenario: Member cannot use the new administrator routes

- **WHEN** a member calls each new administrator endpoint
- **THEN** every call responds 403 and the target rows and `admin_audit` are unchanged; the same calls without a token respond 401


<!-- @trace
source: account-admin-tools
updated: 2026-12-04
code:
  - .github/workflows/deploy-pages.yml
  - .gitignore
  - README.md
  - css/main.css
  - docs/account-sync.md
  - index.html
  - js/account-admin.js
  - js/report-dialog.js
  - js/sync-client.js
  - js/vault-app.js
  - scripts/backup_d1.py
  - worker/migrations/0007_account_admin_tools.sql
  - worker/src/admin.js
  - worker/src/audit.js
  - worker/src/auth.js
  - worker/src/index.js
  - worker/src/reports.js
  - worker/src/session.js
  - worker/src/util.js
  - worker/wrangler.jsonc
tests:
  - scripts/test_account_admin.js
  - scripts/test_backup_d1.py
  - scripts/test_report_dialog.js
  - scripts/test_sync_client.js
  - worker/test/account-admin.test.js
  - worker/test/d1-stub.js
  - worker/test/self-service.test.js
  - worker/test/smoke.sh
-->

---
### Requirement: Administrator resets a password with a one-time temporary password

`POST /admin/users/:id/reset-password` SHALL only apply to an existing account with `status = 'active'` other than the calling administrator (self 400 `cannot_reset_self`, unknown id 404 `user_not_found`, other status 409 `invalid_state`). It SHALL generate a temporary password of 16 characters drawn uniformly from the 32-symbol alphabet `ABCDEFGHJKLMNPQRSTUVWXYZ23456789` (80 bits) formatted as four groups joined by `-`, store its PBKDF2 hash, set `must_change_password = 1`, delete all sessions of that user, clear that username's `login_attempts` lock, write an `admin_audit` row with action `reset_password` and a NULL note, and respond 200 with `{ok: true, username, temporaryPassword}`. The temporary password SHALL NOT be written to logs, to `admin_audit` or to any other table in plain text. The settings panel SHALL show it once with a copy button and remove it from the page when dismissed, on refresh or on logout.

#### Scenario: Reset invalidates sessions and forces a change

- **WHEN** an administrator resets the password of member `r2.wang` who has an active session
- **THEN** the response contains a `temporaryPassword` matching `^[A-HJ-NP-Z2-9]{4}(-[A-HJ-NP-Z2-9]{4}){3}$`, the member's old token gets 401, login with the old password gets 401, login with the temporary password gets 200 with `user.mustChangePassword: true`, and the newest `admin_audit` row has action `reset_password`, target label `r2.wang` and a note that is NULL


<!-- @trace
source: account-admin-tools
updated: 2026-12-04
code:
  - .github/workflows/deploy-pages.yml
  - .gitignore
  - README.md
  - css/main.css
  - docs/account-sync.md
  - index.html
  - js/account-admin.js
  - js/report-dialog.js
  - js/sync-client.js
  - js/vault-app.js
  - scripts/backup_d1.py
  - worker/migrations/0007_account_admin_tools.sql
  - worker/src/admin.js
  - worker/src/audit.js
  - worker/src/auth.js
  - worker/src/index.js
  - worker/src/reports.js
  - worker/src/session.js
  - worker/src/util.js
  - worker/wrangler.jsonc
tests:
  - scripts/test_account_admin.js
  - scripts/test_backup_d1.py
  - scripts/test_report_dialog.js
  - scripts/test_sync_client.js
  - worker/test/account-admin.test.js
  - worker/test/d1-stub.js
  - worker/test/self-service.test.js
  - worker/test/smoke.sh
-->

---
### Requirement: Administrator reopens or deletes registrations

`POST /admin/users/:id/unreject` SHALL change a `rejected` account to `pending`, clearing `disabled_at`, `reviewed_at` and `reviewed_by`, so it appears again in `GET /admin/registrations` (unknown id 404 `user_not_found`, other status 409 `invalid_state`). `DELETE /admin/users/:id` SHALL delete an account only when its status is `pending` or `rejected` and it has no rows in `attempts`, `bookmarks`, `exam_results`, `fsrs_cards`, `fsrs_review_logs`, `user_settings` or `reports`, using one conditional DELETE statement; it SHALL also delete that username's `login_attempts` row so the username can be registered again. An active account, an account with study data, or the caller SHALL get 409 `user_not_deletable`; an unknown id SHALL get 404 `user_not_found`. Status `active` SHALL remain terminal: no endpoint changes an active account back to `pending` or `rejected`.

#### Scenario: Rejected application is reopened and then approved

- **WHEN** an administrator unrejects rejected account `spam.bot` and then approves it
- **THEN** after unreject the row has `status = 'pending'` and `disabled_at` NULL and is listed by `GET /admin/registrations`, and after approval `spam.bot` can log in

#### Scenario: Deleting frees the username but protects active accounts

- **WHEN** an administrator deletes pending account `typo.name`, then tries to delete active member `r2.wang`
- **THEN** the first call responds 200, `typo.name` no longer appears in `GET /admin/users` and can register again with 201, and the second call responds 409 `user_not_deletable` with `r2.wang` and its attempts unchanged


<!-- @trace
source: account-admin-tools
updated: 2026-12-04
code:
  - .github/workflows/deploy-pages.yml
  - .gitignore
  - README.md
  - css/main.css
  - docs/account-sync.md
  - index.html
  - js/account-admin.js
  - js/report-dialog.js
  - js/sync-client.js
  - js/vault-app.js
  - scripts/backup_d1.py
  - worker/migrations/0007_account_admin_tools.sql
  - worker/src/admin.js
  - worker/src/audit.js
  - worker/src/auth.js
  - worker/src/index.js
  - worker/src/reports.js
  - worker/src/session.js
  - worker/src/util.js
  - worker/wrangler.jsonc
tests:
  - scripts/test_account_admin.js
  - scripts/test_backup_d1.py
  - scripts/test_report_dialog.js
  - scripts/test_sync_client.js
  - worker/test/account-admin.test.js
  - worker/test/d1-stub.js
  - worker/test/self-service.test.js
  - worker/test/smoke.sh
-->

---
### Requirement: Administrator disables and enables accounts

`POST /admin/users/:id/disable` SHALL keep its current behavior (sets `disabled_at`, deletes the user's sessions, refuses self with 400 `cannot_disable_self`) and SHALL write an audit row. `POST /admin/users/:id/enable` SHALL clear `disabled_at` only for an `active` account that is disabled (unknown id 404 `user_not_found`, otherwise 409 `invalid_state`), after which the user can log in again.

#### Scenario: Disable then enable

- **WHEN** an administrator disables member `r2.wang` and then enables it
- **THEN** login is refused with 401 while disabled, succeeds with 200 after enable, and `admin_audit` has `disable` followed by `enable` for target `r2.wang`


<!-- @trace
source: account-admin-tools
updated: 2026-12-04
code:
  - .github/workflows/deploy-pages.yml
  - .gitignore
  - README.md
  - css/main.css
  - docs/account-sync.md
  - index.html
  - js/account-admin.js
  - js/report-dialog.js
  - js/sync-client.js
  - js/vault-app.js
  - scripts/backup_d1.py
  - worker/migrations/0007_account_admin_tools.sql
  - worker/src/admin.js
  - worker/src/audit.js
  - worker/src/auth.js
  - worker/src/index.js
  - worker/src/reports.js
  - worker/src/session.js
  - worker/src/util.js
  - worker/wrangler.jsonc
tests:
  - scripts/test_account_admin.js
  - scripts/test_backup_d1.py
  - scripts/test_report_dialog.js
  - scripts/test_sync_client.js
  - worker/test/account-admin.test.js
  - worker/test/d1-stub.js
  - worker/test/self-service.test.js
  - worker/test/smoke.sh
-->

---
### Requirement: Account table and audit log in the settings panel

`GET /admin/users` SHALL additionally return `lastLoginAt` (set on every successful login, NULL before the first one) and `mustChangePassword` for each account, never a password hash. Every state-changing administrator action (`approve`, `reject`, `unreject`, `delete_registration`, `disable`, `enable`, `reset_password`, `resolve_report`, `dismiss_report`) SHALL insert one `admin_audit` row with `actor_id`, `actor_username`, `action`, `target_type` (`user` or `report`), `target_id`, `target_label` (username, or `<kind>:<targetId>` for reports), the optional note and `created_at`, and only when the action changed a row. `GET /admin/audit` SHALL return the newest 100 rows (or fewer via `limit` 1–100) as `{entries: [{id, actor, action, targetType, targetId, targetLabel, note, createdAt}]}`. The settings panel SHALL render the accounts as a table (帳號、狀態、建立時間、最後登入、操作) whose action buttons depend on the row (active: 停用 or 啟用 and 重設密碼; pending: 刪除申請; rejected: 解除拒絕 and 刪除申請; the administrator's own row: none) and SHALL render the audit list, all text through text nodes.

#### Scenario: Audit records a triage note

- **WHEN** an administrator dismisses report 3 (kind question, target 2016-001) with `{note: "已於 2026-12 版修正"}`
- **THEN** the report row has `status = 'dismissed'` and `admin_note = '已於 2026-12 版修正'`, and `GET /admin/audit` returns as its first entry action `dismiss_report`, target label `question:2016-001`, the same note and the administrator's username as actor

#### Scenario: Failed action writes no audit row

- **WHEN** an administrator approves an id that is not pending
- **THEN** the API responds 404 `registration_not_found` and `admin_audit` gains no row

<!-- @trace
source: account-admin-tools
updated: 2026-12-04
code:
  - .github/workflows/deploy-pages.yml
  - .gitignore
  - README.md
  - css/main.css
  - docs/account-sync.md
  - index.html
  - js/account-admin.js
  - js/report-dialog.js
  - js/sync-client.js
  - js/vault-app.js
  - scripts/backup_d1.py
  - worker/migrations/0007_account_admin_tools.sql
  - worker/src/admin.js
  - worker/src/audit.js
  - worker/src/auth.js
  - worker/src/index.js
  - worker/src/reports.js
  - worker/src/session.js
  - worker/src/util.js
  - worker/wrangler.jsonc
tests:
  - scripts/test_account_admin.js
  - scripts/test_backup_d1.py
  - scripts/test_report_dialog.js
  - scripts/test_sync_client.js
  - worker/test/account-admin.test.js
  - worker/test/d1-stub.js
  - worker/test/self-service.test.js
  - worker/test/smoke.sh
-->