## 1. Publication 路徑與首載瘦身

- [x] 1.1 實作 Publication base is resolved from the deployment shape without probing（設計「以 meta 標記部署形態」）：`js/content-store.js` 新增純函式 `resolvePublicationBase({configured, meta})` 回傳 `{base, allowFallback}`，只有 meta 與 window 設定都不存在時才允許 dist/→根目錄 404 重試；`index.html` 加 `<meta name="rex-publication-base" content="dist/">`；`scripts/build_static_site.py` 輸出時改寫為 `content=""`；驗證：`node scripts/test_publication_path.js` 涵蓋規格範例表五列，`python scripts/test_static_site_build.py` 斷言 dist/index.html 的 meta 為空字串。
- [x] 1.2 實作 Load vault-native publication data lazily（設計「首載只載三個索引」）：`ContentStore.loadIndexes()` 只抓 questions／concepts／relations，`_entry` 由索引條目取路徑、僅條目缺路徑時才 `loadManifest()`，新增 `loadSearchIndex()` 並讓 `search()` 使用它，JSON 與 note 請求改 `cache: 'no-cache'`；驗證：`node scripts/test_content_store.js` 斷言首載與開概念不請求 manifest.json、search.json，呼叫 `search()` 後才請求 search.json。
- [x] 1.3 依設計「只加 defer、不合併腳本」：`index.html` 所有 `<script>` 加 `defer`（保持順序；ts-fsrs 保留 integrity 與 crossorigin），改過的 js／css `?v=` 改為 `perf-20261204`；驗證：瀏覽器實測 `window.FSRS` 與 `VaultApp` 皆已定義、卡片頁正常渲染。

## 2. Service Worker 離線快取

- [x] 2.1 實作 Service worker never caches API or credentialed requests 的純函式（設計「策略純函式 sw-strategy」）：`js/sw-strategy.js` 匯出 `classifyRequest`、`isPublicationPath`、`cachesToDelete`、`extractShellUrls`，同時可被 `importScripts` 與 node 載入；驗證：`node scripts/test_sw_strategy.js` 涵蓋規格分類範例表 11 列、cachesToDelete 保留現行兩個快取、extractShellUrls 只取同源 js／css。
- [x] 2.2 實作 Service worker caches the shell and viewed content with stale-while-revalidate（設計「SWR 與預快取」）：根目錄 `sw.js` 在 install 解析 index.html 預快取殼、fetch 依分類做 SWR、導覽離線退回快取 index.html、只存 basic 200、content 快取上限 1000（indexes／manifest 不淘汰）、離線未快取回 503 並顯示「目前離線，此內容尚未快取」；`js/offline.js` 註冊 `sw.js` 並在 ready 後送出 `warm` 訊息帶已抓取的 publication URL；驗證：瀏覽器實測 SW 註冊成功、Cache Storage 出現 `rex-shell-*` 與 `rex-content-v1`、停伺服器後重新整理已看過的題目可開。
- [x] 2.3 實作 Old caches are removed when the worker version changes（設計「建置版本注入」）：`scripts/build_static_site.py` 複製 `sw.js` 並把 `__REX_BUILD_ID__` 換成來源雜湊前 12 碼，activate 刪除非現行 `rex-` 快取並 claim；驗證：`python scripts/test_static_site_build.py` 斷言 dist/sw.js 不含 token 且版本為 12 位十六進位、內容不變時版本穩定。
- [x] 2.4 實作 Settings panel clears the offline cache：`index.html` 設定面板末端新增「關於／快取」區塊與 `#offline-cache-clear-btn`、狀態列 `#offline-cache-status`，`js/offline.js` 綁定事件刪除 `rex-` 快取並顯示「已清除 N 個離線快取」；驗證：瀏覽器實測按鈕後 `caches.keys()` 不含 `rex-` 快取。

## 3. CSP 與 Summary 圖標示

- [x] 3.1 實作 Content-Security-Policy limits connections to known origins（設計「CSP 收斂」）：`index.html` CSP `connect-src` 改為 `'self' https://rex-api.jieyu166.workers.dev http://127.0.0.1:8787 http://localhost:8787` 並加 `worker-src 'self'`，另加 `<link rel="icon" href="data:,">` 消除 favicon 404；驗證：`python scripts/test_static_site_build.py` 斷言 CSP 不含 `*.workers.dev` 且含 `worker-src 'self'`，瀏覽器實測 ts-fsrs 載入與 SW 註冊無 CSP 違規。
- [x] 3.2 實作 Reviewed summary figures are labelled as AI illustrations（設計「標示在 renderer 端」）：`js/note-renderer.js` 對 `[!info]` 且標題含「Summary 圖」與「醫師已覆核」的 callout 內圖片包 `span.note-ai-figure` 並附 `small.note-ai-caption`；`css/main.css` 在 `.note-image` 規則旁加兩條樣式；驗證：`node scripts/test_note_renderer.js` 新增有標示／無標示案例，瀏覽器實測概念頁 `#/concept/abdominal-sarcoidosis` 圖下出現小字。

## 4. CI 與整體驗證

- [x] 4.1 把 `scripts/test_publication_path.js`、`scripts/test_sw_strategy.js`、`scripts/test_static_site_build.py` 加入 `.github/workflows/deploy-pages.yml` 測試步驟並把 `sw.js` 加入觸發路徑；驗證：`python scripts/test_deploy_workflow.py` 通過。
- [x] 4.2 執行 deploy-pages.yml 列出的全部測試與 audit／build／validate／build_static_site 四個腳本；量測首載下載量與時間（線上前、本機前後）寫入 design；驗證：全部 exit 0，瀏覽器 console 無 404、Cache Storage 無 rex-api URL。
