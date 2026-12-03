# account-self-service Specification

## Purpose

TBD - created by archiving change 'account-admin-tools'. Update Purpose after archive.

## Requirements

### Requirement: Logout from all devices

The API SHALL provide `POST /auth/logout-all` for a request carrying a valid bearer session (including a session whose user must change password). It SHALL delete every `sessions` row of that user, including the calling session, and respond 200 with `{ok: true, revoked: <number of deleted sessions>}`. A request without a valid session SHALL get 401 `unauthorized` and delete nothing. The settings panel SHALL offer a 「登出所有裝置」 button that asks for confirmation, calls this endpoint, clears the local session while keeping local study records and the outbox, and returns to the login form.

#### Scenario: Two devices are logged out at once

- **WHEN** a member has sessions A and B and posts `/auth/logout-all` with token A
- **THEN** the API responds 200 with `revoked: 2`, and both `GET /auth/me` with token A and with token B respond 401

#### Scenario: Anonymous logout-all is refused

- **WHEN** a client posts `/auth/logout-all` without an `Authorization` header
- **THEN** the API responds 401 and no session row is deleted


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
### Requirement: Self-service password change

The API SHALL provide `POST /auth/change-password` with body `{currentPassword, newPassword}` for a request carrying a valid session. Before verifying the current password it SHALL call the `PASSWORD_LIMITER` binding with key `password:<user id>` (5 requests per 60 seconds, namespace_id 1004) and respond 429 `rate_limited` when refused. `newPassword` MUST satisfy the existing 8–128 character rule (otherwise 400 `invalid_password`); a wrong `currentPassword` SHALL get 400 `current_password_incorrect` (never 401, so the client keeps its session); a `newPassword` equal to `currentPassword` SHALL get 400 `password_unchanged`. On success the API SHALL store a new PBKDF2 PHC hash, set `must_change_password = 0`, delete every other session of the user while keeping the calling session, and respond 200 with `{ok: true, user}` where `user.mustChangePassword` is false. Passwords SHALL never be logged or returned.

#### Scenario: Member changes password

- **WHEN** a member with sessions A and B posts `{currentPassword: "correct horse battery", newPassword: "new horse battery 2"}` with token A
- **THEN** the API responds 200, token A still works for `GET /auth/me`, token B gets 401, login with the old password gets 401 and login with the new password gets 200

##### Example: change-password validation

| Input | Response |
| --- | --- |
| no session | 401 `unauthorized` |
| `currentPassword` wrong | 400 `current_password_incorrect` |
| `newPassword` of 7 characters | 400 `invalid_password` |
| `newPassword` equal to `currentPassword` | 400 `password_unchanged` |
| `PASSWORD_LIMITER` refuses | 429 `rate_limited` |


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
### Requirement: Forced password change after an administrator reset

A user whose row has `must_change_password = 1` SHALL still be able to log in with the temporary password; the login response and `GET /auth/me` SHALL include `user.mustChangePassword: true`. While the flag is set, every route that requires a session other than `GET /auth/me`, `POST /auth/change-password`, `POST /auth/logout` and `POST /auth/logout-all` SHALL respond 403 `password_change_required` and change nothing. After the user logs in, the front end SHALL show the change-password form with the message 「管理員已重設你的密碼，請先設定新密碼」, SHALL NOT run the first-login upload/snapshot until the change succeeds, and SHALL run it immediately afterwards.

#### Scenario: Temporary password login is limited until changed

- **WHEN** a member logs in with the temporary password issued by an administrator
- **THEN** the login response has `user.mustChangePassword: true`, `GET /sync/snapshot` and `POST /reports` respond 403 `password_change_required`, and after a successful `POST /auth/change-password` the same token gets 200 from `GET /sync/snapshot`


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
### Requirement: Reporters see the status of their own reports

The API SHALL provide `GET /reports/mine` for a request carrying a valid session, returning at most 200 of the caller's own reports newest first as `{reports: [{id, kind, targetId, category, message, status, adminNote, createdAt, resolvedAt}]}`; it SHALL never include another user's reports, the reporter identity of the resolving administrator, or any password hash. Without a session it SHALL respond 401. The settings panel SHALL show a 「我的回報」 list for a logged-in user with kind, target (link), category label, status label (未處理／已處理／不處理), administrator note when present and creation time, all inserted as text nodes.

#### Scenario: Member sees an administrator note

- **WHEN** a member has two reports and an administrator dismissed one of them with the note 「已於 2026-12 版修正」
- **THEN** `GET /reports/mine` with the member token returns both reports newest first, the dismissed one with `status: "dismissed"` and `adminNote: "已於 2026-12 版修正"`, and another member's `GET /reports/mine` returns an empty list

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