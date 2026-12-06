# ABD Summary 圖製作（2026-09-07）

延續使用者已接受的 NR summary 圖與 Markdown 醫師覆核流程，範圍是本次基線列出的 252 篇 ABD concept。

- 原 concept 與 NR 醫師修改保留；新圖稿使用 `abd-` 前綴。
- 每篇逐一判定：適合單一疾病／聚焦 DDx 者產圖；重複者可共用；過廣、分期／技術／解剖或來源不足者列明原因。
- 文案 3–6 個主要辨識點，逐點連到實讀來源，記存取層級；不臆補未核實閾值。
- 圖片由 imagegen 生成、逐張目視讀回，保留確切 prompt 與 QA。清楚標示示意圖，不冒充真實病例。
- Markdown 保持 `publish: false`，連結原 concept、題目與圖片，全部等待醫師覆核。
- 最終整合 ABD 圖庫、覆核清單、暫緩與覆蓋清單，登錄本機資產與 ABD 標籤；本輪不公開上傳或發布。

分工依排序各 63 篇，見 `assignment-1.json` 至 `assignment-4.json`。各批獨立文案、圖片、manifest；主 agent 整合與獨立抽查。

驗收：252 篇皆有 disposition；產圖項目圖片存在且可讀；wikilink 可解析；逐篇原 concept SHA256 不變；所有新圖稿維持待覆核狀態；不修改 NR 選圖與醫師內容。
