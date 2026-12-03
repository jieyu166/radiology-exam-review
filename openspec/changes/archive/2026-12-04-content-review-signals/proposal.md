## Why

網站目前把醫師尚未覆核的內容與 Obsidian 內部標記原樣上線：52 張題卡的 Obsidian Spaced Repetition 註解（例：2016-001 的 SR 排程註解）出現在線上詳解；16 張已提交概念卡帶有「Summary 圖・待醫師覆核」callout，AI 生成、未經醫師覆核的示意圖直接對學員顯示；題卡詳解多數為 AI 產製（frontmatter `checked: false`），網站卻沒有任何標示，學員無法分辨哪些詳解已經醫師確認。

## What Changes

- 編譯器在發布 raw note 時移除所有 HTML 註解（含多行、含 SR 排程註解），被移除的行以空行取代，保留原始行號。
- 編譯器把標題為「Summary 圖・待醫師覆核」的 callout 整塊（連續的 `>` 行）自發布內容排除；「Summary 圖・醫師已覆核」的 callout 照常發布。被排除區塊內的 embed 不再解析，因此本機尚未覆核的 summary-graphics 圖檔不會觸發 missing_required_asset，也不會被複製進 assets。
- 建置報告新增 `excludedPendingSummaryImages` 清單與計數、`strippedHtmlComments` 計數；manifest 與 record 新增 `publishedSha256`（發布 raw 的雜湊），`sourceSha256` 維持為 vault 原始檔雜湊（作答紀錄識別不變）。
- 驗證器改以 `publishedSha256` 比對 raw asset，並檢查 manifest 的 `publishedSha256` 與重新編譯結果一致。
- 題卡揭曉答案後，詳解上方依 frontmatter `checked` 顯示「AI 詳解・未覆核」徽章（`checked` 非 true）或「醫師已覆核」小標（`checked: true`）。
- 新增 Python 與 node 測試，並把 node 測試加入 Pages workflow 的 smoke test 清單。

## Capabilities

### New Capabilities

(none)

### Modified Capabilities

- `vault-native-publication`: raw note 由「與 source 位元組相同」改為「經發布過濾後的內容」，新增 HTML 註解與待覆核 summary callout 的排除規則、`publishedSha256` 與建置報告計數。
- `vault-publication-validation`: raw asset 雜湊比對對象由 source hash 改為 published hash。
- `vault-native-review-web`: 題卡揭曉後顯示詳解覆核狀態徽章。

## Impact

- Affected specs: vault-native-publication, vault-publication-validation, vault-native-review-web
- Affected code:
  - Modified: scripts/vault_site/compiler.py, js/vault-question-view.js, css/main.css, .github/workflows/deploy-pages.yml
  - New: scripts/test_publication_filter.py, scripts/test_question_review_badge.js
  - Removed: (none)
- 不修改 vault 內任何筆記；作答紀錄綁定的 `sourceSha256` 語意不變，既有使用者進度不受影響。
- 一次性遷移驗收腳本 scripts/accept_vault_native_migration.py 仍以 sourceSha256 比對 raw，對含 SR 註解的筆記會回報不符；該腳本不在 CI 中，本變更不修改它。
