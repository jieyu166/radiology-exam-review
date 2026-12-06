---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - CH
source_concept: pulmonary-calcification
source_sha256: bcf284aa838494dc75a8bce0720bd68b0b17de31ff520f08c2a4edcae83b40d0
---

# 肺鈣化與骨化：三個不同概念

![[summary-graphics/images/remaining-root2-pulmonary-calcification-v1.png]]

> [!warning] 待醫師覆核
> AI 概念示意，非真實病例影像。本輪僅存本機。

來源概念：[[concepts/pulmonary-calcification]]、[[concepts/calcified-pulmonary-metastases]]、[[concepts/pulmonary-ossification]]

相關題目：[[questions/2021/2021-028]]、[[questions/2016/2016-141]]

## 圖中文字、查證與範圍

三概念共圖限定常見機轉鑑別，不涵蓋全部鈣化型態、PAM、骨化病因或腫瘤清單。骨化結節型可見慢性肺靜脈鬱血、樹枝型可見ILD，避免絕對互斥；腫瘤例子由原筆記及PMC11946818補足。

本輪 2026-09-09 已核對：[公開文章或摘要](https://pubmed.ncbi.nlm.nih.gov/40338797/)。僅使用可讀內容；原文所載訂閱來源的先前查證不等同本輪重新登入。

## 視覺 QA

核心区分鈣化腫瘤、代謝沉積、真骨形成；不以血鈣正常與否作唯一鑑別。

## 精確 imagegen prompt

```text
Create a polished Traditional Chinese radiology educational infographic, landscape 16:9, white background, navy headings, teal/coral accents, crisp vector-style raster illustration, spacious, large legible typography. Only requested text, no extra claims, no logos. Footer exact「教學概念圖｜待醫師覆核」. Title「肺鈣化與骨化：三個不同概念」. THREE equal cards with large schematic icons, white background. Card1 title「鈣化肺轉移」subtitle「Calcified metastases」 show several solid coral circular nodules with gold mineral flecks in each (no entire lung). Text「腫瘤結節含鈣化」「例：骨肉瘤、黏液性腺癌」「結合原發腫瘤與治療史」. Card2 title「轉移性肺鈣化」subtitle「Metastatic pulmonary calcification」simple blue kidney icon plus small diffuse gold deposits symbol. Text「代謝異常造成鈣鹽沉積」「不是腫瘤轉移」「結合腎病史、鈣磷狀態」. Card3 title「肺骨化」subtitle「Pulmonary ossification」show two clean bone-colored texture motifs side by side: several dots labelled「結節型」and branching twigs labelled「樹枝型」. Text「形成真正骨組織」「結節型：可見慢性靜脈鬱血」「樹枝型：可見間質性肺病」. Bottom banner「高密度不是單一診斷；整合型態、分布與病史」. No thresholds, no fake CT, no causal arrows between three cards.
```

## 醫師覆核

- [ ] 文字與醫學內容
- [ ] 圖像位置與箭頭
- [ ] 此圖是否適合保留／與相關概念共用
