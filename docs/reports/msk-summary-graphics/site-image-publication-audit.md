# 網站 Concept 圖片發布稽核

日期：2026-09-08。範圍：唯讀追查 Markdown → 發布套件 → 網頁圖片流程，並修復兩個已重現的根目錄部署路徑問題。未改 concept、question、圖稿 publish gate 或既有 ABD 圖片；未上傳、提交、推送或部署。

## 網站沒有 Summary 圖的主要原因

1. 本機 1,124 篇 `vault/concepts/*.md` 中，引用 `summary-graphics/images/` 的篇數為 **0**；只有 3 篇包含一般 `![` 圖片語法。因此生成圖片不代表原 concept 已嵌圖。
2. 圖片嵌入位於覆核 brief。例如 `vault/summary-graphics/briefs/msk-dish.md:2` 為 `publish: false`，第 11 行嵌入本機圖。
3. `scripts/vault_site/compiler.py:181` 的 `discover_sources()` 只掃 `questions` 與 `concepts`，不掃 `summary-graphics/briefs`。`compiler.py:172` 另排除 `publish:false`。僅修改 brief 的 publish、勾選圖庫或上傳圖片，均不會自動把它關聯至正式 concept。
4. `docs/image-asset-manager.md:32–36` 區分上傳與引用套用。上傳建立新公開 URL，保留原筆記；套用只替換已存在的引用，不能替沒有圖片的 concept 自動新增嵌圖。
5. 本次本機資產紀錄有 228 份 metadata、9 筆含公開 URL 的版本列。其中明確帶本機 summary PNG 路徑者涉及 adrenoleukodystrophy 與 ALS；這是本機登錄狀態，**不是遠端圖床完整庫存**，不據此斷言其他圖片一定未上傳。

正式顯示步驟：醫師覆核並選定圖版 → 使用圖床上傳取得公開 URL → 在對應 `vault/concepts/<slug>.md` 加入標準 `![說明](https://...)` → 修復發布套件硬錯誤 → 建置、驗證、部署。Cloudflare 完整網址圖片不受下述相對資產路徑錯誤影響。Compiler 本身也能打包 concept 中的本機 wikilink 圖片，但使用者指定的正式圖床流程仍應採 Cloudflare URL。

## 根目錄部署的程式問題

### 線上現況：仍是舊版 App

主 agent 透過 CUA 實際檢查 `/#/concept/adrenoleukodystrophy`：文字正常載入，但 `#concept-container img` 數量為 **0**。DOM 載入腳本如下：

```text
js/format.js
js/data-loader.js?v=user-study-records
js/question-store.js
js/editor.js
js/card-mode.js
js/list-mode.js
js/exam-mode.js
js/concept-cards.js
js/app.js
```

線上沒有 `content-store.js`、`note-renderer.js`、`vault-app.js`。這是線上仍使用舊 App、Markdown 架構尚未部署的直接證據；不是單純瀏覽器沒抓到最新 Summary PNG。以下修正針對本機新架構的發布問題，不代表線上已修正。

### 本機新架構的路徑問題

`.github/workflows/deploy-pages.yml:79` 將 `dist` 內容作為 Pages artifact 根目錄。因此套件實際路徑是 `assets/...`、`manifest.json`，不是 `dist/assets/...`。

原 `ContentStore` 遇到 `dist/manifest.json` 的 404 後會改為根目錄載入；原 `NoteRenderer` 不知道這次切換，仍產生 `src="dist/assets/..."`。`js/vault-app.js:238` 呼叫 renderer 時只傳 record，沒有另傳 asset base。

第二個問題由整合測試發現：`loadIndexes()` 同時發出 manifest 與索引請求。第一個 404 把共享 `_base` 改成空字串後，其他已送出的 `dist/` 請求收到 404 時，原本依「目前 base」判斷便不會重試，導致根目錄部署載入失敗。

## 當次 Production 修改前後紀錄

這兩個 JS 檔在開始修正時已存在，但尚未受 Git 追蹤；因此一般 `git diff` 不會顯示以下差異。本節記錄本次最小修正，並不代表整個檔案都是本次建立。

### `js/content-store.js`

在 `_json()` 及 `_text()` 各自於送出請求前保存 base，404 判定使用該請求的 base；不再受另一個並行請求修改共享狀態影響。

```diff
 async function _json(path) {
+  const requestedBase = _publicationBase();
   let response = await fetch(_url(path), { cache: 'no-store' });
-  if (!response.ok && response.status === 404 && _publicationBase() === 'dist/') {
+  if (!response.ok && response.status === 404 && requestedBase === 'dist/') {
     _base = '';
     response = await fetch(_url(path), { cache: 'no-store' });
```

```diff
 async function _text(path) {
+  const requestedBase = _publicationBase();
   let response = await fetch(_url(path), { cache: 'no-store' });
-  if (!response.ok && response.status === 404 && _publicationBase() === 'dist/') {
+  if (!response.ok && response.status === 404 && requestedBase === 'dist/') {
     _base = '';
     response = await fetch(_url(path), { cache: 'no-store' });
```

匯出既有 resolver 供 renderer 使用：

```diff
   search,
+  getPublicationBase: _publicationBase,
   configure,
```

位置：`content-store.js:39–52`、`:171`。

### `js/note-renderer.js`

Renderer 優先保留呼叫端明確指定的 `assetBase`，否則使用 ContentStore 已解析的 publication base。空字串代表網站相對根目錄，不再被 `||` 誤換回 `dist/`，亦不加成絕對 `/`。

```diff
   const configured = options && options.assetBase;
-  const value = configured || (typeof window !== 'undefined' && window.REX_PUBLICATION_BASE) || 'dist/';
-  return String(value).replace(/\\/g, '/').replace(/^\/*/, '').replace(/\/*$/, '') + '/';
+  const value = typeof configured === 'string' ? configured
+    : typeof ContentStore !== 'undefined' && typeof ContentStore.getPublicationBase === 'function' ? ContentStore.getPublicationBase()
+    : (typeof window !== 'undefined' && window.REX_PUBLICATION_BASE) || 'dist/';
+  const base = String(value).replace(/\\/g, '/').replace(/^\/*/, '').replace(/\/*$/, '');
+  return base ? base + '/' : '';
```

位置：`note-renderer.js:17–23`。未變更其他 production 檔案。

## 回歸測試與失敗／通過證據

`scripts/test_content_store.js:39` 起新增整合測試，在隔離 VM 執行真實 ContentStore 與 NoteRenderer。HTTP 以固定套件路徑 fixture 代替，分別驗證 `dist/` 與根目錄部署：載入 concept → 渲染嵌圖 → 取出實際 img URL → 確認該 URL 在部署套件存在；另核對 HTTPS 外部圖片網址未變。

TDD 過程：

1. 索引先暖機以隔離 renderer 問題：`node scripts/test_content_store.js`，exit **1**，`rendered image must exist in root deployment: dist/assets/abc-brain.png`。
2. 修正 renderer/base 分享後：exit **0**。
3. 移除暖機，重現真實並行啟動：exit **1**，`無法載入 publication JSON：indexes/concepts.json (404)`。
4. 改用請求送出時 base 後：同一測試 exit **0**。

最終重新獨立執行，各命令均 exit **0**：

```powershell
node scripts/test_content_store.js
node scripts/test_note_renderer.js
node scripts/test_vault_question_view.js
node scripts/test_study_progress.js
```

`test_study_progress.js` 會輸出預期的 vault-native read-only 提醒，並通過。主 agent 另獨立重跑上述四項，各 exit 0。`git diff --check -- js/content-store.js js/note-renderer.js scripts/test_content_store.js` exit 0；但這些檔案未追蹤，不能把該命令視為完整內容差異驗證，實際差異以上述前後紀錄與主 agent 讀回為準。

## 發布套件仍有 40 個硬錯誤

以下實際執行的唯讀命令呼叫 `build_package(..., write=False)`，不產生、改寫或部署套件：

```powershell
@'
import sys, collections, json
from pathlib import Path
sys.path.insert(0, str(Path.cwd()))
from scripts.vault_site.compiler import build_package
r = build_package(Path('vault'), Path('dist'), write=False)
print(json.dumps({
    'status': r.report['status'],
    'counts': r.report['counts'],
    'errors_by_code': dict(collections.Counter(x['code'] for x in r.errors))
}, ensure_ascii=False))
'@ | & 'C:/Users/jai16/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe' -B -
```

實際輸出：

```json
{"status":"failed","counts":{"scanned":4126,"published":4125,"excluded":1,"errors":40,"warnings":6793},"errors_by_code":{"question_options":34,"missing_required_asset":6}}
```

此診斷 wrapper 的 process exit **0** 只表示檢查呼叫成功；**內容建置狀態明確為 failed**。正式 compiler CLI 會在有硬錯誤時回傳 1（`compiler.py:728`），嚴格建置不輸出可發布套件（`:602`）。不應以通過的 JavaScript 測試取代發布資料驗證，也不應為上圖開啟 allow-errors。

## 未驗證範圍

本次子 agent 的 web.open 回 safe-open 錯誤，本機 urllib 網路請求回 WinError 10013；但主 agent 隨後成功以 CUA 開啟線上 `https://jieyu166.github.io/radiology-exam-review/`，實際概念列表顯示總數 980、MSK 123、ABD 177、NR 181。線上 MSK 123 與本機 MSK 176 不同，顯示兩邊內容狀態不同；進一步 DOM 腳本檢查已確認線上仍為舊 App，詳見現況節。

上述路徑根因與修正由本機原始碼、部署設定及可重現整合測試支持；不宣稱此程式錯誤就是目前線上頁面的實際錯誤，也不宣稱修正已上線。圖片視覺內容仍待醫師覆核。
