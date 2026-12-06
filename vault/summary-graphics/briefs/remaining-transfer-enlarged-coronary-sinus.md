---
publish: false
status: image-generated-needs-physician-review
source_concept: enlarged-coronary-sinus
source_concepts:
  - enlarged-coronary-sinus
source_sha256: f671a906622fdbffbb0d7d639422be48154bd01cb23717d30ea213da79335765
---

# Enlarged (Dilated) Coronary Sinus｜概念圖覆核

![[summary-graphics/images/remaining-transfer-enlarged-coronary-sinus-v1.png]]

來源：[[concepts/enlarged-coronary-sinus]]

> [!warning] 待醫師覆核
> 教學概念圖；原文未修改，未發布。

## 查證及範圍

PLSVC 原始病例顯示 CS 擴張且需與右房壓升高、其他回流病因鑑別；不將 CS 擴張單獨視為 PLSVC 確診。

https://pmc.ncbi.nlm.nih.gov/articles/PMC5358287/

## 圖面 QA

已讀回修正版，以英文 Coronary sinus 替代生成錯字；壓力與異常回流關係正確，未當作完整鑑別。

## Imagegen prompt

```text
Create a polished landscape scientific-educational radiology concept infographic. Pure WHITE background, navy title, teal/coral accents, clean flat medical diagrams, generous whitespace, large exact Traditional Chinese labels with English terminology. No extra prose beyond requested. No fake clinical scan. Footer exact: 教學概念圖｜待醫師覆核. Title 冠狀竇擴大：壓力還是異常回流？ Two large parallel cards. Card1 壓力增加：右心房壓力升高 -> 冠狀竇擴大 with simple pressure icon. Card2 額外回流：PLSVC -> 冠狀竇 -> 右心房 with three node arrows. Tiny subtitle PLSVC：永存左上腔靜脈. Bottom smaller DDx list 亦需考慮：瘻管、肺靜脈回流異常、unroofed coronary sinus. Banner 追蹤回流路徑，勿只量直徑. No true heart anatomy or percentages.
QA edit:
Correct EVERY Chinese occurrence of 冠狀寶 / 冠寶 to 冠狀竇 / 冠狀竇. Correct title exact 冠狀竇擴大：壓力還是異常回流？. Correct all CS Chinese labels to 冠狀竇. Preserve all diagrams, English, other text, footer.
QA edit: Replace EVERY occurrence of the misspelled Chinese 冠狀寶 with English 'Coronary sinus'. Title replace with 'Coronary sinus 擴大：壓力還是異常回流？'. All locations must use English Coronary sinus; do not attempt the Chinese sinus character again. Keep all other content.
```

## 相關題目

- [[questions/2022/2022-366]]
