---
publish: false
---

# Summary 圖稿與醫師覆核

從 [[summary-graphics/NR Summary 圖庫]] 看已選定圖片，從 [[summary-graphics/NR文案索引]] 找可編輯文案，暫緩項目見 [[summary-graphics/NR暫緩與覆蓋清單]]。題庫既有問題集中在 [[醫師覆核總表-2026-09-05]]。

1. 醫師在每份 `briefs/*.md` 核對圖中文字、出處與原 concept；保留引用的限定條件。原 concept 與 question 仍是各自的內容來源。
2. 文案修改後，使用 imagegen 生成新版本，另存檔名；核對文字、解剖示意、箭頭與訊號方向，再更換圖稿的選定 embed。
3. 本機圖片管理介面可編輯資產標題／標籤，將新版上傳 Cloudflare 並保留舊版，再預覽、選擇套用受影響的 Markdown 引用。每次換圖保留備份。
4. 內容與圖片覆核完成後，再依網站原有 Markdown 建置流程發布。圖稿目錄目前不在正式網站 compiler 的來源範圍，生成圖或勾選圖庫清單不會自行發布。

圖片管理的啟動與操作說明：專案 `docs/image-asset-manager.md`。本機服務運行時可開啟 [圖片管理](http://127.0.0.1:8765)。資產中繼資料在 `assets/*.md`，可用 Obsidian 開啟；醫師補充請放在「醫師備註」之後，避免更動版本表結構。

精確 imagegen prompt、選版紀錄、來源讀回及驗證報告保存在專案 `docs/reports/nr-summary-graphics/`。圖庫與索引為可重建頁面；覆核意見請寫在個別圖稿，以免重建索引時遺失。
