## 1. 純函式模組與測試

- [x] 1.1 新增 `js/filter-summary.js`（設計「篩選摘要純函式」）：`FilterSummary.describe` 回傳 `{text, activeCount}`，符合 Filter bar collapses into a summary row on narrow screens 範例表；驗證：`node scripts/test_filter_summary.js` 覆蓋範例表四列與 `H&N` 原樣輸出。
- [x] 1.2 新增 `js/list-search.js`（設計「列表分頁與全文搜尋」）：`tokenize`、`buildHaystack`、`matches`、`snippet`、`segmentsToHtml`、`stemPreview`、`nextShown`，符合 Question list full-text search 與 Question list loads in pages and shows the stem first line 的範例表；驗證：`node scripts/test_list_search.js` 覆蓋全形空白切詞、AND、不分大小寫、中文、選項命中前綴 `(B) `、截斷「…」、`<mark>` 與 HTML 跳脫、分頁邊界。

## 2. Compiler 題目純文字索引

- [x] 2.1 實作 Compiler publishes a question text index（設計「題目純文字索引 question-text.json」）：`scripts/vault_site/compiler.py` 輸出 `indexes/question-text.json`，題幹去行首 tag、轉純文字，選項去字母標記，不含詳解與 reference；驗證：`python scripts/test_vault_site.py` 新增斷言（tag 移除、選項字母、詳解與 reference 不出現、重建位元組一致），並以實際 vault 建置後確認 2020-010 的 stem。

## 3. 列表分頁與全文搜尋

- [x] 3.1 實作 Question list loads in pages and shows the stem first line：`js/vault-app.js` 的 `_renderList` 每次 50 筆、IntersectionObserver sentinel 與「載入更多」按鈕、篩選或查詢變更重設、延遲載入 question-text.json 後顯示題幹首行；驗證：瀏覽器在 375px 開 `#/list` 確認 DOM 內 50 筆、捲到底變 100 筆、標頭「共 3009 題」。
- [x] 3.2 實作 Question list full-text search：搜尋框 150ms debounce、全文索引載入中提示、多關鍵字 AND、題幹片段 `<mark>` 標示；驗證：瀏覽器輸入 `tomosynthesis GLANDULAR` 與 `何者為錯` 檢查結果與 `<mark>`。

## 4. 導覽與舊版控制

- [x] 4.1 實作 Navigation exposes review and statistics routes（設計「底部導覽「概念」與統計入口」）：`index.html` 底部導覽加「概念」、「設定」改由 `_setSettingsOpen` 開關並同步 `aria-expanded`、點導覽分頁關閉設定面板、今日複習頁 header 加「統計與弱點」、`stats` 路由時「今日複習」為作用中；驗證：瀏覽器在 375px 點「概念」到 `#/concepts`、點「設定」開關面板、從今日複習進 `#/stats`。
- [x] 4.2 實作 Preserve existing study progress without content overrides 與 Study progress does not override published content（設計「移除舊版編輯控制」）：刪除設定面板編輯模式／匯出 patch／放棄編輯控制、`_hideLegacyEditorControls` 改為 `_bindSettingsPanel`、移除 `DataLoader.exportAllEdits`／`exportLegacyEdits` 與 `.badge-pending`；同時對應 progress-backup 的 Question-edit export stays separate 移除；驗證：`node scripts/test_study_progress.js` 斷言兩函式不存在且 `rex_edits_*` 不變，瀏覽器確認設定面板無這些元素。

## 5. 手機版面

- [x] 5.1 實作篩選摘要列與底部抽屜（Filter bar collapses into a summary row on narrow screens）：`index.html` 篩選列加摘要列、抽屜標題列與 backdrop，`vault-app.js` 的 `_bindFilterSheet` 開關、Escape、摘要即時更新與啟用數；驗證：瀏覽器 375px 預設摘要「全部年份・全部次專科」、選 NR 後摘要與計數更新、768px 以上顯示完整篩選列。
- [x] 5.2 實作手機 header 與設定面板（Compact header while scrolling on narrow screens）：手機版 `.top-nav` 不黏頂、摘要列 sticky、設定面板全寬含「關閉」按鈕；驗證：瀏覽器 375px 捲動 600px 後頂端黏附區 ≤56px、設定面板可關閉。
- [x] 5.3 實作手機版樣式集中區塊（Main screens fit narrow viewports without horizontal scrolling、Bottom navigation respects the safe area）：`css/main.css` 檔尾單一註解區塊含 safe-area、44px 觸控目標、表格／pre 內部捲動、768px 斷點；`index.html` viewport 加 `viewport-fit=cover`；驗證：瀏覽器 375 與 414 寬逐一檢查 card（含揭曉詳解）、list、review、exam、exam/active、結果頁、stats、concepts、concept 頁、設定面板 `scrollWidth <= innerWidth`，並抽查按鈕高度 ≥44px。

## 6. 版本、CI 與驗證

- [x] 6.1 更新 `index.html` 中改動 js/css 的 `?v=mobile-20261204` 並載入新 script；`.github/workflows/deploy-pages.yml` 加入 `node scripts/test_filter_summary.js` 與 `node scripts/test_list_search.js`；驗證：人工檢查 index.html 與 workflow 清單。
- [x] 6.2 執行 deploy-pages.yml 列出的全部測試與 audit／build／validate／build_static_site 四個腳本；驗證：全部 exit 0。
- [x] 6.3 瀏覽器前後截圖比對（375、414、桌面）存於 `tmp/screens/`；驗證：截圖檔存在且無水平捲動檢查結果為 false。
