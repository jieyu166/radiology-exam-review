# Markdown 網站程式稽核（2026-09-05）

本次只檢查網站程式與重現問題，沒有修改產品程式、醫學內容或部署設定，也沒有發布網站。以下行號以本次工作目錄版本為準。

## 架構判斷

醫師與 AI 編輯 `vault/` 中的 Markdown，再由 compiler 產生 JSON 索引、record projection、原始筆記與圖片，供靜態網站發布，符合「Markdown 為編輯來源」的方向。**JSON 作為可重新產生的 build artifact 是合理的，不需要要求醫師編輯，也不應為了去除 JSON 重寫整個網站。** 需要確保發布資料完全由 Markdown 建置、舊版 JSON 不再作為另一份權威資料。

目前 `index.html:305–309` 載入 ContentStore、NoteRenderer、VaultQuestionView 與 VaultApp；舊版 `exam-mode.js` 與 `question-store.js` 不屬於這個入口的執行流程。

## 已重現問題

| 優先序 | 問題與位置 | 重現結果與影響 |
| --- | --- | --- |
| P1 | `js/content-store.js:40–44,65–71`，部署根目錄 fallback race | `loadIndexes()` 平行載入五個 `dist/*`；第一個 404 將共用 base 改為空字串，其餘請求因此不再重試。root-only publication fixture 拋出 `indexes/concepts.json (404)`，網站初始化失敗。 |
| P1 | `js/note-renderer.js:17–20`，圖片 base 未與 loader 同步 | loader 切換至根目錄後，renderer 仍產生 `dist/assets/hash-img.png`，但部署 artifact 的圖片位於 `assets/`。 |
| P2 | `js/note-renderer.js:43,72–74`，URL 重複 escape | 原文 URL `?a=1&b=2` 變為 HTML `?a=1&amp;amp;b=2`；瀏覽器解碼一次後參數名稱仍錯誤。 |
| P2 | `js/vault-question-view.js:107`，複選題全取消 | `chosen: []` 被算為答錯 1 題、未作答 0 題。空選擇應列為未作答。 |
| P2／前瞻 | `js/note-renderer.js:99`，表格 wikilink alias | 合成 fixture 的 `[[brain-abscess\|Abscess]]` 被管線字元拆為兩格，使兩欄表格產生三個資料格。本次未在現有 vault 表格找到此用法；不是已確認影響現有內容的事件。 |

部署路徑依據：`scripts/build_static_site.py:16–23` 原樣複製入口到 output；`.github/workflows/deploy-pages.yml` 上傳 `dist` 本身為 Pages 根目錄；入口未設定 publication base。

## 程式路徑確認、尚未跑瀏覽器重現

- **P1：提前結束模擬考漏算未載入題目。** `js/vault-app.js:269–273` 只將 `state.examNotes.filter(Boolean)` 交給計分器。選 20 題、只載入第一題就結束，分母將只有已載入的 1 題，其他題目沒有列為未作答。載入失敗或快速按下一題也有漏題風險。此判斷來自程式路徑，重現腳本不宣稱涵蓋此 E2E。
- **模擬考每次使用相同前 N 題。** `js/vault-app.js:247` 使用 `.slice(0,n)`，沒有抽樣；是否恢復隨機抽題應按產品需求處理。

## 驗證方式與限制

在專案根目錄執行：

```powershell
node docs/reports/website-markdown-audit-2026-09-05-repro.js
```

腳本只讀取產品 JavaScript，使用 Node VM 與假的 fetch，不上網、不更動檔案。成功輸出 `checks=5; REPRODUCED=5; PRODUCT_HEALTH=NOT_VERIFIED`，**代表五個問題成功重現，不代表產品測試通過**。產品修正後，這份「證明舊問題存在」的腳本可能 assert 失敗；應另建立驗證正確行為的回歸測試。

現有 `scripts/test_content_store.js`、`scripts/test_note_renderer.js`、`scripts/test_vault_question_view.js` 三組測試均通過，但未涵蓋上述情境。本次未執行正式網站建置、線上部署或瀏覽器 E2E，也未重新統計內容驗證錯誤；前次報告的內容阻擋項目不應混同為這份程式稽核的實測數字。

## 可覆核的修復方案

1. **統一 publication base。** 讓靜態 build 明確指定 artifact 入口的 `./` base，本機原始入口保留適用的 base；ContentStore 與 NoteRenderer 必須使用同一個解析結果。空字串、`./`、專案子路徑不可意外正規化成網站絕對根路徑。若保留 fallback，應先完成單一 manifest 探測再送索引，或令每個請求依自己當初的 URL 重試，不能依共用可變 base 決定重試。
2. **增加部署情境測試。** 以 artifact 根目錄與 GitHub Pages 專案子路徑兩個 fixture，驗證五份 JSON、raw note、question/concept 圖片都能載入；測試應包含同步返回多個 404，避免只驗 manifest。
3. **整份考卷計分。** 在開始考試時準備全部 record 與 source hash，或在交卷時計入全部已選題目；載入失敗須明示，不能默默縮小分母。載入中的下一題按鈕、交卷重入、提前結束與未作答保存均需定義。驗收案例為 20 題只答 1 題後結束，仍 `total=20`、`skipped=19`，且成績只記錄一次。
4. **調整 inline renderer 的 escape 邊界。** 先辨識 Markdown token，再對最終 HTML 的文字／屬性各 escape 一次；回歸案例包含 `&` 查詢參數、`<` 醫學比較符號、引號、惡意 HTML 與不安全 URL。不能為了修雙重 escape 放寬原始 HTML 執行。
5. **以標準化答案陣列判定空選擇。** 計分前使用既有 `_chosenAnswers()`，長度為零即 skipped；同時驗證 null、空字串、空陣列及複選全取消。
6. **保留表格中的合法管線。** 拆表格儲存格時處理 escaped pipe 與 wikilink alias，或採能涵蓋 Obsidian 語法的明確 tokenizer；增加兩欄 alias 表格與一般 DDx 表格案例，確保欄位和文字不變。

上述為待實施方案；本輪沒有將方案當成已修復，也沒有額外變更架構。
