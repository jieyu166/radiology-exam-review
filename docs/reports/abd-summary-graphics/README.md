# ABD Summary 圖稿產製紀錄（2026-09-07）

本目錄是本次產製與驗證紀錄。醫師編輯介面仍為 vault 的 Markdown；這裡的 JSON 是分工、雜湊與生成規格快照，不是網站新的內容來源，也不要求醫師編輯 JSON。

## 醫師使用

從 `vault/醫師覆核-ABD Summary圖-2026-09-07.md` 進入圖庫、文案、覆蓋清單。逐點來源與相關考題 wikilinks 在 `vault/summary-graphics/briefs/abd-*.md`。所有新圖均為 AI 教學示意，尚未核准發布。

圖片 metadata 使用既有 `scripts/image_asset_manager.py` 的 Markdown 格式並加上 ABD 標籤，本次只有本機登錄，未呼叫上傳、套用雲端引用或發布。

## 產製紀錄

- `baseline.json`：252 篇原始 ABD concept 的 SHA-256。
- `preexisting-review-baseline.json`：既有 172 份覆核筆記及圖片 metadata 的雜湊；不包含每一張 NR 圖片本體。
- `batch-*-manifest.json`：四組最終處置與選用版本；`generated`／`shared` 均仍待醫師覆核，`hold` 附原因。
- `integrated-manifest.json`：當次整合快照；不取代醫師後續的 Markdown 編修。
- `*-prompt.txt`、內容規格與 `*-qa.*`：來源摘要、生成提示及圖面讀回紀錄。落選版本不引用於正式覆核圖庫。
- `independent-readback.md`：主 agent 對分工圖面的獨立抽查。
- `validation.json`：最近一次完整唯讀檢查結果。

## 驗證

需求：Python 3、Pillow；沿用專案 image manager 的相依套件。於專案根目錄執行：

```powershell
python -X utf8 docs/reports/abd-summary-graphics/validate_abd.py
git diff --check
```

驗證包括完整概念清單、原 concept／既有覆核檔雜湊、Markdown 發布旗標、題目與圖像 wikilinks、腳註定義、PNG 解碼、選用圖片與 metadata 雜湊及 ABD 標籤。

`integrate_abd.py` 與 `*_prepare.py`／`*_finalize.py` 是本輪產製輔助腳本，會寫入生成索引或新圖 brief。**醫師開始編輯後不要直接重跑產製腳本**；先比較 Markdown、選用版本與快照，保留人工改動。唯讀 validator 也會將後續合法人工改動報為基準差異，需人工判讀。

## 限制

圖面檢查不是臨床內容核准。來源存取層級明列於 brief；搜尋索引／摘要不代表已完整存取所有訂閱平台。圖庫常以限定子題取代複雜全文，須一起閱讀範圍說明。網站發布及醫師審核不由此腳本自動執行。
