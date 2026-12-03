## Why

目前帳號採邀請制：管理者必須先在設定面板簽發一次性邀請碼、再私下轉交給同事，同事才能註冊，流程繁瑣、常因邀請碼過期或抄錯而卡關。改成「使用者自行填帳號密碼申請、管理員（jieyu166）審核後開通」，讓申請門檻降到最低，同時保留管理員對誰能使用同步服務的控制權。

## What Changes

- **BREAKING** `POST /auth/register` 不再需要邀請碼：只收 `username`、`password`、`displayName?`，新帳號狀態為待審核（pending），回 201 但不發 session token。
- 新增帳號狀態 `users.status`（pending／active／rejected）：待審核帳號登入回 403 `pending_approval`；被拒絕帳號登入回 403 `rejected`；兩者都只在密碼正確時才回報，避免向不知道密碼的人洩漏帳號狀態。
- 新增管理員 API：`GET /admin/registrations` 列出待審核帳號、`POST /admin/users/:id/approve` 核准、`POST /admin/users/:id/reject` 拒絕；沿用既有 `requireAdmin`（`ADMIN_USERNAMES` → role admin）。`GET /admin/users` 回傳 `status`。
- 註冊防濫用：新增 Workers ratelimits binding `REGISTER_LIMITER`（以來源 IP 為 key，每 60 秒 3 次，超過回 429 `rate_limited`），並限制待審核帳號總數上限 50（可用 `MAX_PENDING_ACCOUNTS` 覆寫），超過回 503 `registration_queue_full`。
- **BREAKING** 移除邀請碼功能的程式與路由：刪除 `worker/src/invites.js`，`/admin/invites*` 路由不再存在（回 404）；D1 `invites` 表保留但不再讀寫。
- `BOOTSTRAP_INVITE_CODE` 改為僅供全新部署建立第一位管理員：請求帶 `bootstrapCode` 且資料庫尚無任何 active 帳號時，直接建立 active 帳號並回 session。
- D1 migration `worker/migrations/0004_account_status.sql`：`users` 新增 `status`（既有帳號預設 active）、`reviewed_at`、`reviewed_by` 與索引；已停用帳號（`disabled_at`）維持停用。
- 前端：註冊表單移除邀請碼欄位、按鈕改為「申請帳號」，成功後顯示「已送出申請，待管理員審核」；登入遇 `pending_approval` 顯示「帳號審核中，請等待管理員開通」；管理員設定面板以「待審核帳號」清單（帳號、申請時間、核准／拒絕按鈕）取代「簽發邀請碼」。
- 文件：更新 `docs/account-sync.md` 與 README「帳號與跨裝置同步」段。

## Capabilities

### New Capabilities

(none)

### Modified Capabilities

- `account-auth`: 註冊由邀請制改為自助申請＋管理員審核；新增帳號狀態與待審核登入拒絕、註冊限流與待審核上限、管理員審核 API；移除邀請碼管理；bootstrap 規則改寫。

## Impact

- Affected specs: `account-auth`
- Affected code:
  - New: worker/migrations/0004_account_status.sql, worker/test/registration.test.js
  - Modified: worker/src/auth.js, worker/src/admin.js, worker/src/session.js, worker/wrangler.jsonc, worker/package.json, worker/test/auth.test.js, worker/test/admin.test.js, worker/test/sync.test.js, worker/test/fsrs-sync.test.js, worker/test/session.test.js, worker/test/d1-stub.js, worker/test/smoke.sh, js/sync-client.js, js/vault-app.js, index.html, css/main.css, scripts/test_sync_client.js, docs/account-sync.md, README.md
  - Removed: worker/src/invites.js
- API：`/auth/register` 請求與回應格式改變；`/admin/invites*` 移除；新增 `/admin/registrations`、`/admin/users/:id/approve`、`/admin/users/:id/reject`。
- 部署：需先對正式 D1 套用 0004 migration，再部署 Worker，最後才發布前端；新增 ratelimits binding（namespace_id 1002）。
