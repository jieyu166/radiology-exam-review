## Why

題卡與概念卡由 AI 產製、仍在逐步覆核，使用者發現答案、詳解、圖片或排版錯誤時目前沒有管道回報，管理員只能靠口頭轉達；同時題卡揭曉後的「概念」區與概念頁標題只顯示 slug（例如 `upj-obstruction`），且同一概念在詳解尾端以 wikilink、`## 概念` embed 與相關概念列重複出現，閱讀時難以判斷該點哪個概念。

## What Changes

- 後端 rex-api 新增 D1 表 `reports`（migration 0005）與 API：登入使用者 `POST /reports` 送出錯誤回報（類型、說明、題號／概念 id、頁面網址、sourceSha256），受 `REPORT_LIMITER` 限流（每使用者 60 秒 5 次）與每使用者 open 回報上限（預設 100）保護；管理員 `GET /admin/reports`（依 status 篩選）與 `POST /admin/reports/:id/resolve|dismiss`。
- 前端題卡詳解區與概念頁新增「回報錯誤」按鈕與小表單；未登入時提示「請先登入後回報」並開啟設定面板帳號區；送出成功顯示「已收到回報，感謝協助」。
- 設定面板管理員區新增「錯誤回報」清單（題號／概念連結、類型、說明、回報者、時間、標記已處理／不處理）。
- Compiler 的 `indexes/concepts.json` 每筆概念補上顯示用 `name`（frontmatter `name`，缺漏或等於 id 時退回第一個 alias）與 `summary`（導讀粗體句或 `## Summary` 前兩點，純文字、上限 160 字）。
- 題卡揭曉後的相關概念區改為「概念名稱＋一行摘要」卡片、同一概念去重、維持新分頁開啟；詳解中冗餘的 `概念：[[…]]` 行與尾端 `## 概念` embed 區塊在題卡呈現時收合進該區，不再重複顯示 slug。
- 概念頁標題改為 h1 概念名稱、slug 改為小字副標，並隱藏筆記本文開頭與 slug／名稱相同的 H1；題目列表的概念欄改顯示名稱。

## Capabilities

### New Capabilities

- `error-reports`: 登入使用者對題目／概念回報錯誤、限流與上限、管理員列出與處理回報，以及前端回報按鈕、表單與管理員清單。
- `concept-display-names`: 概念索引的顯示名稱與摘要欄位，以及題卡相關概念區、概念頁標題、列表以名稱呈現與去重規則。

### Modified Capabilities

(none)

## Impact

- Affected specs: `error-reports`（新）、`concept-display-names`（新）
- Affected code:
  - New: worker/migrations/0005_reports.sql, worker/src/reports.js, worker/test/reports.test.js, js/report-dialog.js, scripts/test_report_dialog.js, scripts/test_concept_display.js
  - Modified: worker/src/index.js, worker/src/admin.js, worker/wrangler.jsonc, worker/test/d1-stub.js, worker/test/smoke.sh, scripts/vault_site/compiler.py, scripts/test_vault_site.py, js/sync-client.js, js/vault-question-view.js, js/vault-app.js, css/main.css, index.html, scripts/test_sync_client.js, scripts/test_vault_question_view.js, .github/workflows/deploy-pages.yml, docs/account-sync.md, README.md
- 部署：需先對遠端 D1 套用 migration 0005，再 `wrangler deploy` Worker（新增 REPORT_LIMITER binding），最後推前端；前端在後端未就緒時送出回報會得到 404 並顯示錯誤訊息，不影響作答。
