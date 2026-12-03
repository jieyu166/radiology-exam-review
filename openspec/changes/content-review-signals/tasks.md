## 1. 編譯端發布過濾

- [x] 1.1 實作 Exclude unreviewed summary graphics and HTML comments from published notes：在 `scripts/vault_site/compiler.py` 新增 `filter_publication_text`（依「在編譯端過濾，而非前端渲染端」、「以空行取代被排除的行，保留行號」與「範圍界定」決策：只過濾 body、略過圍欄程式碼、待覆核 callout 整塊清空、HTML 註解含多行移除、未閉合註解移除到結尾並回報），行數不變；驗證：`python scripts/test_publication_filter.py` 中 filter 相關測試（SR 註解、多行、行內、圍欄、callout、已覆核 callout、未閉合）通過。
- [x] 1.2 `SourceNote` 提供 `published_bytes`／`published_text`，`body_text`、`_outline`、`_syntax_inventory`、`_question_projection` 改用過濾後文字，使待覆核 callout 內的 embed 不再解析、不報 `missing_required_asset`、不複製進 assets；驗證：測試 `test_pending_callout_with_missing_local_image_builds` 通過。
- [x] 1.3 Publish every eligible vault note as raw Markdown 的新契約：raw 寫出過濾後位元組，無過濾對象時與 source 位元組相同；依「雜湊：保留 `sourceSha256`，新增 `publishedSha256`」在 manifest entry 與 record 加 `publishedSha256`；驗證：`test_filtered_raw_note_hashes` 與既有 `python scripts/test_vault_site.py` 通過。
- [x] 1.4 依「建置報告」決策在 build report 輸出 `excludedPendingSummaryImages` 清單（sourcePath/startLine/endLine/embeds，排序穩定）與 `counts.excludedPendingSummaryImages`、`counts.strippedHtmlComments`，未閉合註解發 `unterminated_html_comment` warning；驗證：`test_build_report_counts_exclusions` 通過，且重複 build 位元組相同（`test_repeated_build_is_byte_deterministic`）。

## 2. 驗證器

- [x] 2.1 Preserve unknown source content explicitly 的新契約：`validate_package` 以重新編譯的 `publishedSha256` 比對 raw asset、manifest 欄位比對加入 `publishedSha256`、outline 比對使用過濾後文字；驗證：`test_validator_accepts_filtered_and_rejects_unfiltered_raw`（過濾後通過、換回未過濾 raw 時報 `raw_source_hash_mismatch`）通過。

## 3. 題卡覆核徽章

- [x] 3.1 Show explanation review status on revealed questions：依「題卡覆核徽章」決策，`js/vault-question-view.js` 的 `renderHtml` 在揭曉後於答案徽章／更正提示之後、參考來源與詳解之前輸出 `AI 詳解・未覆核`（`checked` 非 true）或 `醫師已覆核`（`checked` 為 true 或字串 true），未揭曉不輸出，並匯出 `isExplanationReviewed`；驗證：`node scripts/test_question_review_badge.js` 通過，既有 `node scripts/test_vault_question_view.js` 通過。
- [x] 3.2 在 `css/main.css` 檔尾以註解標示的區塊新增 `.vault-explanation-status`（unreviewed 琥珀色徽章、reviewed 低調綠色小字）樣式，不覆蓋他人修改；驗證：瀏覽器檢視 2016-001 揭曉後徽章樣式正確顯示。

## 4. CI 與整體驗證

- [x] 4.1 `.github/workflows/deploy-pages.yml` smoke tests 加入 `python scripts/test_publication_filter.py` 與 `node scripts/test_question_review_badge.js`，push paths 涵蓋新 Python 測試；驗證：`python scripts/test_deploy_workflow.py` 通過且 workflow 文字含兩個新指令。
- [ ] 4.2 全量驗證：`python scripts/vault_site/compiler.py --vault vault --output tmp/crs-check`、`python scripts/validate_vault_site.py --vault vault --output tmp/crs-check --report tmp/crs-val.json`、`python scripts/audit_vault_native_cutover.py --vault vault --report tmp/crs-audit.json` 皆回傳 0，且 `tmp/crs-check/notes/questions/2016/2016-001.md` 不含 `<!--`、build report 記錄被排除的待覆核圖數量；所有既有 Python／node 測試通過。
- [x] 4.3 瀏覽器端到端：以 `qbank-static` 靜態伺服器載入建置輸出，確認 2016-001 揭曉後詳解無 SR 註解且顯示「AI 詳解・未覆核」，breast-bpe 概念頁不顯示「Summary 圖・待醫師覆核」callout 與其圖片。
