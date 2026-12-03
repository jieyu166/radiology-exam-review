## Context

前端是純 JS 單頁應用：`index.html` 提供靜態骨架（頂部 header、篩選列、設定面板、底部導覽），`js/vault-app.js` 依 hash 路由把各畫面渲染進 `#main-content`。現況手機版問題：篩選列常駐約 240px、`.top-nav` 與篩選列皆 sticky；列表 `#/list` 一次渲染 3009 筆（約 15000 個節點），搜尋只比對 `indexes/questions.json` 欄位；底部導覽「設定」按鈕沒有綁定任何動作；設定面板的舊版編輯器控制因 `.settings-row { display:flex }` 蓋過 `hidden` 屬性而仍顯示。compiler 的 `indexes/search.json` 只有 id／kind／title，沒有題幹文字，且在 `ContentStore.loadIndexes` 中屬於首屏必載。

同時有兩個並行分支：效能分支改 `js/content-store.js`、`js/data-loader.js` 的載入邏輯、service worker 與 `index.html` 的 CSP；帳號分支改 `worker/`、`js/sync-client.js` 與設定面板帳號／管理員區塊。本變更須避開這些區域以利合併。

## Goals / Non-Goals

**Goals:**

- 手機（<768px）篩選收合成一列摘要＋底部抽屜，捲動時只剩精簡摘要列。
- 375／414px 寬所有主要畫面無水平捲動、觸控目標 ≥44px、底部導覽不遮內容（safe-area）。
- 底部導覽加「概念」、修好「設定」、今日複習頁加統計入口。
- 列表分頁（50 筆）＋題幹首行；列表全文搜尋（題幹＋選項、多關鍵字 AND、命中標示）。
- 移除舊版編輯器殘留控制與 `DataLoader.exportAllEdits`。

**Non-Goals:**

- 不改 `js/content-store.js` 載入流程、不加 service worker、不動 CSP。
- 不改帳號／管理員區塊的 DOM 結構與 JS 行為，只加版面 CSS。
- 不做虛擬捲動、不改 `indexes/search.json` 欄位、不動 `vault/` 內容檔。
- 不清除 `index.html` 中其他已被 `_shell` 取代的靜態 view section（另案處理以降低合併衝突）。

## Decisions

### 篩選摘要列與底部抽屜

在 `#filter-bar` 內新增 `.filter-summary-bar`（摘要文字 `#filter-summary-text` 與 `#filter-open-btn`），並把既有 `.filter-inner` 加上 id `filter-sheet` 作為抽屜本體，抽屜頂端加標題列與「完成」按鈕（`#filter-done-btn`），另加 `#filter-backdrop`。CSS 在 `@media (max-width: 767px)` 區塊內：摘要列顯示、`.filter-inner` 預設 `display:none`，`.filter-bar.is-open` 時改為 `position:fixed; bottom:0` 的抽屜（`max-height: 80dvh`、內部捲動、`z-index` 高於底部導覽）。桌面版摘要列 `display:none`，抽屜標題列也隱藏，維持原樣。開關邏輯在 `vault-app.js` 的 `_bindFilterSheet()`：切換 `is-open`、`aria-expanded`、Escape 關閉、開啟時鎖住 body 捲動（`body.sheet-open { overflow:hidden }`）。摘要文字與啟用數由 `FilterSummary.describe(state)` 產生，在 `_renderRoute()` 與每次篩選變更時更新。

替代方案：用原生 `<dialog>`。捨棄原因：需把篩選控制搬進新元素，改動 DOM 結構較多、與既有 `_bindFilterEvents` 綁定方式衝突。

### 手機 header 與設定面板

手機版 `.top-nav` 改為 `position: static`（隨頁面捲走），`.filter-bar` 改 `top: 0` 保持 sticky，因此捲動時頂端只剩約 52px 的摘要列。設定面板手機版改為 `position:fixed; top:0; left:0; right:0; bottom: 底部導覽高度＋safe-area`、全寬、內部捲動，在標題列加 `#settings-close`「關閉」按鈕（設定面板標題列屬通用區，不在帳號區塊內）。設定面板開關集中到 `_setSettingsOpen(open)`：齒輪、底部「設定」、「關閉」共用，同步 `aria-expanded`；點任何導覽分頁時關閉面板。`_openAccountSection` 改呼叫同一函式。

### 手機版樣式集中區塊

所有手機版規則集中在 `css/main.css` 檔尾一個 `/* ===== mobile-layout-and-navigation：手機版面 ===== */` 區塊，使用 `@media (max-width: 767px)`；與既有 639px 規則並存，後置規則以相同選擇器覆蓋。重點：

- 變數 `--safe-bottom: env(safe-area-inset-bottom, 0px)`；底部導覽 `height: calc(var(--bottom-nav-h) + var(--safe-bottom))`、`padding-bottom: var(--safe-bottom)`；`body` 與 `.main-content` 底部留白同高度；`index.html` viewport 加 `viewport-fit=cover`。
- 觸控目標：`.btn`、`.pill`、`.pill-check`、`.bottom-tab`、`.vault-question-option`、`.vault-rating-btn`、`.vault-confidence-btn`、`.toggle-label`、`.select-input`、`.text-input` 設 `min-height: 44px`；`.btn-sm` 在手機也提高到 44px。
- 防水平捲動：`.vault-view-section`、`.vault-question` 等容器 `min-width:0`、`overflow-wrap:anywhere`；`.note-table`、`.exam-insight-table`、`.vault-calibration` 外層改為可橫向捲動（`display:block; overflow-x:auto`）；`pre`、`.note-math-block` `overflow-x:auto`；`.vault-exam-setup`、`.vault-exam-result` 去除固定 padding 造成的溢出；`.vault-list-item` 改單欄；`.vault-card-toolbar` 允許換行。
- 字級：body 文字 ≥15px（`.vault-question-front` 1rem、選項 1rem）。
- 桌面 ≥768px：底部導覽隱藏、頂部分頁顯示（取代原 640px 斷點，避免 640–767px 頂部分頁擠爆）。

### 底部導覽「概念」與統計入口

`index.html` 底部導覽在「模擬考」與「設定」之間加 `data-route="#/concepts"` 的「概念」分頁；六個分頁在 375px 各約 62px 寬，文字 `.7rem` 不換行。`_setActiveNav` 已把 `concept/…` 視為 concepts 作用中；新增 `stats` 視為 `review` 作用中。今日複習頁 `_renderReview` 的 view header 加 `<a class="btn btn-outline btn-sm" href="#/stats">統計與弱點</a>`。`_shell(title, body, actionsHtml)` 增加第三個可選參數輸出 header 右側動作。

### 題目純文字索引 question-text.json

`compiler.py` 新增 `question_search_text(note, projection)`：以 `projection.options[0].startLine` 切出題幹行，逐行先去除行首 `#tag` 序列，再以 `markdown_plain_text` 轉純文字並以空白連接；選項行去除 `OPTION_RE` 的字母標記後同樣轉純文字。輸出 `indexes/question-text.json`（`schemaVersion`、`entries` 依 id 排序）。不放進 `search.json` 的原因：`search.json` 在首屏 `loadIndexes` 必載，題幹全文約 1–2MB 會拖慢首屏；新檔只在列表頁第一次需要時以 `fetch(ContentStore.getPublicationBase() + 'indexes/question-text.json')` 延遲載入並快取在 `vault-app.js` 模組變數，不需修改 `content-store.js`。`validate_vault_site.py` 會以重建比對 manifest，不影響新索引；`test_vault_site.py` 新增斷言。

### 列表分頁與全文搜尋

新增 `js/list-search.js`（`ListSearch`，純函式）：

- `tokenize(query)`：以 `/[\s　]+/` 切詞、轉小寫、去空。
- `buildHaystack(entry, text, conceptLabels)`：id、years、subspecialties、conceptIds、概念名稱、stem、選項文字合併轉小寫。
- `matches(haystack, terms)`：全部詞皆 `includes` 才成立；空詞列為真。
- `snippet(text, terms, options)`：先找題幹最早命中，否則找選項（前綴 `(B) `）；以命中點前 30 字為起點取 100 字窗，截斷時加「…」；回傳 `[{text, hit}]` 片段陣列（重疊命中合併）。無命中回傳 `null`。
- `stemPreview(stem, max=80)`：截斷加「…」。
- `nextShown(total, shown, pageSize=50)`：`min(total, shown + pageSize)`。
- `segmentsToHtml(segments, esc)`：命中片段包 `<mark>`，一律經 `esc`。

`_renderList()` 改寫：搜尋框值存 `state.listQuery`（輸入 150ms debounce）；`draw()` 依目前 terms 篩選、重設 `shown = nextShown(total, 0)`、渲染第一頁；`appendPage()` 以 `IntersectionObserver` 觀察列尾 sentinel 自動載入，同時保留「載入更多」按鈕（無 IO 時或使用者手動）。haystack 以 `Map<id, string>` 快取，在全文索引載入後重建。全文索引未載入時顯示「全文索引載入中…」提示，載入完成自動重畫（保留目前 query）。

### 篩選摘要純函式

新增 `js/filter-summary.js`（`FilterSummary.describe({year, sub, checked, starred, wrong})` → `{text, activeCount}`），規則見 spec 範例表。

### 移除舊版編輯控制

刪除 `index.html` 設定面板中「編輯模式」列與「匯出／放棄」列；`vault-app.js` 的 `_hideLegacyEditorControls` 改名 `_bindSettingsPanel`，移除舊版按鈕處理；`data-loader.js` 移除 `exportAllEdits` 與 `exportLegacyEdits`（僅這兩個按鈕使用，已以 grep 確認 `js/`、`scripts/`、`index.html` 無其他呼叫者），檔頭註解同步；`css/main.css` 移除只服務 `pending-badge` 的 `.badge-pending`。`scripts/test_study_progress.js` 改為斷言兩者不存在且 `rex_edits_*` 保持原樣。

## Risks / Trade-offs

- [效能分支同改 `js/data-loader.js` 與 `index.html` head] → 本變更在 data-loader 只刪尾端匯出函式與 return 兩行、檔頭一行註解；`index.html` head 只改 viewport meta 一行（與 CSP 行相鄰，合併時可能需手動解衝突，回報中註明）。
- [question-text.json 約 1–2MB] → 只在列表頁延遲載入；未載入前仍可用索引欄位搜尋。
- [抽屜開啟時鎖 body 捲動在 iOS 上不完全可靠] → 抽屜本身 `overscroll-behavior: contain`，背景以 backdrop 覆蓋，即使背景微動也不影響操作。
- [移除 `rex_edits_*` 匯出為破壞性變更] → 經使用者核准；資料仍留在 localStorage，未被刪除。

## Migration Plan

純前端與 compiler 輸出新增，無資料遷移；部署後首次開列表會額外下載 question-text.json。回滾只需還原本分支 commit。

## Open Questions

（無）
