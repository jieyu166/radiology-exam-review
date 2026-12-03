## Context

發布管線：vault 筆記 → `scripts/vault_site/compiler.py` 的 `build_package` 產出 `dist/notes/**`（raw markdown）、`records/**`、`manifest.json`、`indexes/*.json`、`build-report.json`。前端 `js/vault-question-view.js` 以 record 內 `sr.front/back/options` 的行號範圍切 raw note，再交給 `js/note-renderer.js` 渲染。`validate_package` 重新編譯並比對 manifest 欄位、raw 雜湊（現行規格要求 raw 與 source 位元組相同）、outline 標題。CI（deploy-pages.yml）依序跑 cutover audit、build、validate、smoke tests。

問題：raw note 原樣上線，因此 SR 排程註解（HTML 註解）與「Summary 圖・待醫師覆核」callout 都會出現在網站；本機 vault 內未覆核的 summary-graphics 圖若未提交，會讓 build 報 `missing_required_asset` 而失敗。題卡詳解多為 AI 產製，網站無覆核狀態標示。

## Goals / Non-Goals

**Goals:**

- 網站上不出現任何 HTML 註解，也不出現待醫師覆核的 summary callout。
- 本機未提交、未覆核的 summary 圖不會讓 CI 失敗。
- 建置報告可稽核被排除的待覆核圖數量與位置。
- 題卡揭曉後清楚標示詳解是否經醫師覆核。
- 既有作答紀錄（以 `sourceSha256` 綁定）不受影響。

**Non-Goals:**

- 不修改 vault 內任何筆記，也不改 Obsidian 端工作流程。
- 不處理 Obsidian `%% ... %%` 註解（本次需求未要求）。
- 不處理 inline code span 內出現的 `<!--`（vault 內無此用法）。
- 概念卡不加覆核徽章（概念卡沒有 `checked` 欄位）。
- 不修改一次性遷移驗收腳本 `scripts/accept_vault_native_migration.py`。

## Decisions

### 在編譯端過濾，而非前端渲染端

過濾放在 compiler 的發布邊界：一處處理、所有消費端（題卡、概念頁、未來任何使用 raw 的功能）一致，且被排除的內容根本不會進入 `dist/`，無法被直接下載。待覆核 callout 必須在編譯端處理，才能讓其中的 embed 不被解析、不報 `missing_required_asset`、不被複製到 assets；HTML 註解跟著在同一個過濾器處理，避免兩套規則。替代方案「note-renderer 端剝除註解」只解決顯示，raw 仍含註解，且需要前後端各自維護註解語法，故不採用。

### 以空行取代被排除的行，保留行號

過濾器逐行運作，被排除的整行改為空字串（保留原換行符），行內註解只移除註解片段。總行數不變，因此 `sr.front/back/options` 行號範圍、outline `startLine`、診斷行號都仍對應 vault 原始檔，Obsidian 端回查位置不變。不採用「等長空白」：所有消費端只用行號、不用字元位移，空行最簡單且不會意外形成 Markdown 縮排程式碼區塊或硬換行。行內註解移除後若該行只剩空白則清成空行；有殘留文字時去除行尾空白，避免產生 Markdown 硬換行。

過濾器以 `str.splitlines(keepends=True)` 切行，與 compiler 其他行號計算所用的 `splitlines()` 一致；若過濾後內容無變化，直接輸出原始位元組（不經解碼再編碼），保證無過濾對象的筆記 raw 與 source 位元組完全相同。

### 範圍界定

- 只過濾 frontmatter 之後的 body；frontmatter 原樣保留（record 的 `frontmatter` 來自原始解析）。
- 圍欄程式碼區塊（``` 或 ~~~）內不過濾，與 CommonMark 語意一致。
- 待覆核 callout：header 行符合 callout 語法且標題以 `Summary 圖・待醫師覆核` 開頭（callout 類型與折疊符號不限），連同其後所有連續以 `>` 開頭的行。此分組規則與 `note-renderer.js` 把連續 `>` 行視為同一個 callout 的規則相同，所以排除範圍恰好等於網站原本會渲染成該 callout 的範圍。
- 未閉合的 `<!--`：依 CommonMark HTML block 語意，註解延續到文件結尾，因此同樣移除到 body 結尾，並發出 `unterminated_html_comment` warning 讓作者察覺。

### 雜湊：保留 `sourceSha256`，新增 `publishedSha256`

`sourceSha256` 是作答紀錄與考試紀錄綁定題目版本的識別（`vault-question-view.js` 的 `buildResult`、`vault-app.js` 考試紀錄），語意維持為 vault 原始檔雜湊，既有進度不需遷移。新增 `publishedSha256`（raw asset 實際位元組雜湊）於 manifest entry 與 record。`validate_package` 的 `raw_source_hash_mismatch` 改為比對重新編譯得到的 `publishedSha256`，manifest 欄位比對清單加入 `publishedSha256`。outline 比對使用過濾後文字計算的 outline（與 build 同一函式），所以 validate 與 build 一致。

cutover audit 只比較 vault 原始檔在編譯前後是否被改寫（`sourceIntegrity`），本變更不寫 vault，audit 不需修改。

### 建置報告

`build-report.json` 新增：

- `excludedPendingSummaryImages`：清單，每筆 `{sourcePath, startLine, endLine, embeds}`，`embeds` 為區塊內 `![[...]]` 與 `![](...)` 的目標。
- `counts.excludedPendingSummaryImages`：被排除的 callout 區塊數。
- `counts.strippedHtmlComments`：移除的 HTML 註解數。

清單依 `sourcePath`、`startLine` 排序，維持輸出可重現。

### 題卡覆核徽章

資料來源：record 的 `frontmatter.checked`（compiler 已把 frontmatter 原樣寫入 record，題卡渲染時 `note.record` 已載入，不需新的 fetch；questions index 也已有 `checked` 欄位但題卡 view 不持有 index entry）。判定：`true` 或字串 `true`（不分大小寫）視為已覆核，其餘（`false`、缺欄、其他值）視為未覆核——保守預設，避免把未知狀態標成已覆核。

顯示：揭曉後在 `vault-question-back` 內、答案徽章與更正提示之後、參考來源與詳解本文之前：

- 未覆核：琥珀色小徽章「AI 詳解・未覆核」（`vault-explanation-status unreviewed`），明顯但不搶答案徽章。
- 已覆核：選擇顯示低調的綠色小字「醫師已覆核」（`vault-explanation-status reviewed`）。理由：只有負面標示時，學員無法區分「已覆核」與「舊資料沒有標示」；正面小標讓兩種狀態都可辨識，且視覺權重低、不干擾。

CSS 新增樣式集中附加在 `css/main.css` 檔尾，以註解標示區塊。

## Implementation Contract

**In scope：**

- `scripts/vault_site/compiler.py`：新增發布過濾函式 `filter_publication_text`、`SourceNote.published_bytes/published_text/publication_filter` 屬性；`body_text`、`_outline`、`_syntax_inventory`、`_question_projection` 改用過濾後文字；raw 寫出過濾後位元組；manifest/record 加 `publishedSha256`；build report 加清單與計數、`unterminated_html_comment` warning；`validate_package` 改比對 `publishedSha256`。
- `js/vault-question-view.js`：`renderHtml` 揭曉後輸出覆核狀態標示；匯出判定函式 `isExplanationReviewed` 供測試。
- `css/main.css`：檔尾新增 `.vault-explanation-status` 樣式。
- 測試：`scripts/test_publication_filter.py`（unittest）、`scripts/test_question_review_badge.js`（node）；`.github/workflows/deploy-pages.yml` smoke tests 加入兩個新測試。

**Out of scope：** vault 內容、`scripts/accept_vault_native_migration.py`、`js/note-renderer.js` 行為、概念頁、帳號／worker 相關檔案。

**驗收：**

- `python scripts/vault_site/compiler.py --vault vault --output tmp/crs-check` 回傳 0；`tmp/crs-check/notes/questions/2016/2016-001.md` 不含 `<!--`；build report `counts.excludedPendingSummaryImages` > 0。
- `python scripts/validate_vault_site.py --vault vault --output tmp/crs-check --report tmp/crs-val.json` 回傳 0。
- `python scripts/audit_vault_native_cutover.py --vault vault --report tmp/crs-audit.json` 回傳 0。
- 既有 Python／node 測試與新測試全數通過。
- 瀏覽器：2016-001 揭曉後無 SR 註解且顯示「AI 詳解・未覆核」；breast-bpe 概念頁無待覆核 summary 圖。

## Risks / Trade-offs

- [raw 不再與 source 位元組相同] → 以 `publishedSha256` 取代驗證對象，無過濾對象的筆記仍位元組相同；規格同步修改。
- [未閉合註解會隱藏到文件結尾的內容] → 與 Obsidian／CommonMark 顯示一致，並以 warning 告知作者。
- [待覆核 callout 後面緊接（無空行）另一個 callout 會一起被排除] → 與網站原本把連續 `>` 行合併渲染的行為一致；作者在 Obsidian 也會看到兩者合併。
- [`accept_vault_native_migration.py` 以 sourceSha256 比對 raw 會對過濾過的筆記報不符] → 該腳本是一次性遷移驗收、不在 CI，列為待決事項，不在本變更修改範圍。
