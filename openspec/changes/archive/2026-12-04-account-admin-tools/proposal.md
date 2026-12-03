## Why

帳號系統已上線自助申請與管理員審核，但日常維運仍缺基本工具：使用者忘記密碼只能由管理員直接改 D1、裝置遺失無法撤銷 session、被誤拒的申請無法恢復也無法釋出帳號名稱、管理員操作沒有紀錄、回報者看不到回報處理結果，D1 也沒有定期備份。現在使用人數開始增加，需要在不改變既有資料的前提下補齊這些自助與管理功能。

## What Changes

- 使用者自助：設定面板新增「登出所有裝置」（刪除自己所有 session，含目前裝置）與「變更密碼」（需舊密碼；成功後其他裝置的 session 失效）；新增「我的回報」清單（類型、目標、狀態、管理員備註、時間）。
- 管理員重設密碼：產生一次性臨時密碼（80 bits 隨機）只在回應與管理員畫面顯示一次並可複製；該使用者所有 session 失效並標記 `must_change_password`。帶此旗標的 session 只能呼叫 `/auth/me`、`/auth/change-password`、`/auth/logout`、`/auth/logout-all`，其他 API 一律 403 `password_change_required`；前端登入後強制顯示改密碼表單。
- 管理員帳號管理：`GET /admin/users` 增加最後登入時間與需改密碼旗標，設定面板以表格呈現並提供停用／啟用、重設密碼、解除拒絕（rejected → pending）、刪除申請（只限從未啟用且無任何學習資料的 pending／rejected 帳號，刪除後釋出帳號名稱）。
- 審核紀錄：新增 `admin_audit` 表，記錄核准、拒絕、解除拒絕、刪除申請、停用、啟用、重設密碼、處理回報（actor、action、target、時間、備註）；管理員畫面查看最近 100 筆。處理錯誤回報可填備註（存 `reports.admin_note` 並寫入 audit）。
- 新增限流 binding `PASSWORD_LIMITER`（namespace_id 1004，每使用者 60 秒 5 次）保護變更密碼的舊密碼驗證。
- D1 migration `0007_account_admin_tools.sql`：只做 `ALTER TABLE ADD COLUMN`（`users.must_change_password`、`users.last_login_at`、`reports.admin_note`）與 `CREATE TABLE admin_audit`。
- 維運：新增 `scripts/backup_d1.py`，以 wrangler 匯出遠端 D1 到 repo 外的備份資料夾、檔名含日期、保留最近 N 份並顯示進度；文件說明 Windows 工作排程器每週執行（只給指令範例）與日後以 GitHub Actions 排程備份的作法（只寫說明）。
- 文件：`docs/account-sync.md` 與 README 明寫「目前正式部署走本機 wrangler；CI 只跑測試」及啟用 CI 部署所需的 GitHub secrets。

## Non-Goals (optional)

設計文件另列。

## Capabilities

### New Capabilities

- `account-self-service`: 使用者登出所有裝置、變更密碼、臨時密碼登入後強制改密碼、查看自己的錯誤回報狀態。
- `account-administration`: 管理員重設密碼（臨時密碼）、解除拒絕、刪除申請、停用／啟用、帳號表格、審核紀錄與回報處理備註。
- `d1-backup`: D1 本機備份腳本、保留份數、排程與 CI 部署說明文件。

### Modified Capabilities

(none)

## Impact

- Affected specs: `account-self-service`（新）、`account-administration`（新）、`d1-backup`（新）
- Affected code:
  - New: worker/migrations/0007_account_admin_tools.sql, worker/src/audit.js, worker/test/account-admin.test.js, worker/test/self-service.test.js, js/account-admin.js, scripts/test_account_admin.js, scripts/backup_d1.py, scripts/test_backup_d1.py
  - Modified: worker/src/auth.js, worker/src/session.js, worker/src/admin.js, worker/src/reports.js, worker/src/index.js, worker/src/util.js, worker/wrangler.jsonc, worker/test/d1-stub.js, worker/test/smoke.sh, worker/test/admin.test.js, js/sync-client.js, js/report-dialog.js, js/vault-app.js, css/main.css, index.html, scripts/test_sync_client.js, scripts/test_report_dialog.js, .github/workflows/deploy-pages.yml, .gitignore, docs/account-sync.md, README.md
- API：新增 `POST /auth/logout-all`、`POST /auth/change-password`、`GET /reports/mine`、`POST /admin/users/:id/(enable|unreject|reset-password)`、`DELETE /admin/users/:id`、`GET /admin/audit`；`/auth/login`、`/auth/me` 的 user 物件新增 `mustChangePassword`；`/admin/reports/:id/(resolve|dismiss)` 接受選填 `{note}`。
- 部署：先對遠端 D1 套用 migration 0007，再 `wrangler deploy`（新增 PASSWORD_LIMITER binding），最後推前端。
