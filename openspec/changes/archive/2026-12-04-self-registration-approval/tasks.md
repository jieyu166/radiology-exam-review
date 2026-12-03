## 1. D1 migration

- [x] 1.1 依「帳號狀態欄位 users.status」新增 `worker/migrations/0004_account_status.sql`：`users` 加 `status`（預設 active，CHECK pending/active/rejected）、`reviewed_at`、`reviewed_by` 與索引 `idx_users_status`；驗證：worker 測試中以 0001–0003 建出含 active 與 disabled 帳號的資料庫後再套 0004，斷言既有帳號 status 為 active、停用帳號 `disabled_at` 保留（`worker/test/registration.test.js` 的 migration 測試）。

## 2. Worker 後端

- [x] 2.1 實作 Self-service registration pending administrator approval：`/auth/register` 不讀邀請碼，新帳號 status pending、回 201 `{status:"pending", user}` 且無 token，撞名回 409 `username_taken`；驗證：`worker/test/registration.test.js` 的註冊與撞名測試。
- [x] 2.2 實作 Bootstrap of the first administrator（設計「BOOTSTRAP_INVITE_CODE 改為 bootstrapCode 首位管理員」）：無 active 帳號時 `bootstrapCode` 等於 secret 才建立 active 帳號並發 session，否則走 pending；驗證：`worker/test/auth.test.js` bootstrap 測試。
- [x] 2.3 實作 Registration abuse limits（設計「註冊限流 REGISTER_LIMITER 與待審核上限」）：`REGISTER_LIMITER` 以 `CF-Connecting-IP` 限流回 429、以單一條件式 INSERT 限制待審核上限 `MAX_PENDING_ACCOUNTS`（預設 50）回 503 `registration_queue_full`，並在 `worker/wrangler.jsonc` 新增 binding（namespace_id 1002，3 次／60 秒）；驗證：`worker/test/registration.test.js` 限流與上限測試。
- [x] 2.4 實作 Pending and rejected accounts cannot log in（設計「登入時先驗密碼再回報 pending_approval／rejected」）：密碼正確才回 403 `pending_approval`／`rejected`，密碼錯仍 401 `auth_failed` 同訊息；驗證：`worker/test/registration.test.js` 登入狀態測試。
- [x] 2.5 更新 Bearer session tokens 行為（設計「Session 查詢要求 status = active」）：`lookupSession` 對非 active 帳號回 null，受保護路由回 401；驗證：`worker/test/session.test.js` 新增 pending／rejected 案例。
- [x] 2.6 實作 Administrator registration review and user management（設計「管理員審核 API 與前端待審核清單」後端部分）：`GET /admin/registrations`、`POST /admin/users/:id/approve`、`POST /admin/users/:id/reject`（非 pending 回 404 `registration_not_found`），`GET /admin/users` 含 status，member 一律 403；驗證：`worker/test/admin.test.js`。
- [x] 2.7 依「移除邀請碼程式碼、保留 invites 表」移除 Invite-only registration 與 Administrator invite and user management 的程式：刪除 `worker/src/invites.js` 與 `/admin/invites*` 路由，invites 表不動；驗證：`worker/test/admin.test.js` 斷言 `/admin/invites` 回 404，且 `grep invites worker/src` 只剩註解或無結果。

## 3. Worker 測試與腳本

- [x] 3.1 調整既有 worker 測試（auth、admin、sync、fsrs-sync、session、d1-stub）改用 bootstrapCode 與「註冊＋管理員核准」流程取得 token，並更新 `worker/test/smoke.sh` 改送 `bootstrapCode` 與驗證 pending 註冊回 201；驗證：`cd worker && npm test` 全數通過。

## 4. 前端

- [x] 4.1 實作 Self-registration and review UI 的客戶端：`js/sync-client.js` 的 `register(username, password, displayName)` 只在回應含 token 時存 session，新增 `listRegistrations`、`approveRegistration`、`rejectRegistration`，移除 `createInvite`；驗證：`node scripts/test_sync_client.js` 新增 pending 註冊不存 session、`pending_approval` 錯誤碼、審核 API 呼叫的斷言。
- [x] 4.2 實作 Self-registration and review UI 的設定面板：`index.html` 註冊表單移除邀請碼欄位、按鈕改「申請帳號」「送出申請」，以「待審核帳號」清單（帳號、申請時間、核准／拒絕）取代簽發邀請碼按鈕；`js/vault-app.js` 顯示「已送出申請，待管理員審核」「帳號審核中，請等待管理員開通」等訊息並以事件委派處理核准／拒絕；`css/main.css` 加清單樣式；驗證：`python scripts/test_vault_site.py` 與以本機靜態伺服器手動檢查表單無邀請碼欄位。

## 5. 文件

- [x] 5.1 更新 `docs/account-sync.md`（API 契約表、架構、部署步驟與順序、bootstrapCode 說明、invites 表保留理由）與 README「帳號與跨裝置同步」段，描述自助申請＋管理員審核；驗證：內容審閱，`grep -n 邀請碼 README.md docs/account-sync.md` 只剩歷史／保留說明。
