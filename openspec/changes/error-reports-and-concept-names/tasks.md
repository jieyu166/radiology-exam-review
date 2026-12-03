## 1. D1 migration 與 Worker 後端

- [x] 1.1 依「reports 資料表與 migration 0005」新增 `worker/migrations/0005_reports.sql`：`reports` 表（kind／category／status CHECK、user_id 可 NULL、page_url、source_sha256、resolved_at／resolved_by）與兩個索引；驗證：`worker/test/reports.test.js` 以全部 migrations 建庫後插入與查詢成功，CHECK 拒絕非法 status。
- [x] 1.2 實作 Logged-in users submit error reports（設計「POST /reports 驗證與限流」）：`POST /reports` 需 session、欄位驗證回 400 對應錯誤碼、成功 201 `{ok,id}` 且列為 open；驗證：`worker/test/reports.test.js` 建立、未登入 401、欄位驗證表格案例。
- [x] 1.3 實作 Report abuse limits（設計「每使用者 open 回報上限採單一條件式 INSERT」）：`REPORT_LIMITER` 以 `report:<userId>` 限流回 429 `rate_limited`，open 達 `MAX_OPEN_REPORTS_PER_USER` 回 429 `too_many_open_reports`，處理後可再送；`worker/wrangler.jsonc` 新增 binding（namespace_id 1003，5 次／60 秒）與 var；`worker/test/d1-stub.js` 預設 stub；驗證：`worker/test/reports.test.js` rate limit 與上限測試。
- [x] 1.4 實作 Administrators list and triage reports（設計「管理員回報 API 併入 /admin 路由」）：`GET /admin/reports?status=` 新到舊含 reporter、`POST /admin/reports/:id/resolve|dismiss` 只改 open 列、否則 404 `report_not_found`，member 403、匿名 401；驗證：`worker/test/reports.test.js` 管理員列出／處理、非管理員 403、二次處理 404；`cd worker && npm test` 全過。
- [x] 1.5 更新 `worker/test/smoke.sh` 加入回報建立與管理員列出的 curl 步驟；驗證：以本機 `wrangler dev --local` 執行 smoke 腳本或等效 curl 通過。

## 2. Compiler 概念索引

- [x] 2.1 實作 Concept index publishes display name and summary（設計「概念索引補 name 與 summary」）：`scripts/vault_site/compiler.py` 新增 `concept_display_name` 與 `concept_summary`，concepts index 輸出顯示 `name` 與 `summary`、search title 用顯示名稱；驗證：`python scripts/test_vault_site.py` 新增 name 退回 alias、粗體導讀、Summary 兩點、截斷 160 字、wikilink 轉純文字與決定性測試。

## 3. 前端概念名稱顯示

- [x] 3.1 新增 `js/concept-display.js`（`ConceptDisplay`）：顯示名稱查表、相關概念去重、`stripRedundantConceptLines`、`stripLeadingTitle`；驗證：`node scripts/test_concept_display.js`。
- [x] 3.2 實作 Question cards show related concepts by name with a summary（設計「題卡相關概念區與詳解收合」）：`VaultQuestionView` 揭曉後才輸出去重的名稱＋摘要概念區（新分頁），詳解收合 `概念：[[…]]` 行與 embed-only `## 概念` 段，並在詳解區輸出「回報錯誤」按鈕；驗證：`node scripts/test_vault_question_view.js` 與 `node scripts/test_question_review_badge.js`。
- [x] 3.3 實作 Concept pages and lists show the display name（設計「概念頁標題與列表名稱」）：`js/vault-app.js` 概念頁 h1 名稱＋slug 副標、移除本文重複 H1、題目列表概念欄顯示名稱、載入 index 後呼叫 `VaultQuestionView.setConceptIndex`；驗證：瀏覽器實測 `#/concept/upj-obstruction` 與題目列表。

## 4. 前端錯誤回報

- [x] 4.1 擴充 `js/sync-client.js`：`submitReport`、`listReports(status)`、`resolveReport`、`dismissReport`；驗證：`node scripts/test_sync_client.js` 新增路徑、Bearer 與錯誤碼斷言。
- [x] 4.2 實作 Report button and form on question cards and concept pages（設計「前端回報表單模組 report-dialog」）：`js/report-dialog.js` 事件委派開啟表單、未登入引導帳號區、驗證說明必填與 1000 字、成功 toast「已收到回報，感謝協助」、錯誤碼中文訊息；驗證：`node scripts/test_report_dialog.js` 與瀏覽器實測。
- [x] 4.3 實作 Administrator report list in the settings panel（設計「設定面板錯誤回報清單」）：`index.html` 管理員區新增清單與狀態篩選、`js/vault-app.js` 載入與處理、`ReportDialog.renderReportItem` 以 text node 呈現；`css/main.css` 新增回報按鈕、對話框、清單與概念卡樣式；驗證：`node scripts/test_report_dialog.js` XSS 斷言與瀏覽器實測管理員處理流程。
- [x] 4.4 更新 `index.html` 中改動 js/css 的 `?v=error-reports-20261204` 並載入新 script；把新測試加入 `.github/workflows/deploy-pages.yml`；驗證：`python scripts/test_deploy_workflow.py`（若存在相關斷言）與人工檢查 workflow 清單。

## 5. 驗證與文件

- [x] 5.1 執行全部 worker 測試、deploy-pages.yml 列出的 node／python 測試，以及 audit／build／validate／build_static_site 四個腳本；驗證：全部 exit 0。
- [x] 5.2 瀏覽器實測（本機靜態伺服器＋`wrangler dev --local`）：回報流程（未登入提示、登入後送出）、管理員清單處理、題卡概念名稱與摘要、概念頁標題；驗證：截圖／頁面文字確認。
- [x] 5.3 更新 `docs/account-sync.md` API 段（回報端點、錯誤碼、REPORT_LIMITER、部署順序）與 README 相關段落；驗證：內容審閱。
