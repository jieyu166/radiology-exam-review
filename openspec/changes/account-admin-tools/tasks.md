## 1. D1 migration 與 Worker 後端

- [x] 1.1 新增 D1 migration 0007（設計「審核紀錄寫入時機」「回報備註」）：`users.must_change_password`、`users.last_login_at`、`reports.admin_note`、`admin_audit` 表與索引，只用 ADD COLUMN／CREATE TABLE 並在檔頭註明對既有資料的影響；驗證：`worker/test/account-admin.test.js` 以全部 migrations 建庫，既有列 must_change_password 為 0、audit CHECK 拒絕未知 action。
- [x] 1.2 實作 Forced password change after an administrator reset（設計「強制改密碼在 requireUser 集中把關」）：`lookupSession` 帶出 `mustChangePassword`，`requireUser` 對未允許路由回 403 `password_change_required`，登入與 `/auth/me` 回傳旗標並記錄 `last_login_at`；驗證：`worker/test/self-service.test.js` 臨時密碼登入後 `/sync/snapshot`、`/reports` 為 403，改密碼後同 token 200。
- [x] 1.3 實作 Logout from all devices 與 Self-service password change（設計「變更密碼限流與 session 處理」「CSRF」）：`POST /auth/logout-all`、`POST /auth/change-password`、`PASSWORD_LIMITER` binding（namespace_id 1004，5 次／60 秒）加入 `worker/wrangler.jsonc` 與測試 stub；驗證：`worker/test/self-service.test.js` 兩裝置同時失效、未登入 401、驗證表格五種錯誤、改密碼後其他 session 401 而目前 session 保留。
- [x] 1.4 實作 Administrator resets a password with a one-time temporary password（設計「臨時密碼格式與產生」）：`POST /admin/users/:id/reset-password` 產生 80 bits 臨時密碼、設旗標、刪 session、清鎖定、batch 寫 audit（note NULL）；驗證：`worker/test/account-admin.test.js` 格式 regex、舊 token 401、臨時密碼登入帶旗標、自己 400、pending 409、audit 不含密碼字串。
- [x] 1.5 實作 Administrator reopens or deletes registrations 與 Administrator disables and enables accounts（設計「刪除申請以單一條件式 DELETE 保護資料」「解除拒絕回到 pending 並清除審核欄位」）：`POST /admin/users/:id/unreject|enable`、`DELETE /admin/users/:id`、disable 寫 audit；驗證：`worker/test/account-admin.test.js` 解除拒絕後可核准登入、刪除後帳號名稱可重新申請、active 與有作答資料的帳號 409、enable 後可登入。
- [x] 1.6 實作 Account table and audit log in the settings panel 的後端與 Administrator endpoints require an administrator session（設計「審核紀錄寫入時機」「回報備註」）：新增 `worker/src/audit.js`，核准／拒絕／回報處理寫 audit，`GET /admin/audit`、`GET /admin/users` 增欄位、resolve／dismiss 接受 `{note}` 並存 `admin_note`；驗證：`worker/test/account-admin.test.js` 每個新端點未登入 401、member 403、失敗動作不寫 audit、note 超過 500 字 400。
- [x] 1.7 實作 Reporters see the status of their own reports 的 API：`GET /reports/mine` 只回自己的回報與 `adminNote`；驗證：`worker/test/self-service.test.js` 兩位使用者互不可見、未登入 401；`cd worker && npm test` 全過。
- [x] 1.8 更新 `worker/test/smoke.sh` 加入 logout-all、change-password、我的回報與 audit 的 curl 步驟；驗證：本機 `wrangler dev --local` 跑 smoke 輸出 SMOKE PASS。

## 2. 前端

- [x] 2.1 擴充 `js/sync-client.js`（設計「前端模組切分」）：logoutAll、changePassword、listMyReports、listUsers、enable／disable／unreject／delete／resetUserPassword、listAudit、resolve／dismiss 帶 note，session 保存 `mustChangePassword`、403 `password_change_required` 時更新旗標；驗證：`node scripts/test_sync_client.js` 新增路徑、method、body 與旗標斷言。
- [x] 2.2 新增 `js/account-admin.js`（`AccountAdmin`）純函式與 DOM 產生器：狀態／動作標籤、userActions、validatePasswordChange、errorMessage、renderUserRow、renderAuditItem、renderMyReportItem；`js/report-dialog.js` 回報清單項目加處理備註輸入與顯示管理員備註；驗證：`node scripts/test_account_admin.js`（假 DOM 禁用 innerHTML）與 `node scripts/test_report_dialog.js`，並把新測試加入 `.github/workflows/deploy-pages.yml`。
- [x] 2.3 設定面板接線（`index.html` 帳號區、`js/vault-app.js` 帳號／管理員函式）：變更密碼表單與強制改密碼模式、登出所有裝置、我的回報、帳號管理表格、臨時密碼一次性顯示與複製、審核紀錄、回報備註；`css/main.css` 檔尾附加標明區段的樣式；`index.html` 改過的 js／css 版本字串改為 `admin-tools-20261204`；驗證：瀏覽器實測（任務 4.2）。

## 3. 備份與文件

- [x] 3.1 實作 Local D1 backup script 與 Backup files never enter git（設計「D1 備份腳本」）：`scripts/backup_d1.py`（預設 `%USERPROFILE%\rex-backups`、拒絕 repo 內路徑、進度訊息、保留 N 份、--dry-run）、`.gitignore` 加 `rex-backups/` 與 `rex-progress-*.sql`；驗證：`python scripts/test_backup_d1.py` 與 `git check-ignore` 兩項斷言。
- [x] 3.2 實作 Scheduling and CI deployment documentation：`docs/account-sync.md` 新增 API、錯誤碼、部署順序、備份與 schtasks 範例、GitHub Actions 備份說明、CI 只跑測試與所需 secrets；README 補同樣的部署說明；驗證：內容審閱含 `schtasks /Create /SC WEEKLY` 與兩個 secret 名稱。

## 4. 驗證

- [x] 4.1 執行 worker 測試、deploy-pages.yml 列出的全部測試與四個建置腳本（audit、build_vault_site、validate_vault_site、build_static_site）；驗證：全部 exit 0。
- [x] 4.2 以 `wrangler dev --local` + dist 靜態伺服器做瀏覽器實測：登出所有裝置、管理員重設密碼後使用者臨時密碼登入被要求改密碼、解除拒絕與刪除申請、審核紀錄、我的回報；測完刪除本機測試帳號與 localStorage；驗證：頁面文字與網路回應確認。
