## Context

rex-api（`worker/`，Cloudflare Workers + D1 `rex-progress`，純 JS ESM）已有帳號密碼登入（PBKDF2-SHA256 100k）、Bearer token session（30 天，前端存 localStorage）、自助申請＋管理員審核（users.status pending/active/rejected）、停用（disabled_at）、錯誤回報（reports，migration 0006）與設定同步。管理員由 `ADMIN_USERNAMES` 決定，所有 `/admin/*` 先過 `requireAdmin`。正式部署由維護者在本機以 wrangler 執行；`deploy-worker.yml` 在沒有 CI secrets 時只跑測試。前端設定面板「帳號與同步」區由 `js/vault-app.js` 的帳號函式群控制，另有兩個 helper 同時修改手機版面與效能相關檔案，本變更只動帳號／管理員區塊。

## Goals / Non-Goals

**Goals:**

- 使用者：登出所有裝置、變更密碼、臨時密碼登入後強制改密碼、查看自己的回報狀態。
- 管理員：重設密碼（一次性臨時密碼）、解除拒絕、刪除未啟用申請、停用／啟用、帳號表格、審核紀錄、回報處理備註。
- 維運：本機 D1 備份腳本與排程說明；文件說明 CI 目前只跑測試。
- 所有 D1 變更為相容新增，舊版 Worker 在新 schema 上仍可運作。

**Non-Goals:**

- 不做 email／簡訊找回密碼（沒有寄信基礎設施）。
- 不做臨時密碼的到期時間（列為待決事項；目前以強制改密碼＋只顯示一次控制風險）。
- 不刪除有作答資料或曾經 active 的帳號；不做帳號資料匯出。
- 不建立 GitHub Actions 備份 workflow、不建立 Windows 排程、不設定任何 CI secret。
- 不改 invites 表、不改既有的核准／拒絕語意與錯誤碼。

## Decisions

### 強制改密碼在 requireUser 集中把關

`lookupSession` 多選 `users.must_change_password`，`requireUser(request, env, now, {allowPasswordChange})` 在旗標為 1 且呼叫端未允許時丟 403 `password_change_required`。只有 `/auth/me`、`/auth/change-password`、`/auth/logout-all` 允許（`/auth/logout` 本來就不需 requireUser）。替代方案是只在前端擋，但臨時密碼曾被管理員看見，等同共用密碼，伺服器端必須限制。用 403 而非 401，避免前端清掉 session。

### 臨時密碼格式與產生

16 字元、32 字母表 `ABCDEFGHJKLMNPQRSTUVWXYZ23456789`（去除易混淆的 I、O、0、1），`crypto.getRandomValues` 取 bytes 後 `b % 32`（256 是 32 的倍數，無偏差），共 80 bits，以 `-` 每 4 字分組。長度 19 符合既有 8–128 規則，沿用 PBKDF2 雜湊。只在回應 JSON（`Cache-Control: no-store`）出現一次，不寫 console、不寫 audit note。

### 刪除申請以單一條件式 DELETE 保護資料

`DELETE FROM users WHERE id = ? AND status IN ('pending','rejected') AND NOT EXISTS(...)`（attempts、bookmarks、exam_results、fsrs_cards、fsrs_review_logs、user_settings、reports）。狀態轉換上 active 是終點（沒有任何端點把 active 改回 pending／rejected），所以 pending／rejected 即「從未啟用」；NOT EXISTS 是第二層保險。sessions 有 ON DELETE CASCADE；admin_audit 的 target_id 刻意不設外鍵，刪除後紀錄保留。另刪除該 username 的 login_attempts 列以完整釋出名稱。用 `DELETE` method（CORS 已允許）。

### 解除拒絕回到 pending 並清除審核欄位

rejected → pending，同時清 `disabled_at`（拒絕時寫入）、`reviewed_at`、`reviewed_by`；歷史改由 admin_audit 保留。不套用待審核上限（管理員主動操作）。

### 審核紀錄寫入時機

先執行條件式 UPDATE／DELETE，確認 `meta.changes > 0` 後再 INSERT audit；重設密碼把「改雜湊＋刪 session＋清鎖定＋寫 audit」放同一個 `DB.batch`（交易）。替代方案是全部用 batch + `changes()` 條件 INSERT，但依賴 D1 batch 內 `changes()` 行為，可測性差。代價是極少數情況下動作成功但 audit 寫入失敗（會回 500，管理員可重試觀察）。audit 新增 `actor_username` 與 `target_label` 快照，帳號刪除後仍可讀。

### 回報備註

`reports.admin_note`（≤ 500 字）在 resolve／dismiss 時寫入，同時當作 audit note；使用者在 `GET /reports/mine` 看得到。所有管理員動作 body 改為「選填 JSON」：空 body 或 `{}` 都接受，`note` 非字串或超過 500 字回 400 `invalid_note`。reset-password 忽略 note，確保 audit 不會出現與密碼相關的自由文字。

### 變更密碼限流與 session 處理

新增 ratelimits binding `PASSWORD_LIMITER`（namespace_id 1004，5 次／60 秒，key `password:<userId>`），在驗證舊密碼前呼叫，防止偷到 token 的人暴力猜舊密碼。成功後刪除該使用者「其他」session、保留目前這台。舊密碼錯誤回 400 `current_password_incorrect`，不計入登入鎖定。

### CSRF

token 放在 `Authorization: Bearer` header，由前端 JS 從 localStorage 讀出附加；瀏覽器不會自動附帶，跨站表單或 `<img>` 無法設定此 header，且 CORS 只允許 `ALLOWED_ORIGINS`，自訂 header 需 preflight。因此變更密碼、重設密碼、登出所有裝置不需另加 CSRF token；主要威脅改為 XSS，前端所有使用者文字一律 text node。

### 前端模組切分

新增 `js/account-admin.js`（`AccountAdmin`）：標籤對照、可用動作計算、密碼表單驗證、錯誤碼中文訊息、帳號表格列／audit 項目／我的回報項目的 DOM 產生（只用 createElement + textContent），可用 node 假 DOM 測試。`js/vault-app.js` 只在帳號／管理員函式群接線；`js/sync-client.js` 新增 API 包裝；`css/main.css` 新樣式附加在檔尾並以註解標明。

### D1 備份腳本

`scripts/backup_d1.py`（Python 標準函式庫）：在 `worker/` 執行 `npx wrangler d1 export rex-progress --remote --output <file>`，預設輸出 `Path.home()/rex-backups`，拒絕 repo 內路徑（exit 2），逐步列印進度並在匯出期間每 5 秒列印已耗時，驗證檔案非空，依檔名排序保留最近 N 份（預設 8）。純函式（檔名、路徑判斷、保留清單、指令組合）以 `scripts/test_backup_d1.py` 測試；不在測試中呼叫 wrangler。

## Implementation Contract

**Behavior**

- 使用者：設定面板有「變更密碼」「登出所有裝置」與「我的回報」；臨時密碼登入後只看到改密碼表單，改完自動同步。
- 管理員：設定面板有「帳號管理」表格、「審核紀錄」清單；重設密碼後在畫面上方顯示一次臨時密碼與「複製」「我已記下」按鈕；回報清單每筆未處理回報有「處理備註（選填）」輸入框。
- 維運者：`python scripts/backup_d1.py` 產生 `%USERPROFILE%\rex-backups\rex-progress-YYYYMMDD-HHMMSS.sql`。

**Interface / data shape**

- `POST /auth/logout-all` → 200 `{ok, revoked}`；`POST /auth/change-password {currentPassword, newPassword}` → 200 `{ok, user}`；`GET /reports/mine` → 200 `{reports:[{id, kind, targetId, category, message, status, adminNote, createdAt, resolvedAt}]}`。
- `/auth/login`、`/auth/me` 的 `user` 新增 `mustChangePassword: boolean`。
- `GET /admin/users` 每筆新增 `lastLoginAt`、`mustChangePassword`；`POST /admin/users/:id/enable|unreject` → 200 `{ok}`；`POST /admin/users/:id/reset-password` → 200 `{ok, username, temporaryPassword}`；`DELETE /admin/users/:id` → 200 `{ok}`；`GET /admin/audit?limit=1..100` → 200 `{entries:[{id, actor:{id, username}, action, targetType, targetId, targetLabel, note, createdAt}]}`。
- `POST /admin/reports/:id/resolve|dismiss` 接受選填 `{note}`；`GET /admin/reports` 每筆新增 `adminNote`。
- 錯誤碼：`password_change_required`(403)、`current_password_incorrect`(400)、`password_unchanged`(400)、`invalid_password`(400)、`rate_limited`(429)、`cannot_reset_self`(400)、`user_not_found`(404)、`invalid_state`(409)、`user_not_deletable`(409)、`invalid_note`(400)。
- 前端 `SyncClient`：`logoutAll()`、`changePassword(current, next)`、`listMyReports()`、`listUsers()`、`enableUser(id)`、`disableUser(id)`、`unrejectUser(id)`、`deleteRegistration(id)`、`resetUserPassword(id)`、`listAudit(limit)`、`resolveReport(id, note)`、`dismissReport(id, note)`；`status()` 新增 `mustChangePassword`。

**Failure modes**

- 舊 Worker + 新前端：新端點回 404，前端顯示「伺服器尚未支援此功能」，不影響作答與同步。
- 新 Worker + 未套 migration：session 查詢失敗回 500 → 部署順序必須先 migration。
- 備份失敗：exit 1、刪除不完整檔、不執行保留清理。

**Acceptance criteria**

- `cd worker && npm test` 全過，新增測試涵蓋每個新端點的 401／403、狀態轉換、刪除保護、must_change_password 流程與 audit 寫入。
- deploy-pages.yml 列出的所有 node／python 測試（含新增 `scripts/test_account_admin.js`）與四個建置腳本 exit 0；`python scripts/test_backup_d1.py` 通過。
- `wrangler dev --local` + 本機靜態伺服器瀏覽器實測：登出所有裝置、重設密碼→臨時密碼登入被要求改密碼、解除拒絕與刪除申請、audit 清單、我的回報；`worker/test/smoke.sh` 通過。

**Scope boundaries**

- In scope：`worker/`、`js/sync-client.js`、`js/account-admin.js`、`js/report-dialog.js` 的管理員清單項目、`js/vault-app.js` 帳號／管理員函式、`index.html` 設定面板帳號區與 script 版本字串、`css/main.css` 檔尾、`scripts/backup_d1.py`、文件。
- Out of scope：手機版面與導覽、content-store／service worker／CSP、vault 內容、`docs/reports/`、正式部署與遠端 D1 操作。

## Risks / Trade-offs

- [管理員看得到臨時密碼] → 只顯示一次、強制改密碼、改密碼前其他 API 全部 403；文件提醒以私訊交付。
- [臨時密碼無到期時間] → 列為待決；管理員可再次重設或停用帳號使其失效。
- [audit 與動作非同一交易] → 只在動作成功後寫入；重設密碼走 batch；失敗時回 500 可察覺。
- [刪除誤判] → active 為終點狀態＋NOT EXISTS 七張表＋前端確認對話框；只有 pending／rejected 顯示刪除按鈕。
- [備份檔含所有密碼雜湊與作答資料] → 預設放 repo 外、.gitignore 雙保險、文件提醒不要放雲端同步資料夾公開分享。

## Migration Plan

1. `cd worker && npx wrangler d1 migrations apply rex-progress --remote`：套用 0007（只 ADD COLUMN 與 CREATE TABLE；舊 Worker 不讀新欄位，可先套）。
2. `npx wrangler deploy`：新 Worker（新增 PASSWORD_LIMITER binding）。
3. 推前端（GitHub Pages）。
4. 回滾：`npx wrangler rollback`；新欄位與 admin_audit 留在 D1 對舊版無害，但舊版不檢查 must_change_password，回滾前應請被重設的使用者先改密碼或由管理員停用。
