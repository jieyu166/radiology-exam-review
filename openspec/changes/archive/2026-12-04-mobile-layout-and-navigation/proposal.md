## Why

手機（375–414px 寬）使用時，頂部篩選列（年份、16 個次專科 pill、三個開關）常駐約佔畫面 1/3，題目只剩一小塊；列表一次渲染 3009 個節點、搜尋搜不到題幹；底部導覽缺少「概念」入口，「設定」按鈕在手機上點了沒有反應；設定面板仍殘留舊版編輯器的「匯出舊版內容 patch」「放棄所有編輯」「編輯模式」等無作用控制。這些問題讓手機上的複習體驗明顯受阻，需要一次整理。

## What Changes

- 手機寬度（<768px）時篩選列收合為一列「篩選摘要＋篩選按鈕」，點開為底部抽屜；頂部品牌列不再黏在畫面上方，捲動時只保留精簡的摘要列。桌面版維持原有篩選列。
- 手機版面整理：題卡、選項、詳解、徽章、相關概念卡、回報錯誤按鈕、今日複習評分列、模擬考作答／結果頁、統計頁、設定面板、概念頁在 375px 與 414px 寬不得水平捲動，觸控目標至少 44px；底部導覽加入 iOS `safe-area-inset-bottom` 留白，內容不被底部導覽遮住。
- 底部導覽新增「概念」（`#/concepts`），「設定」改為可開關設定面板；今日複習頁加入「統計與弱點」入口（設定面板既有連結保留）。
- 題目列表改為每次 50 筆、捲到底（或按「載入更多」）再載入；每筆顯示題幹首行。
- 題目列表搜尋改為全文搜尋：可搜題幹與選項文字（中英文、不分大小寫、多關鍵字 AND），結果顯示題幹片段並以 `<mark>` 標示命中字。compiler 新增 `indexes/question-text.json`（每題純文字題幹與選項），列表首次開啟時才延遲載入。
- **BREAKING**（僅影響舊版殘留）：移除設定面板的「編輯模式」「匯出舊版內容 patch」「放棄所有編輯」控制與 `DataLoader.exportAllEdits`／`exportLegacyEdits`；網站不再提供 `rex_edits_*` 匯出。
- 新增純函式模組 `js/filter-summary.js`（篩選摘要）與 `js/list-search.js`（全文比對、片段與命中標示、分頁），並以 node 測試覆蓋、加入 deploy-pages.yml。

## Non-Goals

- 不改動效能相關載入邏輯（content-store 載入、service worker、CSP）與帳號／管理員區塊的結構與行為（只調整版面 CSS）。
- 不做虛擬捲動；以分頁＋自動載入更多即可滿足 3009 題規模。
- 不調整 vault 內容檔與既有 search.json 的欄位。

## Capabilities

### New Capabilities

- `mobile-responsive-layout`: 手機寬度下的篩選收合抽屜、精簡 header、無水平捲動、觸控目標、safe-area 底部留白。
- `question-list-search`: 題目列表分頁載入、題幹首行、全文搜尋（題幹＋選項）與命中標示，以及 compiler 輸出的題目純文字索引。

### Modified Capabilities

- `vault-native-review-web`: 底部導覽加入「概念」與可用的「設定」、今日複習頁的統計入口；移除「保留 `rex_edits_*` 匯出」的要求。
- `study-progress`: 移除「移除舊編輯控制前須提供 `rex_edits_*` 匯出」的要求。
- `progress-backup`: 移除「Question-edit export stays separate」要求（舊版編輯匯出已下架）。

## Impact

- Affected specs: `mobile-responsive-layout`（新）、`question-list-search`（新）、`vault-native-review-web`、`study-progress`、`progress-backup`
- Affected code:
  - New: js/filter-summary.js, js/list-search.js, scripts/test_filter_summary.js, scripts/test_list_search.js
  - Modified: index.html, css/main.css, js/vault-app.js, js/data-loader.js, scripts/vault_site/compiler.py, scripts/test_vault_site.py, scripts/test_study_progress.js, .github/workflows/deploy-pages.yml
  - Removed: (none)
