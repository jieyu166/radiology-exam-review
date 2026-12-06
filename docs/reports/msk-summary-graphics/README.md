# MSK Summary 圖稿與覆核包

本批以 `vault/concepts` 中 MSK 的 176 篇筆記為範圍。單一疾病或可精簡的常見 DDx 產製 AI 教學示意圖；重複概念有限共用、複雜分類或關鍵來源待釐清者具體暫緩。原概念與題目不改寫。

## 醫師使用

在 Obsidian 開啟 vault 根目錄的 `醫師覆核-MSK Summary圖-2026-09-08.md`，連至 MSK 圖庫、文案索引、全概念覆蓋清單與優先覆核事項。每篇新 brief 含原 concept、來源、存取層級、關聯題目及選定圖片的 wikilinks；所有內容 `publish: false`。

圖片管理由專案根目錄 `start-image-manager.cmd` 開啟。重新整理圖片目錄後以 MSK 篩選，可管理標題／標籤、醫師備註、新版與既有引用。部分共用 NR／ABD 圖保留原標籤，可從圖庫中的資產連結查看。選定版是圖庫所嵌入的版本，舊草稿只作比對，不代表核准。

本批未上傳 Cloudflare、未發布網站。醫師核准後另走既有發布流程；AI 文案查核、圖面讀回及結構驗證均不等於醫師核准。

## 產製與驗證紀錄

- `baseline.json`：176 篇原 concepts 的 SHA-256。
- `preexisting-review-baseline.json`：開始前既有圖稿、資產與覆核檔案的 SHA-256。
- `batch-1` 至 `batch-4-manifest.json`：每篇處置、原因、brief 與選定圖。
- `integrated-manifest.json`：整合後 176 篇完整清單。
- `validation.json`：來源／舊檔保留、wikilinks、腳註、題目連結、PNG 與資產版本檢查。
- `manager-readonly-validation.json`：本機 HTTP 目錄與抽樣圖片位元組讀取驗證，不做上傳或編輯。
- `final-audit.md`：最終數量與驗證結果。

使用具 Pillow 的 Python，在專案根目錄執行只讀檢查：

```powershell
python docs/reports/msk-summary-graphics/validate_msk.py
python docs/reports/msk-summary-graphics/check_manager_readonly.py
```

第二項需已啟動 `http://127.0.0.1:8765/` 圖片管理服務。檢查報告會寫入本報告目錄，不改 vault 圖稿。

## 維護限制

`initialize.py`、文案準備／finalize 與整合腳本是本次產製工具，**醫師開始編輯後不可直接重跑**；它們不負責合併醫師修改。後續請直接編輯 Markdown 或使用圖片管理新版流程。JSON 報告只供稽核，不是醫師的主要編輯介面。

圖中解剖為簡化示意，仍須醫師確認病灶位置、方向及臨床限定詞。多數來源由公開搜尋索引段落或 PubMed 摘要讀回，各 brief 如實記錄；未宣稱五平台／訂閱全文皆完整查證。原筆記的爭議答案仍保留，由優先覆核事項連回處理。
