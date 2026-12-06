# ABD Summary 圖稿交付驗證

日期：2026-09-07。本報告為產製驗證，非醫師核准。

- 252 篇 concept 全部已有處置，無 pending。
- 141 張不同圖稿，另 13 篇共用，合計涵蓋 154 篇概念。
- 98 篇因範圍、複雜度或來源疑義暫緩，各有 Markdown 原因及原 concept 連結。
- 257 份 Markdown、2,408 個 wikilinks、141 張 PNG、144 筆已登錄本機圖片版本檢查通過。
- 252 篇原始 ABD concept 與 172 份既有覆核／metadata 檔案雜湊均未改變；此 172 份基準不含所有 NR 圖片本體。
- `publish: false`、腳註定義、source hash、圖片目前版本及 ABD 標籤檢查通過。

## 最後執行證據

| 檢查 | 結果 |
|---|---|
| `integrate_abd.py` 再次整合 | exit 0；新增 0、修訂版本 0、上傳 0，重跑未重複建立資產 |
| `validate_abd.py` | exit 0；`errors=[]`、`changed_preexisting_paths=[]`、`complete_dispositions=true` |
| `check_manager_readonly.py` | exit 0；localhost catalog 列出全部 141 張 ABD 圖，3 張圖片 GET 200／image/png 且位元組與本機一致 |
| `python -m compileall -q docs/reports/abd-summary-graphics` | exit 0 |
| `git diff --check` | exit 0；僅既有兩份題目 CRLF 提醒，無 whitespace error |

詳細機器結果：`validation.json`、`manager-readonly-validation.json`。逐張 QA 與獨立抽查見各 `batch-*-qa.md`、`handoff*-qa.md`、`independent-readback.md`。

本輪未修改網站程式、未上傳／發布、未提交 Git。HTTP 驗證只證明本機讀取 API，本輪未另測瀏覽器操作或 Obsidian 實際渲染。圖面及來源仍需醫師覆核；摘要／搜尋索引不等同所有訂閱平台全文已讀。
