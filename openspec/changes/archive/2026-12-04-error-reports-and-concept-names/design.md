## Context

- 後端 rex-api（Cloudflare Workers + D1，純 JS ESM）已有帳號密碼登入、Bearer session、`requireUser`／`requireAdmin`、`LOGIN_LIMITER`（1001）與 `REGISTER_LIMITER`（1002）兩個 ratelimits binding，migrations 到 0004。管理員（`ADMIN_USERNAMES`）在設定面板已有「待審核帳號」清單，以 DOM 節點（非 innerHTML）呈現。
- 前端題卡由 `VaultQuestionView.renderHtml` 依 SR projection 組出：揭曉後的詳解區直接把 `sr.back` 的原始 Markdown 交給 `NoteRenderer`，另在卡片尾端（不論是否揭曉）以 `sr.conceptIds` 列出 slug 連結。
- 題卡原始筆記的詳解尾端普遍有 `概念：[[slug]]` 一行與 `## 概念` + `![[slug]]` 區塊（2250 題）。非圖片 embed 在 `NoteRenderer` 會降級為 `note-unresolved-embed` 純文字 slug，於是同一概念在揭曉後會以「wikilink slug」「embed slug」「相關概念 slug」三種形式重複出現。
- 概念卡 frontmatter 的 `name` 絕大多數已是可讀名稱（1131/1133），但仍有少數等於 slug（例如 `upj-obstruction`）；1112 張卡本文第一行是 `# <slug>`，因此概念頁在 h2 名稱之下又出現一個 slug 大標。1133 張卡皆以粗體導讀句開頭、1108 張有 `## Summary`。
- `indexes/concepts.json` 目前每筆有 `name`（frontmatter name 或 id）、`aliases`、`subspecialty`，沒有摘要；它在啟動時與其他 index 一起載入（約 826 KB）。

## Goals / Non-Goals

**Goals:**

- 登入使用者可從題卡與概念頁回報錯誤，帶入足以定位的 metadata（id、頁面網址、sourceSha256），並有限流與上限防止濫用。
- 管理員可在既有設定面板管理員區看到並處理回報。
- 題卡揭曉後用「概念名稱＋一行摘要」取代重複的 slug；概念頁標題與列表改用名稱。

**Non-Goals:**

- 不開放匿名回報、不寄 email／通知、不做回報留言串或附件上傳。
- 不修改 vault 內容檔（`概念：[[…]]` 行與 `## 概念` embed 保留在原始筆記，供 Obsidian 使用），只在網站呈現時收合。
- 不把概念 embed 展開成整張概念卡內文（transclusion），也不改變 `NoteRenderer` 對一般 wikilink 的顯示文字。
- 不提供回報者查看自己回報狀態的介面。

## Decisions

### reports 資料表與 migration 0005

新增 `reports`：`id`、`user_id`（`REFERENCES users(id) ON DELETE SET NULL`，可為 NULL 以便日後刪帳號時保留回報）、`kind`（CHECK question|concept）、`target_id`、`category`（CHECK answer|explanation|image|layout|other）、`message`、`page_url`（可 NULL）、`source_sha256`（可 NULL）、`status`（CHECK open|resolved|dismissed，預設 open）、`created_at`、`resolved_at`、`resolved_by`（REFERENCES users）。索引 `(status, created_at)` 供管理員清單、`(user_id, status)` 供上限計數。類型以英文代碼存放、前端對應中文標籤，避免中文字串進 CHECK 約束。替代方案「沿用 sync 的 append-only 事件表」被否決：回報需要可變的處理狀態。

### POST /reports 驗證與限流

路由 `POST /reports` 先 `requireUser`（未登入 401），再呼叫 `REPORT_LIMITER.limit({key: 'report:<userId>'})`（wrangler `ratelimits` namespace_id 1003、5 次／60 秒；binding 缺席時跳過，與既有 limiter 寫法一致），之後才驗證欄位。`targetId` 用 `^[A-Za-z0-9_][A-Za-z0-9_.-]*$`、長度 1–128（已確認所有題目與概念 id 符合）；`message` trim 後以 code point 計 1–1000；`pageUrl` 必須能被 `new URL` 解析且協定為 http/https、長度 ≤ 500；`sourceSha256` 為 64 位小寫 hex 或省略。以 code point 計長是為了與前端 `maxlength`（UTF-16）一致地處理中文——中文字皆在 BMP，兩者相同。

### 每使用者 open 回報上限採單一條件式 INSERT

`INSERT INTO reports (...) SELECT ... WHERE (SELECT COUNT(*) FROM reports WHERE user_id = ? AND status = 'open') < ?`，`meta.changes = 0` 時回 429 `too_many_open_reports`。沿用 0004 註冊待審核上限的手法，避免「先查再寫」的競態。上限由 `MAX_OPEN_REPORTS_PER_USER` var 設定（預設 100）。

### 管理員回報 API 併入 /admin 路由

`GET /admin/reports?status=open|resolved|dismissed|all`（預設 open，最多 500 筆，新到舊）與 `POST /admin/reports/:id/resolve|dismiss`。處理只允許 `status = 'open'` 的列（`UPDATE … WHERE id = ? AND status = 'open'`），其餘回 404 `report_not_found`，與註冊審核的 404 `registration_not_found` 語意一致。實作放在新檔 reports 模組，由 admin 路由在 `requireAdmin` 之後轉交，因此 member 一律 403、匿名 401。回傳以 LEFT JOIN users 帶出回報者 `username`／`displayName`，不含密碼雜湊。

### 前端回報表單模組 report-dialog

新增 `js/report-dialog.js`（`ReportDialog`）：純函式 `buildPayload`／`validate`／`errorMessage`／`categoryLabel` 可在 node 測試；`install(document, deps)` 以事件委派監聽任何帶 `data-report-kind` 的按鈕，所以題卡（卡片、今日複習、tutor 模擬考共用 `VaultQuestionView`）與概念頁只需輸出按鈕屬性。表單以 DOM API 建立的遮罩對話框（非原生 `<dialog>`，避免舊版 Safari 相容問題），`textarea maxlength=1000`、送出時 trim 驗證。未登入時不開表單，改呼叫 `deps.onLoginRequired`：開啟設定面板、捲到帳號區、聚焦帳號欄並顯示「請先登入後回報」。送出經 `SyncClient.submitReport`；成功關閉並 toast「已收到回報，感謝協助」，失敗保留表單並依錯誤碼顯示中文訊息。

### 設定面板錯誤回報清單

`index.html` 在「待審核帳號」下方加「錯誤回報」區塊（狀態篩選 select、重新整理、清單），只對管理員顯示。清單項目由 `ReportDialog.renderReportItem(document, report)` 以 `createElement`／`textContent` 建立（使用者文字一律 text node），連結 `#/card?qid=` 或 `#/concept/` 以新分頁開啟以保留清單；open 項目有「標記已處理」「不處理」按鈕，`vault-app.js` 以事件委派呼叫 `SyncClient.resolveReport`／`dismissReport` 後重載。

### 概念索引補 name 與 summary

在 compiler 建 concepts index 時呼叫兩個純函式：`concept_display_name(frontmatter, id)`（frontmatter name 非空且 ≠ id → name；否則第一個非空 alias；否則 name 或 id）與 `concept_summary(body_text)`（第一段若以 `**…**` 開頭：粗體以句末標點結尾 → 取該粗體句；粗體只是主詞（如「**急性間質性肺炎（AIP）**為…」）→ 改取整段第一句；結果 ≥ 12 字才採用；否則 `## Summary` 前兩點以「；」相接；轉純文字、上限 160 字）。門檻 12 字是為了跳過「**記憶鉤：**」這類標籤式粗體。以實際 vault 試算：1133 張中 0 張空摘要、7 張短於 30 字、262 張被截斷至 160 字。`search.json` 的 `title` 一併改用顯示名稱。index 估計增加約 300–400 KB（未壓縮，GitHub Pages 會 gzip）；替代方案「另出 concept-summaries.json 延遲載入」被否決，因需求明定放進 concepts index 且題卡揭曉時需同步取得。

### 題卡相關概念區與詳解收合

`VaultQuestionView` 新增 `setConceptIndex(entries)`（vault-app 在載入 index 後呼叫；測試可用 `options.conceptIndex` 覆寫）。揭曉後才輸出「相關概念」區：`sr.conceptIds` 依小寫去重，每個概念一張 `.vault-concept-chip` 連結（名稱粗體＋摘要一行、`target="_blank" rel="noopener"`），索引查無則顯示 id。詳解交給 `NoteRenderer` 前，由 `ConceptDisplay.stripRedundantConceptLines` 移除「只有 `概念：` 標籤加 wikilink」的行，以及「`概念`／`相關概念` 標題且該段只有非圖片 embed」的整段——這兩處資訊已由相關概念區完整呈現，保留會讓同一 slug 出現三次。未揭曉時不顯示相關概念，避免概念名稱在作答前洩題（原本只顯示 slug 時洩題程度低，改成名稱後風險變高）。

### 概念頁標題與列表名稱

概念頁 header 改為 `h1` 顯示名稱、`small` 顯示 slug，並加「回報錯誤」按鈕；渲染本文前以 `ConceptDisplay.stripLeadingTitle(raw, id, name)` 移除第一個與 id 或名稱相同的 `# ` 標題（frontmatter 之後第一個非空行才處理）。概念列表沿用 index `name`（已是顯示名稱）；題目列表概念欄改用名稱，搜尋仍比對整個 entry JSON（含 slug）。這些顯示輔助函式集中在新檔 `js/concept-display.js`（`ConceptDisplay`），供 node 測試。

## Implementation Contract

- **後端行為**：`POST /reports` 201 `{ok:true,id}`；401 `unauthorized`（無 session）；429 `rate_limited`（REPORT_LIMITER 拒絕）；429 `too_many_open_reports`（open 達上限）；400 `invalid_kind|invalid_target|invalid_category|invalid_message|invalid_page_url|invalid_source_sha256`；415／400 沿用 `readJson`。`GET /admin/reports` 200 `{reports:[…]}`、400 `invalid_status`；`POST /admin/reports/:id/resolve|dismiss` 200 `{ok:true}`、404 `report_not_found`；member 403、匿名 401。
- **資料形狀**：回報物件 `{id, kind, targetId, category, message, pageUrl, sourceSha256, status, createdAt, resolvedAt, resolvedBy, reporter:{id, username, displayName}}`（reporter 在 user_id 為 NULL 時為 null）。
- **設定**：`worker/wrangler.jsonc` 新增 `REPORT_LIMITER`（namespace_id "1003"，limit 5、period 60）與 var `MAX_OPEN_REPORTS_PER_USER: "100"`。
- **編譯輸出**：`indexes/concepts.json` 每筆新增字串 `summary`、`name` 改為顯示名稱；建置仍位元組決定性。
- **前端可觀察行為**：揭曉後題卡出現「回報錯誤」按鈕與單一「相關概念」區（名稱＋摘要、新分頁），詳解中不再出現 `概念：[[…]]` 行與 `## 概念` embed slug；概念頁 h1 為名稱、slug 小字；設定面板管理員看到「錯誤回報」清單；未登入點回報顯示「請先登入後回報」並開啟帳號區；成功送出顯示「已收到回報，感謝協助」。
- **驗收**：worker `npm test` 新增 reports 測試全過；`scripts/test_report_dialog.js`、`scripts/test_concept_display.js` 與更新後的 `scripts/test_vault_question_view.js`、`scripts/test_sync_client.js`、`scripts/test_vault_site.py` 全過並列入 deploy-pages.yml；四個建置／驗證腳本通過；本機 wrangler dev＋靜態伺服器瀏覽器實測回報與管理流程。
- **範圍外**：vault 內容檔、`docs/reports/`、遠端 D1 與 Worker 部署、回報通知。

## Risks / Trade-offs

- [concepts.json 變大拖慢首次載入] → 摘要限 160 字；GitHub Pages gzip 後增量約百 KB 級；若日後成為瓶頸再拆檔延遲載入。
- [收合 `## 概念` 區塊誤刪內容] → 只在該段「全部為非圖片 embed 或空行」時移除；含任何文字、圖片或清單的段落原樣保留；raw 筆記不變。
- [Worker 未部署前前端已上線] → 送出回報得到 404，表單顯示「回報服務尚未啟用」，不影響作答；部署順序先後端後前端。
- [回報被濫用灌爆 D1] → 需登入（帳號需管理員核准）、每使用者 5 次／分鐘、open 上限 100、說明 1000 字上限。
- [本機 wrangler dev 的 ratelimit 行為與正式環境不同] → 單元測試以 stub 覆蓋 429 路徑，瀏覽器實測只驗正常流程。

## Migration Plan

1. 對遠端 D1 套用 migration：`npx wrangler d1 migrations apply rex-progress --remote`（只新增 `reports` 表與索引，不動既有資料）。
2. `npx wrangler deploy`（含新 `REPORT_LIMITER` binding 與 `MAX_OPEN_REPORTS_PER_USER`）。
3. 以 `curl` 確認 `POST /reports` 未登入回 401、`GET /admin/reports` 管理員回 200。
4. 推送前端（GitHub Pages 自動建置），`?v=error-reports-20261204` 讓瀏覽器取新版 JS/CSS。
- **回滾**：前端回退即可隱藏功能；Worker 回退後 `reports` 表留存無害；如需移除表，另寫 migration `DROP TABLE reports`。

## Open Questions

- 是否需要讓回報者看到處理結果（例如「我的回報」）？本次不做，待使用量出現再議。
- 管理員處理時是否需要填處理備註？目前只記錄狀態、時間與處理者。
