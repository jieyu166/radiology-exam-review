# account-auth Specification

## Purpose

TBD - created by archiving change 'account-progress-sync'. Update Purpose after archive.

## Requirements

### Requirement: Password hashing with upgradable PBKDF2

The API SHALL hash passwords with WebCrypto PBKDF2-HMAC-SHA256 using a 16-byte random salt and a 32-byte output, storing the PHC string `$pbkdf2-sha256$i=<iterations>$<salt>$<hash>` with base64url fields. Verification SHALL read the iteration count from the stored string, compare with a constant-time comparison, and SHALL report `needsRehash: true` when the stored count is lower than the current `PBKDF2_ITERATIONS` constant so the next successful login re-hashes transparently. The iteration constant MUST NOT exceed 100,000 (the workerd hard limit).

#### Scenario: Verify and transparently upgrade

- **WHEN** a stored hash uses `i=50000` and the constant is `100000` and the user logs in with the correct password
- **THEN** verification succeeds and the stored hash is replaced by one with `i=100000`

#### Scenario: Reject a wrong password without leaking which field failed

- **WHEN** the password does not match or the username does not exist
- **THEN** the API responds 401 with `error: "auth_failed"` and the same message in both cases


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
### Requirement: Bearer session tokens

Login SHALL issue a 32-byte random token encoded base64url, return it exactly once, and store only its SHA-256 in `sessions` with `expires_at` 30 days after creation. Every protected route SHALL require `Authorization: Bearer <token>`, SHALL reject expired or unknown tokens, tokens of users with `disabled_at` set, and tokens of users whose `status` is not `active` with 401, and SHALL update `last_used_at` at most once per five minutes. The API MUST NOT set cookies.

#### Scenario: Authenticated request

- **WHEN** a request carries a bearer token whose hash matches an unexpired session of an enabled user with status `active`
- **THEN** the route executes as that user

#### Scenario: Disabled user

- **WHEN** an administrator disables a user and that user's existing token is presented
- **THEN** the API responds 401 and the client clears its local session

#### Scenario: Non-active status

- **WHEN** a session exists for a user whose status is `pending` or `rejected`
- **THEN** the API responds 401 for that token

#### Scenario: Logout

- **WHEN** `POST /auth/logout` is called with a valid token
- **THEN** that session row is deleted and the same token subsequently yields 401


<!-- @trace
source: self-registration-approval
updated: 2026-12-04
code:
  - README.md
  - css/main.css
  - docs/account-sync.md
  - index.html
  - js/sync-client.js
  - js/vault-app.js
  - worker/migrations/0004_account_status.sql
  - worker/package.json
  - worker/src/admin.js
  - worker/src/auth.js
  - worker/src/invites.js
  - worker/src/session.js
  - worker/wrangler.jsonc
tests:
  - scripts/test_sync_client.js
  - worker/test/admin.test.js
  - worker/test/auth.test.js
  - worker/test/d1-stub.js
  - worker/test/fsrs-sync.test.js
  - worker/test/registration.test.js
  - worker/test/session.test.js
  - worker/test/smoke.sh
  - worker/test/sync.test.js
-->

---
### Requirement: Login throttling and lockout

The API SHALL apply the Workers `ratelimits` binding keyed by normalized username (limit 5 per 60 seconds) before verifying a password and respond 429 when exceeded. It SHALL additionally track consecutive failures in `login_attempts`; after 5 consecutive failures the username SHALL be locked for 15 minutes and the API SHALL respond 423 with `retryAfterSeconds`. A successful login SHALL reset the counter.

#### Scenario: Lock after five failures

- **WHEN** five consecutive wrong passwords are submitted for `chen.wei`
- **THEN** the sixth attempt responds 423 with `retryAfterSeconds` greater than 0 even if the password is correct

#### Scenario: Reset on success

- **WHEN** a user with 3 recorded failures logs in correctly before being locked
- **THEN** the failure counter returns to 0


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
### Requirement: CORS for the static front end

The API SHALL answer `OPTIONS` requests with 204 and, for origins listed in `ALLOWED_ORIGINS`, SHALL return `Access-Control-Allow-Origin` equal to the request origin, `Vary: Origin`, `Access-Control-Allow-Methods: GET, POST, DELETE, OPTIONS`, `Access-Control-Allow-Headers: Content-Type, Authorization`, and `Access-Control-Max-Age: 7200`. Requests from unlisted origins SHALL receive no CORS allow headers.

#### Scenario: Allowed origin preflight

- **WHEN** a preflight arrives with `Origin: https://jieyu166.github.io`
- **THEN** the response is 204 with the allow headers above echoing that origin

#### Scenario: Unlisted origin

- **WHEN** a request arrives with `Origin: https://evil.example`
- **THEN** no `Access-Control-Allow-Origin` header is returned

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
### Requirement: Self-service registration pending administrator approval

The API SHALL let anyone create an account by posting `POST /auth/register` with `username`, `password` and an optional `displayName`; no invite code SHALL be required or read. Usernames SHALL be normalized to lowercase and MUST match `^[a-z0-9][a-z0-9_.-]{2,31}$`; passwords MUST be 8–128 characters. A new account SHALL be stored with `status = 'pending'`, SHALL NOT receive a session token, and the API SHALL respond 201 with `{status: "pending", user: {username, displayName}}`. A username that already exists in any status SHALL be rejected with 409 `username_taken` and no row SHALL be changed.

#### Scenario: Register without an invite

- **WHEN** a client posts `{username: "Chen.Wei", password: "correct horse battery"}` to `/auth/register`
- **THEN** the API responds 201 with `status: "pending"` and no `token`, and the `users` row `chen.wei` has `status = 'pending'`

#### Scenario: Duplicate username

- **WHEN** a client registers a username that already belongs to a pending, active or rejected account
- **THEN** the API responds 409 with `error: "username_taken"` and the existing row is unchanged

##### Example: Username normalization

| Input | Stored | Result |
| --- | --- | --- |
| `Chen.Wei` | `chen.wei` | 201 pending |
| `ab` | — | 400 `invalid_username` (too short) |
| `_lead` | — | 400 `invalid_username` (must start alphanumeric) |
| password `short` | — | 400 `invalid_password` |


<!-- @trace
source: self-registration-approval
updated: 2026-12-04
code:
  - README.md
  - css/main.css
  - docs/account-sync.md
  - index.html
  - js/sync-client.js
  - js/vault-app.js
  - worker/migrations/0004_account_status.sql
  - worker/package.json
  - worker/src/admin.js
  - worker/src/auth.js
  - worker/src/invites.js
  - worker/src/session.js
  - worker/wrangler.jsonc
tests:
  - scripts/test_sync_client.js
  - worker/test/admin.test.js
  - worker/test/auth.test.js
  - worker/test/d1-stub.js
  - worker/test/fsrs-sync.test.js
  - worker/test/registration.test.js
  - worker/test/session.test.js
  - worker/test/smoke.sh
  - worker/test/sync.test.js
-->

---
### Requirement: Bootstrap of the first administrator

While the `users` table contains no account with `status = 'active'`, a registration whose `bootstrapCode` equals the `BOOTSTRAP_INVITE_CODE` secret SHALL create the account with `status = 'active'` and respond 201 with a session token and `bootstrap: true`. Once any active account exists, a supplied `bootstrapCode` MUST be ignored and the registration SHALL follow the pending flow. The role SHALL be `admin` when the username is listed in `ADMIN_USERNAMES`, otherwise `member`.

#### Scenario: Bootstrap on an empty database

- **WHEN** no active account exists and a client registers `boss` with the correct `bootstrapCode` and `ADMIN_USERNAMES` contains `boss`
- **THEN** the API responds 201 with a token, `bootstrap: true`, and the user has role `admin` and status `active`

#### Scenario: Bootstrap code after the first administrator exists

- **WHEN** an active account already exists and a client registers `other` with the correct `bootstrapCode`
- **THEN** the API responds 201 with `status: "pending"` and no token


<!-- @trace
source: self-registration-approval
updated: 2026-12-04
code:
  - README.md
  - css/main.css
  - docs/account-sync.md
  - index.html
  - js/sync-client.js
  - js/vault-app.js
  - worker/migrations/0004_account_status.sql
  - worker/package.json
  - worker/src/admin.js
  - worker/src/auth.js
  - worker/src/invites.js
  - worker/src/session.js
  - worker/wrangler.jsonc
tests:
  - scripts/test_sync_client.js
  - worker/test/admin.test.js
  - worker/test/auth.test.js
  - worker/test/d1-stub.js
  - worker/test/fsrs-sync.test.js
  - worker/test/registration.test.js
  - worker/test/session.test.js
  - worker/test/smoke.sh
  - worker/test/sync.test.js
-->

---
### Requirement: Pending and rejected accounts cannot log in

`POST /auth/login` SHALL verify the password before revealing any account status. When the password is correct and the account status is `pending`, the API SHALL respond 403 with `error: "pending_approval"`; when the status is `rejected`, it SHALL respond 403 with `error: "rejected"`. Neither case SHALL create a session or count as a failed login. A wrong password or unknown username SHALL keep responding 401 `auth_failed` with the same message regardless of status. An active account with `disabled_at` set SHALL keep responding 401 `auth_failed`.

#### Scenario: Pending user tries to log in

- **WHEN** `chen.wei` is pending and logs in with the correct password
- **THEN** the API responds 403 with `error: "pending_approval"` and no session row is created

#### Scenario: Wrong password on a pending account

- **WHEN** `chen.wei` is pending and logs in with a wrong password
- **THEN** the API responds 401 with `error: "auth_failed"` and the same message as for an unknown username

#### Scenario: Rejected user tries to log in

- **WHEN** an administrator rejected `chen.wei` and that user logs in with the correct password
- **THEN** the API responds 403 with `error: "rejected"`


<!-- @trace
source: self-registration-approval
updated: 2026-12-04
code:
  - README.md
  - css/main.css
  - docs/account-sync.md
  - index.html
  - js/sync-client.js
  - js/vault-app.js
  - worker/migrations/0004_account_status.sql
  - worker/package.json
  - worker/src/admin.js
  - worker/src/auth.js
  - worker/src/invites.js
  - worker/src/session.js
  - worker/wrangler.jsonc
tests:
  - scripts/test_sync_client.js
  - worker/test/admin.test.js
  - worker/test/auth.test.js
  - worker/test/d1-stub.js
  - worker/test/fsrs-sync.test.js
  - worker/test/registration.test.js
  - worker/test/session.test.js
  - worker/test/smoke.sh
  - worker/test/sync.test.js
-->

---
### Requirement: Registration abuse limits

Before validating or storing anything, the API SHALL call the `REGISTER_LIMITER` ratelimits binding keyed by the client IP from `CF-Connecting-IP` (limit 3 per 60 seconds) and respond 429 `rate_limited` when it reports failure. The API SHALL refuse a pending registration with 503 `registration_queue_full` when the number of accounts with `status = 'pending'` is already at or above `MAX_PENDING_ACCOUNTS` (default 50); the check and the insert SHALL be a single conditional statement so concurrent requests cannot exceed the cap.

#### Scenario: Rate limited registration

- **WHEN** the `REGISTER_LIMITER` binding returns `{success: false}`
- **THEN** the API responds 429 with `error: "rate_limited"` and no user row is created

#### Scenario: Pending queue full

- **WHEN** 50 accounts are pending and a new client registers `late.user`
- **THEN** the API responds 503 with `error: "registration_queue_full"` and `late.user` does not exist

##### Example: Pending cap boundary

| Pending before request | MAX_PENDING_ACCOUNTS | Result |
| --- | --- | --- |
| 49 | 50 | 201 pending |
| 50 | 50 | 503 `registration_queue_full` |
| 2 | 2 | 503 `registration_queue_full` |


<!-- @trace
source: self-registration-approval
updated: 2026-12-04
code:
  - README.md
  - css/main.css
  - docs/account-sync.md
  - index.html
  - js/sync-client.js
  - js/vault-app.js
  - worker/migrations/0004_account_status.sql
  - worker/package.json
  - worker/src/admin.js
  - worker/src/auth.js
  - worker/src/invites.js
  - worker/src/session.js
  - worker/wrangler.jsonc
tests:
  - scripts/test_sync_client.js
  - worker/test/admin.test.js
  - worker/test/auth.test.js
  - worker/test/d1-stub.js
  - worker/test/fsrs-sync.test.js
  - worker/test/registration.test.js
  - worker/test/session.test.js
  - worker/test/smoke.sh
  - worker/test/sync.test.js
-->

---
### Requirement: Administrator registration review and user management

Users whose username is listed in `ADMIN_USERNAMES` SHALL have role `admin`. Admin routes SHALL let an administrator list pending registrations with `GET /admin/registrations` (id, username, displayName, createdAt, oldest first), approve one with `POST /admin/users/:id/approve` (status becomes `active`, `reviewed_at` and `reviewed_by` set), reject one with `POST /admin/users/:id/reject` (status becomes `rejected`, `disabled_at`, `reviewed_at` and `reviewed_by` set), list all users including `status` with `GET /admin/users`, and disable a user with `POST /admin/users/:id/disable`. Approve and reject SHALL only act on pending accounts and respond 404 `registration_not_found` otherwise. Invite routes under `/admin/invites` SHALL NOT exist. Non-admin callers SHALL receive 403 on every `/admin/*` route.

#### Scenario: Approve then log in

- **WHEN** an admin approves pending user `chen.wei` and `chen.wei` then logs in with the correct password
- **THEN** the approve call responds 200, the pending list no longer contains `chen.wei`, and login responds 200 with a token

#### Scenario: Reject a registration

- **WHEN** an admin rejects pending user `spam.bot`
- **THEN** the call responds 200, the row has `status = 'rejected'` and `disabled_at` set, and approving it afterwards responds 404

#### Scenario: Member cannot review registrations

- **WHEN** a user with role `member` calls `GET /admin/registrations` or `POST /admin/users/:id/approve`
- **THEN** the API responds 403 and the target account stays pending


<!-- @trace
source: self-registration-approval
updated: 2026-12-04
code:
  - README.md
  - css/main.css
  - docs/account-sync.md
  - index.html
  - js/sync-client.js
  - js/vault-app.js
  - worker/migrations/0004_account_status.sql
  - worker/package.json
  - worker/src/admin.js
  - worker/src/auth.js
  - worker/src/invites.js
  - worker/src/session.js
  - worker/wrangler.jsonc
tests:
  - scripts/test_sync_client.js
  - worker/test/admin.test.js
  - worker/test/auth.test.js
  - worker/test/d1-stub.js
  - worker/test/fsrs-sync.test.js
  - worker/test/registration.test.js
  - worker/test/session.test.js
  - worker/test/smoke.sh
  - worker/test/sync.test.js
-->

---
### Requirement: Self-registration and review UI

The settings panel SHALL offer an account application form with username, optional display name and password only, without an invite code field. After a 201 pending response it SHALL show "已送出申請，待管理員審核" and stay logged out. A 403 `pending_approval` login SHALL show "帳號審核中，請等待管理員開通" and a 403 `rejected` login SHALL show a message that the application was not approved. When the logged-in user has role `admin`, the panel SHALL show a "待審核帳號" list with each pending username and application time plus "核准" and "拒絕" buttons that call the approve and reject routes and refresh the list.

#### Scenario: Applicant submits the form

- **WHEN** a visitor fills username and password and submits the application form
- **THEN** the client posts `/auth/register` without `inviteCode`, stores no session, and shows "已送出申請，待管理員審核"

#### Scenario: Administrator approves from the panel

- **WHEN** the admin opens the settings panel and clicks "核准" next to `chen.wei`
- **THEN** the client calls `POST /admin/users/<id>/approve` and the list re-renders without `chen.wei`

<!-- @trace
source: self-registration-approval
updated: 2026-12-04
code:
  - README.md
  - css/main.css
  - docs/account-sync.md
  - index.html
  - js/sync-client.js
  - js/vault-app.js
  - worker/migrations/0004_account_status.sql
  - worker/package.json
  - worker/src/admin.js
  - worker/src/auth.js
  - worker/src/invites.js
  - worker/src/session.js
  - worker/wrangler.jsonc
tests:
  - scripts/test_sync_client.js
  - worker/test/admin.test.js
  - worker/test/auth.test.js
  - worker/test/d1-stub.js
  - worker/test/fsrs-sync.test.js
  - worker/test/registration.test.js
  - worker/test/session.test.js
  - worker/test/smoke.sh
  - worker/test/sync.test.js
-->