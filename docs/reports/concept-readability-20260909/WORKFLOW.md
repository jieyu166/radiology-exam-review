# Concept 教學式改寫規格

使用者 2026-09-09 授權：所有 concept 用 hung-yi-lee skill 增加可讀性，不杜撰；需要補充時用 radiology-topic-research 與 PubMed，遇登入開瀏覽器交使用者登入。

## 寫入與保留

- 原稿完整快照在 originals；inventory.json 保留開始時 SHA-256。原 vault/concepts 本輪不覆寫。
- 成品寫 vault/concept-rewrites/<slug>.md；全庫逐篇處理，不能用通用前言加原文冒充改寫。
- draft frontmatter 使用 source_concept、source_sha256、publish: false、review_status: needs-physician-review；不要複製 concepts / aliases，避免形成重複題目索引。可保留 name / subspecialty。
- 內容開頭連 [[concepts/<slug>]]；清楚標示原引用沿用、未逐項重新查證，新增查證逐項標註。
- 實質重寫主體：判讀問題與學習路線→直覺與術語→分步影像判讀→鑑別與誤解→回顧；按主題調整長度。不新增沒有來源的機轉或臨床決策。
- 全部原有獨特重點、限制、數字、鑑別、來源、題目、Dataview、圖片須保留；重複敘述可整併。原文疑義用待核對區保留原主張並說明，不能偷偷刪除或修正。原題目與圖片區塊原樣保留。
- 只借教學方法，不聲稱醫學內容出自李宏毅，不模仿身份、虛構病例或強加口頭禪。具體例子只能用原文已給的影像情境；比喻需標示界限。
- 原 footnote 定義原樣保留。新增引用用不同 id；實際開啟來源與 PubMed 查證才標 verified，未登入來源不可說讀過。不得下載 PDF。
- 每篇完成另存 reports/<slug>.json：id、source_sha256、draft、status、preserved_sections、merged_repetitions、uncertainties、new_sources、coverage_notes。包含逐節內容去向；不以程式結構檢查代替醫學保真讀回。
- 遇重大疑義仍可產出有註記的保守草稿，status needs-source-verification。登入阻擋交主 agent，繼續不依賴登入的篇目。
- 主 agent 維護總清單與 inventory；worker 不改共享檔、不改 originals、不發布、不修改圖片。

## 驗證與狀態

驗證原稿 hash 未變、圖片與題目／dataview 保留、footnotes 無遺漏／懸空、連結存在、source scope 一致。另人工讀回改寫的內容去向和措辭。格式通過不等於醫師核准。
_concepts-MOC 為導航頁，保留並單列 not-clinical-concept；不可當疾病文章改寫。
