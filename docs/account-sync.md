# 帳號與學習進度同步（rex-api）

Spectra change：`account-progress-sync`（2026-10-10）；註冊改為自助申請＋管理員審核：`self-registration-approval`（2026-12-04）；錯誤回報：`error-reports-and-concept-names`（2026-12-04）；帳號自助與管理員工具、D1 備份：`account-admin-tools`（2026-12-04）。內容（題目、概念）仍由 vault 編譯成靜態檔；後端只存帳號與學習狀態。

## 架構

```
GitHub Pages（index.html + js/，零建置）
  ├─ js/data-loader.js   rex_progress v3：attempts（append-only）、bookmarks、examHistory、outbox、sync
  ├─ js/attempt-outbox.js 離線佇列：啟動／online／回前景／pagehide 觸發，循序分批（≤40）補送，首敗即停
  ├─ js/question-timer.js 單題計時（只算可見區間，10 分鐘 outlier）
  ├─ js/sync-client.js    fetch 包裝：Bearer token、login/register/logout/me/pushOutbox/pullSnapshot、listRegistrations/approveRegistration/rejectRegistration、submitReport/listReports/resolveReport/dismissReport、logoutAll/changePassword/listMyReports、listUsers/disableUser/enableUser/unrejectUser/deleteRegistration/resetUserPassword/listAudit
  ├─ js/account-admin.js  帳號表格列、審核紀錄、我的回報的 DOM 產生器與標籤、密碼表單驗證（只用 text node）
  └─ js/report-dialog.js  「回報錯誤」按鈕（題卡詳解區、概念頁）、回報表單、管理員回報清單項目
          │  Authorization: Bearer <token>（不用 cookie：github.io ↔ workers.dev 跨站，Safari 擋第三方 cookie）
          ▼
Cloudflare Worker rex-api（worker/，plain JS ES module，wrangler.jsonc）
  ├─ /auth/*   自助申請（待審核，REGISTER_LIMITER + 待審核上限）、登入（LOGIN_LIMITER + D1 鎖定）、登出、登出所有裝置、變更密碼（PASSWORD_LIMITER）、me
  ├─ /admin/*  待審核清單／核准／拒絕／解除拒絕／刪除申請、使用者列表／停用／啟用／重設密碼、審核紀錄、錯誤回報列表／處理（role=admin）
  ├─ /sync/*   attempts／bookmarks／exams 上傳、snapshot 下載
  ├─ /reports  登入使用者送出錯誤回報（REPORT_LIMITER + 每人 open 上限）、GET /reports/mine 查自己的回報
  └─ D1 rex-progress：users（含 status、must_change_password、last_login_at）、sessions、login_attempts、attempts、bookmarks、exam_results、reports（含 admin_note）、admin_audit（invites 表保留但已停用）
```

## 資料模型

- `attempts`：`UNIQUE(user_id, client_id)`，`INSERT OR IGNORE` → 重送冪等；欄位 chosen A–E／null、is_correct、source card|exam|legacy、elapsed_ms 0–1,800,000、confidence 1–3、source_sha256、client_ts。API 永不更新或刪除。
- `bookmarks`：`(user_id, question_id)` 主鍵，`updated_at` 新者勝。
- `exam_results`：`UNIQUE(user_id, client_id)` append-only。
- `sessions`：只存 token 的 SHA-256，30 天到期，`last_used_at` 每 5 分鐘最多更新一次。
- `users.password_hash`：`$pbkdf2-sha256$i=<n>$<salt>$<hash>`（PHC，base64url）。登入時若 `<n>` 低於目前設定會透明重雜湊。
- `users.status`：`pending`（申請中，不能登入）／`active`／`rejected`（被拒絕，同時寫入 `disabled_at`）；`reviewed_at`、`reviewed_by` 記錄審核時間與審核者。停用（`disabled_at`）與 status 互相獨立：停用的 active 帳號仍不能登入。session 查詢同時要求 `status = 'active'` 且未停用。
- `invites`：邀請制時代的表，2026-12-04 起不再有任何程式讀寫；保留歷史紀錄（誰邀請了誰），不做不可逆的 `DROP TABLE`。
- `reports`（migration `0006_reports.sql`）：`user_id`（可為 NULL，`ON DELETE SET NULL`）、`kind` question|concept、`target_id`（題號或概念 id）、`category` answer|explanation|image|layout|other、`message`（1–1000 字）、`page_url`、`source_sha256`、`status` open|resolved|dismissed、`created_at`、`resolved_at`、`resolved_by`。索引 `(status, created_at)`、`(user_id, status)`。0007 起另有 `admin_note`（管理員處理備註，≤ 500 字，回報者可見）。
- `users.must_change_password`（0／1，migration `0007_account_admin_tools.sql`）：管理員重設密碼後為 1，該帳號 session 只能呼叫 `/auth/me`、`/auth/change-password`、`/auth/logout`、`/auth/logout-all`，其他路由 403 `password_change_required`；改密碼成功後歸 0。`users.last_login_at`：每次成功登入寫入。
- `admin_audit`（0007）：`actor_id`（`ON DELETE SET NULL`）、`actor_username`（快照）、`action`（approve／reject／unreject／delete_registration／disable／enable／reset_password／resolve_report／dismiss_report）、`target_type` user|report、`target_id`（不設外鍵，刪除的申請仍留紀錄）、`target_label`（帳號或 `<kind>:<targetId>`）、`note`、`created_at`。只在動作確實改到資料後寫入；重設密碼的 note 固定為 NULL，臨時密碼不會出現在任何資料表或日誌。

## 錯誤回報流程

1. 題卡揭曉後的詳解區與概念頁標題列有「回報錯誤」按鈕。未登入時按下只顯示「請先登入後回報」並開啟設定面板帳號區，不送任何請求。
2. 登入後按下開啟小表單：錯誤類型（答案錯誤／詳解錯誤／圖片錯誤／題目排版／其他）、說明（必填、上限 1000 字）。自動帶入題號或概念 id、目前頁面網址、record 的 `sourceSha256`（回報當下的內容版本，方便管理員判斷是否已修正）。成功顯示「已收到回報，感謝協助」。
3. 防濫用：需登入（帳號需管理員核准）、`REPORT_LIMITER` 每使用者 60 秒 5 次（429 `rate_limited`）、每使用者未處理（open）回報上限 100（`vars.MAX_OPEN_REPORTS_PER_USER`，429 `too_many_open_reports`；上限檢查與寫入為同一條 SQL）。
4. 管理員在設定面板「錯誤回報」清單（狀態篩選：未處理／已處理／不處理／全部）看到題號／概念連結（新分頁開啟）、類型、說明、回報者、時間，按「標記已處理」或「不處理」。所有使用者文字以 text node 呈現。

## 帳號申請與審核流程

1. 使用者在設定面板「帳號與同步」按「申請帳號」，填帳號（3–32 字，英數開頭，可含 `_ . -`）、顯示名稱（選填）、密碼（8–128 字）後送出。成功顯示「已送出申請，待管理員審核」，不會登入。
2. 審核前登入：密碼正確時顯示「帳號審核中，請等待管理員開通」（403 `pending_approval`）；密碼錯誤一律「帳號或密碼錯誤」，不透露帳號是否存在或在審核中。
3. 管理員（`ADMIN_USERNAMES` 內的帳號，目前為 jieyu166）登入後，設定面板出現「待審核帳號」清單（帳號、顯示名稱、申請時間），按「核准」即開通；按「拒絕」需再確認，被拒絕帳號登入時顯示「帳號申請未通過」（403 `rejected`），帳號名稱維持被佔用。
4. 防濫用：同一來源 IP 每 60 秒最多 3 次申請（`REGISTER_LIMITER`，超過 429 `rate_limited`）；待審核帳號總數上限 50（`vars.MAX_PENDING_ACCOUNTS`，超過 503 `registration_queue_full`）。上限檢查與寫入為同一條 SQL，並行請求也不會超過上限。

## API 契約

| 方法 | 路徑 | 說明 | 成功 | 失敗 |
|---|---|---|---|---|
| POST | /auth/register | `{username, password, displayName?, bootstrapCode?}` | 201 `{status: "pending", user: {username, displayName}}`（無 token）；bootstrap 時 201 `{status: "active", token, expiresAt, user, bootstrap: true}` | 429 rate_limited、400 invalid_username／invalid_password、409 username_taken、503 registration_queue_full |
| POST | /auth/login | `{username, password}` | 200 `{token, expiresAt, user}` | 401 auth_failed、403 pending_approval／rejected（僅密碼正確時）、423 locked `{retryAfterSeconds}`、429 rate_limited |
| POST | /auth/logout | Bearer | 200 | — |
| GET | /auth/me | Bearer | 200 `{user, session}` | 401 |
| POST | /sync/attempts | `{items[≤40]}` | 200 `{accepted, ignored, acceptedIds}` | 400 invalid_items `{errors:[{index, reason}]}`、401 |
| POST | /sync/bookmarks | `{items:[{questionId, starred, updatedAt}]}` | 同上 | 同上 |
| POST | /sync/exams | `{items:[exam result]}` | 同上 | 同上 |
| GET | /sync/snapshot?sinceAttemptId=n | Bearer | 200 `{attempts, bookmarks, exams, latestAttemptId}` | 401 |
| GET | /admin/registrations | | 200 `{registrations:[{id, username, displayName, createdAt}]}`（申請時間舊→新） | 403 |
| POST | /admin/users/:id/approve | | 200（pending → active） | 404 registration_not_found |
| POST | /admin/users/:id/reject | | 200（pending → rejected，並設 disabled_at） | 404 registration_not_found |
| GET | /admin/users | | 200 `{users:[{id, username, displayName, role, status, createdAt, disabledAt, reviewedAt}]}` | 403 |
| POST | /admin/users/:id/disable | | 200（該使用者所有 session 失效） | 400 cannot_disable_self、404 |
| POST | /reports | Bearer；`{kind: question\|concept, targetId, category: answer\|explanation\|image\|layout\|other, message, pageUrl?, sourceSha256?}` | 201 `{ok: true, id}`（status open） | 401 unauthorized、429 rate_limited／too_many_open_reports、400 invalid_kind／invalid_target／invalid_category／invalid_message／invalid_page_url／invalid_source_sha256 |
| GET | /admin/reports?status=open\|resolved\|dismissed\|all | 預設 open，最多 500 筆 | 200 `{reports:[{id, kind, targetId, category, message, pageUrl, sourceSha256, status, createdAt, resolvedAt, resolvedBy, reporter:{id, username, displayName}}]}`（新→舊） | 400 invalid_status、403 |
| POST | /admin/reports/:id/resolve | | 200（open → resolved，記錄 resolved_at／resolved_by） | 404 report_not_found |
| POST | /admin/reports/:id/dismiss | | 200（open → dismissed） | 404 report_not_found |
| POST | /auth/logout-all | Bearer（需改密碼時也可用） | 200 `{ok, revoked}`（刪除本人所有 session，含目前這台） | 401 |
| POST | /auth/change-password | Bearer；`{currentPassword, newPassword}` | 200 `{ok, user}`（`mustChangePassword: false`；其他 session 失效、目前這台保留） | 401、400 current_password_incorrect／invalid_password／password_unchanged、429 rate_limited |
| GET | /reports/mine | Bearer | 200 `{reports:[{id, kind, targetId, category, message, status, adminNote, createdAt, resolvedAt}]}`（只含本人，新→舊，最多 200） | 401、403 password_change_required |
| POST | /admin/users/:id/enable | 選填 `{note}` | 200（清除 disabled_at，限 active 帳號） | 404 user_not_found、409 invalid_state |
| POST | /admin/users/:id/unreject | 選填 `{note}` | 200（rejected → pending，清 disabled_at／reviewed_at／reviewed_by） | 404 user_not_found、409 invalid_state |
| POST | /admin/users/:id/reset-password | | 200 `{ok, username, temporaryPassword}`（16 字 80 bits，格式 `XXXX-XXXX-XXXX-XXXX`；只回這一次；該帳號 session 全部失效、清除登入鎖定、`must_change_password = 1`） | 400 cannot_reset_self、404 user_not_found、409 invalid_state（非 active） |
| DELETE | /admin/users/:id | 選填 `{note}` | 200（只刪 pending／rejected 且七張學習資料表都沒有資料的帳號；一併刪 login_attempts，帳號名稱釋出） | 404 user_not_found、409 user_not_deletable |
| GET | /admin/audit?limit=1..100 | 預設 100 | 200 `{entries:[{id, actor:{id, username}, action, targetType, targetId, targetLabel, note, createdAt}]}`（新→舊） | 400 invalid_limit、403 |
| GET | /health | | 200 | |

欄位規則：`targetId` 1–128 字、符合 `^[A-Za-z0-9_][A-Za-z0-9_.-]*$`；`message` 去頭尾空白後 1–1000 字；`pageUrl` 為 http(s) 且 ≤ 500 字；`sourceSha256` 為 64 位小寫 hex。限流在欄位驗證之前執行。

0007 起：`/auth/login`、`/auth/me` 的 `user` 新增 `mustChangePassword`；`GET /admin/users` 每筆新增 `lastLoginAt`、`mustChangePassword`；核准／拒絕／停用／啟用／解除拒絕／刪除申請與 `/admin/reports/:id/resolve|dismiss` 都接受選填 body `{note}`（≤ 500 字，否則 400 `invalid_note`；空 body 也可），回報的 note 存進 `reports.admin_note`；`GET /admin/reports` 每筆新增 `adminNote`。所有管理員狀態變更都寫入 `admin_audit`。

所有 `/admin/*` 非 admin 回 403、未登入回 401；`/admin/invites*` 已移除（404）。所有錯誤格式：`{error: <code>, message, …}`。CORS 只對 `ALLOWED_ORIGINS` 內的 Origin 回 allow headers，`Access-Control-Max-Age: 7200`。

## 密碼雜湊與 CPU 預算

- workerd 對 PBKDF2 的硬上限是 100,000 次；程式預設 `PBKDF2_ITERATIONS = 100000`，可用環境變數 `PBKDF2_ITERATIONS`（≥1000）覆寫，PHC 字串記錄實際迭代數，調高後下次登入自動重雜湊。
- 量測（2026-10-10）：Node 22 WebCrypto 100k ≈ 22 ms、50k ≈ 11 ms、20k ≈ 4 ms、10k ≈ 2 ms（wall）；`wrangler dev` 本機 `/auth/login` 整個請求約 85 ms wall。
- Workers Free 每請求 CPU 10 ms。正式部署後以 `npx wrangler tail --format json` 觀察 `/auth/login` 的 `cpuTime`；若超過限制，於 `wrangler.jsonc` `vars.PBKDF2_ITERATIONS` 設為可通過的最大值（預估 20,000–50,000），並把數值記在下方；升級 Paid（cpu_ms 可到 30,000）後移除覆寫即回到 100,000。
- 補償措施：申請需管理員核准、`REGISTER_LIMITER` 每 IP 3 次／60 秒、`LOGIN_LIMITER` 每帳號 5 次／60 秒、D1 連續 5 次失敗鎖 15 分鐘、密碼 8–128 字元。

正式環境：Worker 網址 `https://rex-api.jieyu166.workers.dev`（2026-10-10 部署，D1 `rex-progress` 於 APAC）。登入 CPU 量測結果（2026-10-10，`wrangler tail --format json`，PBKDF2 100,000 次）：`/auth/register` cpuTime 28 ms、`/auth/login` 25–38 ms（三次成功登入與一次錯密碼皆 outcome ok、未被截斷）。雖高於 Free 方案標示的 10 ms，實測未觸發限制；若日後出現 Cloudflare 1102（CPU 超限）錯誤，先在 `wrangler.jsonc` 的 `vars` 設 `PBKDF2_ITERATIONS: "20000"`（約 6 ms）並重新部署，既有帳號下次登入會自動改用新迭代數。

## 本機開發

```bash
cd worker
npm install
npx wrangler d1 migrations apply rex-progress --local
npx wrangler dev --port 8787        # 或在 Claude Code 用 .claude/launch.json 的 rex-api
npm test                            # node --test test/*.test.js（78 tests，含 node:sqlite D1 stub）
BASE=http://127.0.0.1:8787 bash test/smoke.sh   # 先驗證自助申請 201 pending／登入 403，再以 .dev.vars 的 BOOTSTRAP_INVITE_CODE 建首位帳號；
                                    # 已有 active 帳號時改用 SMOKE_USER/SMOKE_PASS 登入；最後驗證錯誤回報 401/201/400 與管理員列出／處理
# 管理員流程（重設密碼→臨時密碼登入→強制改密碼→登出所有裝置、拒絕→解除拒絕→刪除申請）需 SMOKE_USER 在 ADMIN_USERNAMES 內，
# 本機可用 wrangler dev --var "ADMIN_USERNAMES:jieyu166,smoke-admin" 並以 SMOKE_USER=smoke-admin 在全新的本機 D1 執行；
# REGISTER_LIMITER 每 IP 60 秒 3 次，腳本遇 429 會等 61 秒再試。
```

`worker/.dev.vars`（gitignored）放本機 secrets；`.wrangler/` 為本機 D1 狀態。

## 正式部署：使用者需手動做一次

1. 建立 D1：`cd worker && npx wrangler d1 create rex-progress`，把回傳的 `database_id` 填進 `wrangler.jsonc`。
2. 設定 bootstrap 碼（只在資料庫沒有任何 active 帳號時有效）：`npx wrangler secret put BOOTSTRAP_INVITE_CODE`（24 個 A–Z2–7 字元）。secret 名稱沿用舊名，但註冊請求欄位已改為 `bootstrapCode`。
3. 部署：目前一律在維護者本機執行 `npx wrangler d1 migrations apply rex-progress --remote` 再 `npx wrangler deploy`（見下方「CI 與部署方式」）。
4. （選用）若日後要改由 CI 部署，依「CI 與部署方式」設定 GitHub secrets 後推 main 即可。
5. 把正式 Worker 網址填進 `index.html` 的 `window.REX_API_BASE`，推 main 部署 Pages。
6. 用 bootstrap 碼建立第一個帳號（username 須在 `ADMIN_USERNAMES` 內才是 admin），例如 `curl -X POST <Worker>/auth/register -H 'Content-Type: application/json' -d '{"username":"…","password":"…","bootstrapCode":"…"}'`；前端表單不送 bootstrapCode。之後同事自行在設定面板申請，管理員在「待審核帳號」核准。
7. 全新部署請在公開前端前先完成第 6 步；他人先送出的待審核申請不會讓 bootstrap 失效，但若搶先申請了管理員帳號名稱，需改用其他名稱或以 SQL 刪除該 pending 列。

### 部署 self-registration-approval（2026-12-04）的順序

正式環境（已有 active 管理員 jieyu166）升級時務必依序：

1. `cd worker && npx wrangler d1 migrations apply rex-progress --remote`：套用 `0004_account_status.sql`（只 `ALTER TABLE users ADD COLUMN` status／reviewed_at／reviewed_by 與索引；既有帳號全部變 active，停用的 rex-test、test 仍保留 `disabled_at`、仍無法登入；`invites` 表不動）。舊版 Worker 不讀新欄位，可先套用。
2. `npx wrangler deploy`：上線新 Worker（新增 `REGISTER_LIMITER` ratelimits binding 與 `MAX_PENDING_ACCOUNTS` var）。若先部署 Worker 而未套 migration，登入查詢 `status` 會失敗。
3. 推送前端（GitHub Pages）。若前端早於 Worker 上線，舊 Worker 會因缺邀請碼回 400 `invite_invalid`。
4. 回滾：`npx wrangler rollback` 回前一版 Worker；新增欄位留在 D1 對舊版無害。但舊版不檢查 status，回滾前請先拒絕或刪除所有 pending 帳號。

### 部署 error-reports-and-concept-names（2026-12-04）的順序

1. `cd worker && npx wrangler d1 migrations apply rex-progress --remote`：套用 `0006_reports.sql`（只新增 `reports` 表與兩個索引，不動既有資料；舊版 Worker 不讀此表，可先套用）。
2. `npx wrangler deploy`：上線新 Worker（新增 `REPORT_LIMITER` ratelimits binding，namespace_id 1003、5 次／60 秒，與 `MAX_OPEN_REPORTS_PER_USER` var）。若先部署 Worker 而未套 migration，`POST /reports` 會回 500。
3. 驗證：未登入 `curl -X POST <Worker>/reports` 回 401；管理員 token `GET /admin/reports` 回 200。
4. 推送前端（GitHub Pages）。前端早於 Worker 上線時，送出回報會顯示「回報服務尚未啟用」，不影響作答。
5. 回滾：`npx wrangler rollback`；`reports` 表留在 D1 無害。

### 部署 account-admin-tools（2026-12-04）的順序

1. `cd worker && npx wrangler d1 migrations apply rex-progress --remote`：套用 `0007_account_admin_tools.sql`。只 `ALTER TABLE ADD COLUMN`（`users.must_change_password` 預設 0、`users.last_login_at` 預設 NULL、`reports.admin_note` 預設 NULL）與 `CREATE TABLE admin_audit`；既有帳號、session、作答與回報都不變，沒有人會被要求改密碼，最後登入時間在下次登入後才有值，0007 以前的管理員操作不會補進審核紀錄。舊版 Worker 不讀新欄位，可先套用。
2. `npx wrangler deploy`：上線新 Worker（新增 `PASSWORD_LIMITER` ratelimits binding，namespace_id 1004、5 次／60 秒）。**必須先套 migration**：新版 session 查詢會讀 `users.must_change_password`，未套用時所有需登入的 API 會回 500。
3. 驗證：管理員 token `GET /admin/audit` 回 200；未登入 `POST /auth/logout-all` 回 401。
4. 推送前端（GitHub Pages）。前端早於 Worker 上線時，新按鈕會顯示「伺服器尚未支援此功能」，不影響作答與同步。
5. 回滾：`npx wrangler rollback`；新欄位與 `admin_audit` 留在 D1 對舊版無害。但舊版不檢查 `must_change_password`，回滾前請讓被重設密碼的使用者先完成改密碼，或先停用該帳號。

## CI 與部署方式

- **目前正式部署走本機 wrangler；CI 只跑測試。** `.github/workflows/deploy-worker.yml` 在 `worker/**` 變更時執行 `npm ci` 與 `npm test`，接著檢查 secrets；repo 目前沒有設定 Cloudflare secrets，所以 workflow 會顯示 notice「deploy skipped」並成功結束，不會套 migration 也不會部署。
- 若要啟用 CI 部署，需要在 GitHub repo **Settings → Secrets and variables → Actions** 設定（由維護者自行在 Cloudflare 建立 token，本文件與任何 agent 都不代為建立或索取）：
  - secret `CLOUDFLARE_API_TOKEN`：Cloudflare API token，權限 Account → Workers Scripts:Edit、D1:Edit、Account Settings:Read（限定本帳號）。
  - secret `CLOUDFLARE_ACCOUNT_ID`：Cloudflare 帳號 ID。
  - variable（非 secret，選用）`REX_API_BASE`：例如 `https://rex-api.jieyu166.workers.dev`，設定後部署完會以 `curl <REX_API_BASE>/health` 驗證。
- 設定後，推 main 會依序 `wrangler d1 migrations apply rex-progress --remote` → `wrangler deploy`；migration 一律先於 Worker，符合上方各變更的部署順序。

## D1 備份

`scripts/backup_d1.py`（Python 標準函式庫）用本機已登入的 wrangler 匯出遠端 D1：

```powershell
python scripts/backup_d1.py                       # → %USERPROFILE%\rex-backups\rex-progress-YYYYMMDD-HHMMSS.sql，保留最新 8 份
python scripts/backup_d1.py --keep 12 --output-dir D:\rex-backups
python scripts/backup_d1.py --dry-run             # 只列出指令與會被清理的舊檔
```

- 實際執行 `npx wrangler d1 export rex-progress --remote --output <檔案>`（工作目錄 `worker/`），每一步印出 `[n/4]` 進度，匯出期間每 5 秒印出已耗時。
- 備份資料夾不可在 repo 內（腳本會以 exit 2 拒絕）；`.gitignore` 另外忽略 `rex-backups/` 與 `rex-progress-*.sql` 作為第二道保險。備份含所有帳號的密碼雜湊與作答紀錄，不要放進公開分享或他人可讀的雲端資料夾。
- 失敗（wrangler 結束碼非 0 或檔案為空）時 exit 1、刪除不完整檔，且不清理舊備份。只刪除符合 `rex-progress-YYYYMMDD-HHMMSS.sql` 的檔案。
- 還原（會覆寫資料，先確認）：`cd worker && npx wrangler d1 execute rex-progress --remote --file <備份檔>`；建議先用 `--local` 在本機 D1 驗證內容。

### 每週自動執行（Windows 工作排程器）

以下只是範例，本專案不會替你建立排程。在命令提示字元執行一次即可建立「每週日 03:00」的工作（路徑依實際 repo 位置調整；工作以目前登入的 Windows 使用者身分執行，需該使用者已 `npx wrangler login`；先手動建立 `%USERPROFILE%\rex-backups` 資料夾）：

```cmd
schtasks /Create /SC WEEKLY /D SUN /ST 03:00 /TN "rex-progress D1 backup" /TR "cmd /c cd /d C:\path\to\radiology-exam-review && python scripts\backup_d1.py >> %USERPROFILE%\rex-backups\backup.log 2>&1"
```

- 查看：`schtasks /Query /TN "rex-progress D1 backup" /V /FO LIST`；立即試跑：`schtasks /Run /TN "rex-progress D1 backup"`；刪除：`schtasks /Delete /TN "rex-progress D1 backup" /F`。
- repo 路徑含空格或中文時，建議改在工作排程器 GUI 的「動作」分頁設定：程式 `python`、引數 `scripts\backup_d1.py`、起始位置填 repo 路徑。
- 輸出導向檔案時腳本會改用 UTF-8，`backup.log` 可直接用編輯器閱讀。
- 電腦在排程時間關機時該週不會補跑；可在工作排程器 GUI 勾選「錯過排程時間後儘快執行工作」。

### 日後改用 GitHub Actions 排程（只是說明，目前沒有這個 workflow）

設定好上方 CI secrets 後，可新增一個 `on: schedule`（例如 `cron: '0 19 * * 6'`，台北時間週日 03:00）的 workflow：checkout → `actions/setup-node` → `cd worker && npm ci` → `npx wrangler d1 export rex-progress --remote --output rex-progress-$(date +%Y%m%d).sql` → `actions/upload-artifact`（`retention-days` 例如 30）。注意本 repo 是 public，**public repo 的 Actions artifact 任何登入 GitHub 的人都能下載**，而備份含密碼雜湊與作答紀錄；若要這樣做，應先加密（例如用 `age` 以只有維護者持有私鑰的公鑰加密）再上傳，或改傳到私有儲存（例如 R2 私有 bucket）。在決定之前維持本機備份。

## 安全說明（account-admin-tools）

- CSRF：token 放在 `Authorization: Bearer` header，由前端從 localStorage 讀出附加；瀏覽器不會自動帶上，跨站表單或 `<img>` 無法設定這個 header，且 CORS 只允許 `ALLOWED_ORIGINS`、自訂 header 需 preflight。因此變更密碼、重設密碼、登出所有裝置不需另外的 CSRF token；主要風險是 XSS，前端所有使用者文字一律以 text node 呈現。
- 臨時密碼：只在重設 API 的回應（`Cache-Control: no-store`）與管理員畫面出現一次，不寫入 console、audit 或任何資料表（只存 PBKDF2 雜湊）；畫面上按「我已記下，關閉」、重新整理或登出即清除。請以私訊交付本人。臨時密碼沒有到期時間，未改密碼前該帳號只能改密碼或登出。
- 變更密碼的舊密碼驗證受 `PASSWORD_LIMITER`（每使用者 60 秒 5 次）保護；錯誤回 400 而非 401，避免前端誤清 session。
- 刪除保護：active 是終點狀態（沒有端點會把 active 改回 pending／rejected），所以 pending／rejected 即「從未啟用」；DELETE 另以單一 SQL 檢查 attempts、bookmarks、exam_results、fsrs_cards、fsrs_review_logs、user_settings、reports 皆無資料。

## 前端行為

- 未登入：一切如常，作答寫本機；設定面板顯示登入表單與「申請帳號」表單（無邀請碼欄位）。
- 管理員登入：設定面板顯示「待審核帳號」清單，可重新整理、核准、拒絕；「帳號管理」表格（帳號、狀態、建立時間、最後登入、操作：停用／啟用、重設密碼、解除拒絕、刪除申請；自己那一列沒有按鈕；停用／重設／刪除需再確認）；「錯誤回報」清單可依狀態篩選，每筆未處理回報有「處理備註（選填）」欄位，標記已處理／不處理時一併送出；「審核紀錄（最近 100 筆）」展開時載入。
- 重設密碼後，帳號管理區上方顯示臨時密碼與「複製」「我已記下，關閉」按鈕；瀏覽器不允許寫入剪貼簿時會自動選取文字並提示按 Ctrl+C。
- 所有登入使用者：「變更密碼」（目前密碼、新密碼、確認新密碼；成功後其他裝置登出）、「登出所有裝置」（確認後清除本機 session、保留本機學習紀錄，回到登入表單）、「我的回報」（展開時載入，顯示類型、目標連結、狀態、管理員備註、時間）。
- 臨時密碼登入：只顯示改密碼表單（提示「管理員已重設你的密碼，請先設定新密碼」，沒有取消鈕），立即同步、我的回報與管理員區隱藏；改密碼成功後自動執行首次登入的上傳與合併。
- 回報錯誤：題卡揭曉後與概念頁有「回報錯誤」按鈕；未登入時提示「請先登入後回報」並開啟帳號區。
- 登入後：首次把本機 v2 進度轉成的 legacy attempts 上傳（`sync.migratedLegacy`），再 `pullSnapshot` 合併；之後每次作答即時入 outbox，啟動／上線／回前景／pagehide 自動補送；設定面板顯示待同步筆數與上次同步時間。
- 401：清除本機 session、保留 outbox、提示重新登入。
- 題卡 `answerStatus: corrected`：frontmatter `officialAnswer` 記錄有誤的官方答案，`correctAnswer` 為覆核答案；揭曉後顯示「官方公布 X 有誤，依覆核答案 Y 計分」。

## 學習排程（study-scheduler，2026-10-10）

- 前端 `js/scheduler/`（全部純函式，掛在 `window.RexScheduler`）：`fsrs-adapter`（ts-fsrs UMD 包裝；retention 0.9、max 36500、fuzz off、short-term on、learning 1m/10m、relearning 10m）、`due-window`（UTC+8、日界 4 點）、`queue-mix`（learning 優先、每 4 張 1 新、每日新卡上限）、`wrong-criterion`、`calibration`、`test-builder`、`exam-resume`、`weakness`、`drill`。`js/review-view.js`、`js/analytics-view.js`、`js/exam-session.js` 為 view／session 層。
- `rex_progress` v3 新增：`cards{questionId → cardRow}`、`reviewLogs[]`（≤5000）、`settings{newPerDay, dayStartHour, examSecondsPerQuestion, updatedAt}`、`activeExam`、outbox 佇列 `cards`／`reviewLogs`／`settings`、`sync.latestReviewLogId`；attempts `source` 新增 `review`。
- 同步順序：attempts → cards → reviewLogs → bookmarks → exams → settings。

| 方法 | 路徑 | 語意 |
|---|---|---|
| POST | /sync/cards | `{items:[cardRow]}`，`updated_at` 新者勝 |
| POST | /sync/review-logs | `{items:[log]}`，`UNIQUE(user_id, client_id)` + `INSERT OR IGNORE` |
| POST | /sync/settings | `{items:[settings]}`，`updated_at` 新者勝 |
| GET | /sync/snapshot?sinceAttemptId&sinceReviewLogId | 回傳另含 `cards`、`reviewLogs`（id > since）、`settings`、`latestReviewLogId` |

D1 migration `0003_fsrs.sql`：新增 `fsrs_cards`、`fsrs_review_logs`、`user_settings`，並重建 `attempts` 讓 `source` CHECK 含 `review`（既有列與 id 保留）。
