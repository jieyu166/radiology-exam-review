## Context

rex-api（Cloudflare Workers + D1）目前以邀請碼控管註冊：`users` 表只有 `disabled_at` 一種停用狀態，`invites` 表存一次性邀請碼雜湊，註冊成功即發 session。正式環境已有管理者 jieyu166（active）與已停用的 rex-test、test 兩個帳號。前端設定面板有「用邀請碼註冊」表單與管理者「簽發邀請碼」按鈕。登入已有 `LOGIN_LIMITER`（每帳號 5 次／60 秒）與 D1 連續失敗鎖定。

## Goals / Non-Goals

**Goals:**

- 任何人只填帳號、密碼（顯示名稱選填）即可送出申請；申請者在管理員核准前無法登入或同步。
- 管理員在設定面板就能看到待審核清單並核准／拒絕，不需要 wrangler 或 SQL。
- 防止大量灌帳號：註冊有 IP 限流，待審核總數有上限。
- migration 可安全套用到既有正式資料：既有帳號不需重新審核，已停用帳號維持停用。

**Non-Goals:**

- 不做 email／通知（管理員需自行開設定面板查看）。
- 不提供「重新申請」或「解除拒絕」：被拒絕帳號的帳號名稱維持被佔用；需要時由管理員以 SQL 處理。
- 不做自動清除過期的待審核申請。
- 不改登入鎖定、PBKDF2、session、同步 API 的既有行為（除了 session 需檢查 status）。

## Decisions

### 帳號狀態欄位 users.status

在 `users` 新增 `status TEXT NOT NULL DEFAULT 'active' CHECK (status IN ('pending','active','rejected'))`，另加 `reviewed_at INTEGER`、`reviewed_by INTEGER REFERENCES users(id)` 與索引 `idx_users_status (status, created_at)`。SQLite 的 `ALTER TABLE ADD COLUMN` 允許常數預設值與 CHECK，既有列自動得到 `active`，不需重建表（重建會牽動 sessions／attempts 等外鍵）。停用沿用 `disabled_at`，與 status 正交：已停用帳號 status 為 active 但 `disabled_at` 不為空，仍無法登入。
替代方案：只用 `approved_at IS NULL` 表示待審核——但無法區分「待審」與「已拒絕」，錯誤碼會含糊，故不採用。

### 登入時先驗密碼再回報 pending_approval／rejected

登入流程維持「限流 → 鎖定檢查 → 驗密碼」，只有密碼正確後才依 status 回 403 `pending_approval` 或 `rejected`；密碼錯或帳號不存在仍一律 401 `auth_failed`。如此只有知道密碼的申請者本人看得到審核狀態，不會向第三者洩漏帳號是否存在或狀態。待審核／拒絕且密碼正確時不累計失敗、也不清除既有計數以外的狀態（呼叫 clearFailures，避免申請者反覆查詢狀態被鎖）。拒絕時同時寫入 `disabled_at`，讓 session 查詢與既有停用邏輯一致。

### Session 查詢要求 status = active

`lookupSession` 額外要求 `u.status = 'active'`，作為縱深防禦：即使 bootstrap 以外的路徑意外產生了非 active 帳號的 session，也一律 401。

### 註冊限流 REGISTER_LIMITER 與待審核上限

新增 ratelimits binding `REGISTER_LIMITER`（namespace_id 1002，每 60 秒 3 次），以 `CF-Connecting-IP` 為 key（缺少時用 `unknown`），在任何驗證與 PBKDF2 運算前檢查，超過回 429 `rate_limited`。binding 不存在（本機測試）時略過，與 `LOGIN_LIMITER` 一致。
待審核上限以單一條件式 `INSERT INTO users (...) SELECT ... WHERE (SELECT COUNT(*) FROM users WHERE status = 'pending') < ?` 完成，`meta.changes = 0` 即回 503 `registration_queue_full`；上限預設 50，可用環境變數 `MAX_PENDING_ACCOUNTS` 覆寫。單一語句避免「先數再插」的競態。
替代方案：以帳號名稱為 key 限流——攻擊者換名稱即可繞過，故用 IP。

### 移除邀請碼程式碼、保留 invites 表

刪除邀請碼模組 `worker/src/invites.js`、`/admin/invites*` 路由、前端 `SyncClient.createInvite` 與「簽發邀請碼」按鈕。理由：功能已不使用，保留路由只會增加攻擊面與維護成本。D1 `invites` 表保留不刪：其中有歷史紀錄（誰邀請誰），`DROP TABLE` 不可逆且對功能無益；migration 不碰它。

### BOOTSTRAP_INVITE_CODE 改為 bootstrapCode 首位管理員

全新部署沒有任何 active 帳號時無人能審核，因此保留 secret `BOOTSTRAP_INVITE_CODE`（名稱不改，避免重設 secret），請求欄位改名為 `bootstrapCode`。條件由「users 表為空」改為「沒有任何 active 帳號」，避免他人先送出待審核申請就讓 bootstrap 永久失效。成功時直接建立 active 帳號並發 session（`bootstrap: true`）。正式環境已有 active 管理者，故 bootstrapCode 在正式環境實際上永遠被忽略。

### 管理員審核 API 與前端待審核清單

新增 `GET /admin/registrations`、`POST /admin/users/:id/approve`、`POST /admin/users/:id/reject`，均經 `requireAdmin`。approve／reject 以 `UPDATE ... WHERE id = ? AND status = 'pending'` 確保只處理待審核帳號，`changes = 0` 回 404 `registration_not_found`。前端在管理員登入（或開啟面板、按「重新整理」）時載入清單，以 `textContent`／事件委派渲染，不使用 inline handler，符合既有 CSP。

## Implementation Contract

**行為**

- 註冊：`POST /auth/register {username, password, displayName?, bootstrapCode?}`。
  - 一般情況 → 201 `{status: "pending", user: {username, displayName}}`，無 token。
  - bootstrap 成立 → 201 `{token, expiresAt, user: {id, username, displayName, role}, bootstrap: true, status: "active"}`。
  - 錯誤：429 `rate_limited`、400 `invalid_username`／`invalid_password`、409 `username_taken`、503 `registration_queue_full`。
- 登入：既有 200／401／423／429 不變；新增 403 `pending_approval`、403 `rejected`（僅密碼正確時）。
- 管理員：
  - `GET /admin/registrations` → 200 `{registrations: [{id, username, displayName, createdAt}]}`（依 created_at 升冪）。
  - `POST /admin/users/:id/approve`、`POST /admin/users/:id/reject` → 200 `{ok: true}`；非 pending 或不存在 → 404 `registration_not_found`。
  - `GET /admin/users` 每筆加 `status`。
  - `/admin/invites*` → 404 `not_found`；非 admin → 403。
- 前端 `SyncClient`：
  - `register(username, password, displayName)` 回傳伺服器資料，只有回應含 token（bootstrap）時才存 session。
  - 新增 `listRegistrations()`、`approveRegistration(id)`、`rejectRegistration(id)`；移除 `createInvite`。
- 前端訊息：
  - 申請成功：「已送出申請，待管理員審核」。
  - `pending_approval`：「帳號審核中，請等待管理員開通」。
  - `rejected`：「帳號申請未通過，如有疑問請聯絡管理員」。
  - `registration_queue_full`：「目前待審核申請已滿，請稍後再試或聯絡管理員」。
  - `rate_limited`：「申請過於頻繁，請稍後再試」。

**資料**

- migration `0004_account_status.sql`：
  - 只 `ALTER TABLE users ADD COLUMN`（status、reviewed_at、reviewed_by）。
  - `CREATE INDEX idx_users_status`。
  - 不改其他表。
- 既有列：status = active；`disabled_at` 不變。

**驗收**

- `cd worker && npm test` 全數通過，至少涵蓋：
  - 註冊→pending→登入 403→管理員核准→登入 200。
  - 拒絕→登入 403 rejected、再核准 404。
  - member 呼叫審核 API 403。
  - 待審核上限 503。
  - REGISTER_LIMITER 429。
  - bootstrap 只在無 active 帳號時有效。
  - pending 帳號 session 401。
  - `/admin/invites` 404。
  - migration 在含既有帳號（含停用帳號）的資料庫上套用後狀態正確。
- `node scripts/test_sync_client.js` 通過，涵蓋 register 不存 session 與 pending_approval 錯誤碼。
- `python scripts/test_deploy_workflow.py` 仍通過。

**範圍**

- 在範圍內：
  - worker 的 auth／admin／session 程式、wrangler 設定、migration、worker 測試與 smoke 腳本。
  - `js/sync-client.js`、`js/vault-app.js` 帳號面板、`index.html` 帳號區塊、`css/main.css` 清單樣式、`scripts/test_sync_client.js`。
  - `docs/account-sync.md`、README 帳號段。
- 不在範圍內：
  - 部署與遠端 migration、vault 內容。
  - 同步 API、通知機制、`invites` 表刪除。

## Risks / Trade-offs

- [前端先於 Worker 上線，舊 Worker 仍要求邀請碼] → 部署順序固定為：遠端 migration → Worker → 前端；文件寫明。
- [Worker 先上線但 migration 未套用，查詢 status 欄位失敗導致登入 500] → migration 必須先於 Worker 部署；migration 只做 ADD COLUMN，舊 Worker 不受影響，可提前套用。
- [以 IP 限流在共用 NAT（醫院網路）下可能誤擋] → 上限每分鐘 3 次已足夠正常申請；被擋只需等一分鐘。
- [攻擊者灌滿 50 個待審核名額阻擋正常申請] → 管理員可在面板批次拒絕；上限可用 `MAX_PENDING_ACCOUNTS` 調整；IP 限流使灌滿需時。
- [被拒絕帳號名稱永久佔用] → 接受；需要時管理員以 SQL 刪除該列。
- [ratelimits binding 為 eventually consistent、非精確計數] → 只作第一層；待審核上限為第二層硬限制。

## Migration Plan

1. 本機：`cd worker && npx wrangler d1 migrations apply rex-progress --local` 驗證。
2. 正式：`npx wrangler d1 migrations apply rex-progress --remote`（僅新增欄位與索引，舊 Worker 相容）。
3. `npx wrangler deploy`（新增 REGISTER_LIMITER binding）。
4. 推送前端（GitHub Pages）。
5. 回滾：Worker 可 `wrangler rollback` 至前一版；新增欄位留在 D1 對舊版無害，不需反向 migration。待審核帳號在舊版 Worker 下 status 不被讀取，但舊版仍需邀請碼才能註冊，pending 帳號在舊版可登入——若需回滾，先拒絕或刪除所有 pending 帳號。
