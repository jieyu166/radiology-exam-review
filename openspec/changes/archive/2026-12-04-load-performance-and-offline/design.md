## Context

站台由 `scripts/build_vault_site.py` 產生 publication 套件（manifest、indexes、records、notes、assets），再由 `scripts/build_static_site.py` 把 `index.html`、`css/`、`js/` 複製進 `dist/`，GitHub Pages 以 `dist/` 內容作為站台根目錄。前端 `ContentStore` 預設基底為 `dist/`，遇 404 才改用根目錄，因此線上每次載入都先產生 5 個 404。首載同時抓 manifest 與四個索引並一律 `cache: 'no-store'`，每次重新整理都重下載全部 JSON。站台沒有 Service Worker；CSP `connect-src` 允許任何 `*.workers.dev`；已覆核 Summary 圖沒有 AI 示意圖標示。

本變更前（2026-12-04）量測：

| 情境 | 請求數 | 傳輸量 | 404 | 索引 JSON 完成 | 第一題 note 完成 |
| --- | --- | --- | --- | --- | --- |
| 線上 Pages（h2＋gzip）首載 | 39 | 1.10 MB（解壓 6.46 MB） | 5 | — | — |
| 線上 Pages 重新整理 | 40 | 1.02 MB（JSON no-store 重下載） | 5 | 1,074 ms | — |
| 本機 http.server（無 gzip）首載 | 40 | 6.55 MB | 5 | 699 ms | — |
| 本機 http.server 重新整理 | 40 | 6.28 MB | 5 | 291 ms | 299 ms |

線上首載 gzip 傳輸分項：manifest 261 KB、questions 311 KB、concepts 326 KB、search 65 KB、relations 24 KB、每個 404 頁約 5.5 KB。前端 `vault-app.js` 從未使用 manifest 與 search 索引，索引條目本身已帶 `recordPath`／`rawPath`。

## Goals / Non-Goals

**Goals:**

- 首次載入零 404，Pages、本機從 dist 起伺服器、本機從 repo 根目錄起伺服器三種形態都直接命中正確路徑。
- 首屏只下載 questions、concepts、relations 三個索引；manifest 與 search 改為需要時才載入；重新整理以條件請求取代重下載。
- Service Worker 讓已看過的題目／概念離線可開，絕不快取 API 或帶憑證請求。
- CSP `connect-src` 收斂到已知來源並允許根目錄 SW。
- 已覆核 Summary 圖在網站上標示「AI 示意圖，非真實影像」。

**Non-Goals:**

- 不引入打包工具，也不合併 JS（理由見決策「只加 defer、不合併腳本」）。
- 不瘦身 `indexes/questions.json` 的欄位（會改動 compiler 輸出與其他模組的欄位依賴，留待後續變更）。
- 不快取跨來源圖片（img-hosting）；離線時概念卡外部圖片不顯示。
- 不改動手機版面、底部導覽、列表分頁、全文搜尋 UI、帳號／管理員面板與 `worker/`（由其他平行工作處理）。
- 不修改 `vault/` 內容與 compiler 的 `filter_publication_text`。

## Decisions

### 以 meta 標記部署形態

`index.html` 新增 `<meta name="rex-publication-base" content="dist/">`；`build_static_site.py` 把輸出副本改寫為 `content=""`。`ContentStore.resolvePublicationBase({configured, meta})` 為純函式：`window.REX_PUBLICATION_BASE`（非空白）優先，其次 meta，最後才是舊的 `dist/`＋404 探測（只在沒有任何標記的舊頁面啟用）。探測旗標在每個請求發出前擷取，避免並行索引請求的競態。替代方案「以 hostname 判斷」無法分辨本機從 dist 或 repo 根目錄起伺服器，故不採用。

### 首載只載三個索引

`loadIndexes()` 只回傳 `{concepts, questions, relations}`；`_entry` 直接用索引條目的 `recordPath`／`rawPath`，僅條目缺路徑（舊套件）才載入 manifest，未知 id 直接回 null、不觸發 1.7 MB 的 manifest。新增 `loadSearchIndex()`，`search()` 改用它（目前前端沒有呼叫端；平行進行的全文搜尋工作應改呼叫 `ContentStore.loadSearchIndex()`，不要讀 `state.indexes.search`）。JSON 與 note 請求改 `cache: 'no-cache'`：瀏覽器帶 ETag／Last-Modified 重新驗證，未變更即 304。

### 只加 defer、不合併腳本

全部 `<script>` 加 `defer`，維持原順序（ts-fsrs 保留 SRI）。`vault-app.js` 的 `init` 在 defer 執行時 `readyState` 已是 `interactive`，會立即執行；它是最後一個應用腳本，相依模組都已載入，且同步段落不引用 `VaultApp` 全域。不合併的理由：Pages 走 HTTP/2，27 個小檔多工下載；檔名帶 `?v=` 可長期快取，SW 也會預快取；合併會讓三個平行工作同時改 `index.html` 腳本清單時更難合併，且需要新增建置步驟維護。

### 策略純函式 sw-strategy

`js/sw-strategy.js` 同時以 `importScripts` 載入 SW 與以 `require` 供 node 測試：`classifyRequest` 回 `shell`／`content`／`bypass`；非 GET、帶 `Authorization`、跨來源（rex-api、CDN、img-hosting、本機 8787）、scope 外、`sw.js`、`build-report.json`、非根目錄導覽一律 `bypass`，且 bypass 時 SW 完全不呼叫 `respondWith`。`cacheKey` 把根目錄導覽與 `index.html`（含 query）統一存成 scope URL。`shouldStore` 只接受 `basic` 且 200 的回應。`trimCandidates` 依插入順序淘汰最舊的 content，但 `indexes/` 與 `manifest.json` 永不淘汰。

### SWR 與預快取

install 時抓 scope 根目錄文件、解析其中同源 `js/`、`css/` 連結（含 `?v=`）全部預快取，然後 `skipWaiting`；activate 刪除非現行 `rex-` 快取並 `clients.claim`。fetch：shell 與 content 均為 stale-while-revalidate（有快取立即回，背景以網路更新），無快取時走網路，網路失敗且無快取回 503（content 回 JSON，頁面顯示「目前離線，此內容尚未快取」）。首次造訪時 SW 尚未控制頁面，`js/offline.js` 在 `navigator.serviceWorker.ready` 且索引載入完成後、以及 5 秒後各送一次 `warm` 訊息，列出 performance resource timing 中同源的殼與 publication URL，由 SW 補進快取（同樣經過 `classifyRequest`）。content 快取上限 1000 筆（約 500 則 note；每則約 5 KB raw＋5 KB record）。

### 建置版本注入

`build_static_site.py` 以 `index.html`、`sw.js`、`css/`、`js/` 全部檔案內容計算 SHA-256 前 12 碼，取代 `sw.js` 的 `__REX_BUILD_ID__`。殼快取名稱 `rex-shell-<build id>` 隨每次前端變更換新；`rex-content-v1` 跨版本保留，讓已看過的題目在部署後仍可離線開啟，內容新鮮度交給 SWR。未經建置（從 repo 根目錄起伺服器）的 SW 使用 `rex-shell-dev` 並對殼採 network-first，避免開發時看到舊程式碼。

### 標示在 renderer 端

`NoteRenderer` 遇到 `[!info]` 且標題同時含「Summary 圖」與「醫師已覆核」的 callout，內部所有圖片（Markdown 圖與已解析的 `![[embed]]`）包成 `span.note-ai-figure` 並接 `small.note-ai-caption`「AI 示意圖，非真實影像」。選 renderer 而非 compiler：compiler 端改寫會讓發布的 raw note 偏離 publication-filtered 原文、改變 `publishedSha256` 與行號對應（`validate_package` 逐檔比對雜湊），也會讓 Obsidian 原稿與網站產生差異；renderer 端只影響呈現，原文與驗證機制不變。樣式兩條規則加在 `css/main.css` 既有 `.note-image` 規則旁，避免與其他工作在檔尾衝突。

### CSP 收斂

`connect-src 'self' https://rex-api.jieyu166.workers.dev http://127.0.0.1:8787 http://localhost:8787`：保留本機 wrangler 位址，因 `js/config.js` 在 localhost 會把 API 指向 8787。新增 `worker-src 'self'`。`script-src` 不變（ts-fsrs 走 jsDelivr＋SRI 的 `<script>`，不屬於 connect-src；SW 對 CDN 請求一律 bypass）。另加 `<link rel="icon" href="data:,">` 消除瀏覽器自動請求 favicon 的 404。

## 量測結果（變更後）

| 情境 | 請求數 | 傳輸量 | 404 | 索引 JSON 完成 | 第一題 note 完成 |
| --- | --- | --- | --- | --- | --- |
| 本機 http.server 首載（無 SW） | 34 | 4.14 MB（−37%） | 0 | 357 ms（前 699 ms） | 364 ms |
| 本機 http.server 重新整理（無 SW） | 34 | 42 KB（全部 304，前 6.28 MB） | 0 | 206 ms（前 291 ms） | 217 ms（前 299 ms） |
| 本機 Chrome 重新整理（SW 控制） | 34（34 個由 SW 回應） | 背景重新驗證 | 0 | 306 ms | 320 ms |
| 線上 Pages 首載（依前述 gzip 分項推算） | 約 33 | 約 0.75 MB（−32%，解壓約 4.1 MB） | 0 | — | — |

線上數字為部署前依實測分項推算（扣除 manifest 261 KB、search 65 KB、五個 404 約 28 KB）；部署後應以同樣方法複測。

## Risks / Trade-offs

- [SWR 讓新版本晚一次載入生效] → 部署後第一次開頁仍由舊 SW 回舊殼，背景安裝新 SW 並清除舊殼快取，第二次載入才是新版；可接受，未來可加「有新版本，重新整理」提示。
- [skipWaiting 讓新 SW 接管仍在執行舊程式的分頁] → 舊分頁之後只會向 SW 要 publication 內容（路徑格式不變），不會再載入新 JS，風險低。
- [content 快取跨版本保留可能留下已刪除的 note] → 只有曾看過的 id 會留存且索引每次 SWR 更新，已刪除的題目不會出現在列表；使用者可用「清除離線快取」重置。
- [questions.json 2.4 MB 仍在首屏] → 卡片、列表、篩選都依賴它；瘦身需另案改 compiler。
- [Claude Browser 窗格不支援註冊 SW] → SW 實測改用 Chrome；CSP 實測用窗格（Chrome 擴充套件會攔截 fetch／XHR 影響判讀）。

## Migration Plan

部署即生效，無資料遷移。回滾：還原本變更後，舊頁面不再註冊 SW，但已安裝的 SW 仍會服務殼快取；如需強制移除，可部署只含 `self.registration.unregister()` 的 `sw.js`。
