## Why

線上站台每次載入都先打 5 個 `dist/*.json` 404 才退回正確路徑，且首載以 `cache: 'no-store'` 一次下載約 6.4 MB（gzip 後約 1.0 MB）的 manifest 與全部索引，其中 manifest 與 search 索引首屏根本用不到；站台也沒有任何離線能力，CSP 的 `connect-src` 又開放到所有 `*.workers.dev`。此外已覆核的 Summary 圖是 AI 生成示意圖，網站上沒有標示，讀者可能誤認為真實影像。

## What Changes

- ContentStore 依 `rex-publication-base` meta 決定 publication 路徑：原始碼 `index.html` 標 `dist/`（本機從 repo 根目錄起伺服器），`build_static_site.py` 輸出到 dist 時改寫為空字串（Pages 與本機從 dist 起伺服器），不再以 404 探測。
- 首載只載入 questions、concepts、relations 三個索引；record／raw note 路徑直接取自索引條目，manifest 與 search 索引改為需要時才載入（`ContentStore.loadManifest()`、`ContentStore.loadSearchIndex()`、`ContentStore.search()`）。
- JSON 請求由 `no-store` 改為 `no-cache`（以 ETag 條件請求重新驗證，未變更時 304）。
- `index.html` 所有 `<script>` 加上 `defer`，保持原順序；不引入打包工具。
- 新增站台根目錄 `sw.js` Service Worker 與註冊模組 `js/offline.js`：前端殼與已瀏覽的 notes／records／indexes 採 stale-while-revalidate 快取，版本更新清除舊殼快取，絕不快取跨來源（含 rex-api）、非 GET 或帶 `Authorization` 的請求；`build_static_site.py` 複製 `sw.js` 並注入建置版本。
- 設定面板新增「關於／快取」區塊與「清除離線快取」按鈕。
- CSP `connect-src` 收斂為 `'self' https://rex-api.jieyu166.workers.dev` 與本機 wrangler 位址，新增 `worker-src 'self'`。
- NoteRenderer 在 `> [!info] Summary 圖・醫師已覆核…` callout 內的圖片下方固定顯示小字「AI 示意圖，非真實影像」。

## Capabilities

### New Capabilities

- `publication-path-resolution`: 部署形態決定 publication 基底路徑，首載零 404。
- `offline-cache`: Service Worker 離線快取策略、版本清理、API 排除與清除快取按鈕。
- `site-csp`: 站台 Content-Security-Policy 的連線與 worker 來源收斂。
- `summary-figure-disclosure`: 已覆核 Summary 圖的「AI 示意圖，非真實影像」標示。

### Modified Capabilities

- `vault-native-review-web`: 「Load vault-native publication data lazily」改為首載不載入 manifest 與 search 索引，條目路徑取自索引。

## Impact

- Affected specs: publication-path-resolution、offline-cache、site-csp、summary-figure-disclosure（新增）；vault-native-review-web（修改）
- Affected code:
  - New: sw.js, js/offline.js, js/sw-strategy.js, scripts/test_publication_path.js, scripts/test_sw_strategy.js, scripts/test_static_site_build.py
  - Modified: js/content-store.js, js/note-renderer.js, index.html, css/main.css, scripts/build_static_site.py, scripts/test_content_store.js, scripts/test_note_renderer.js, .github/workflows/deploy-pages.yml
