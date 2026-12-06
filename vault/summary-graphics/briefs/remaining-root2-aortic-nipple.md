---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - CH
source_concept: aortic-nipple
source_sha256: 95710a640353c52953175825a4fa451997d9c0aee01166fd1ffb17c4d8b0bca4
---

# Aortic nipple：先認血管投影

![[summary-graphics/images/remaining-root2-aortic-nipple-v1.png]]

> [!warning] 待醫師覆核
> AI 概念示意，非真實病例影像。本輪僅存本機。

來源概念：[[concepts/aortic-nipple]]

相關題目：[[questions/2019/2019-363]]

## 圖中文字、查證與範圍

核對 aortic knob 外緣小凸與左上肋間靜脈；正常可見比例不同來源約 <5% vs 10%，圖省略比例及細支數目。

本輪 2026-09-09 已核對：[公開文章或摘要](https://pmc.ncbi.nlm.nih.gov/articles/PMC4195836/)。僅使用可讀內容；原文所載訂閱來源的先前查證不等同本輪重新登入。

## 視覺 QA

定位以 PA 胸片左上縱膈投影簡化；靜脈與主動脈本身要清楚分開。

## 精確 imagegen prompt

```text
Create a polished Traditional Chinese radiology educational infographic, landscape 16:9, white background, navy headings, teal/coral accents, crisp vector-style raster illustration, spacious, large legible typography. Only requested text, no extra claims, no logos. Footer exact「教學概念圖｜待醫師覆核」. Title「Aortic nipple：先認血管投影」. Left panel title「PA 胸片：主動脈弓外緣小凸」draw enlarged schematic of ONLY left upper mediastinal outline: a gray rounded aortic knob profile bulging to viewer RIGHT, small blue bump directly on its outer right edge, teal arrow pointing EXACTLY at blue bump. Text「Aortic nipple」at bump; no full chest or lungs or numeric cutoffs. Mark「局部輪廓示意」. Right top card blue vein icon text「左上肋間靜脈」「Left superior intercostal vein」. Right bottom small flow diagram labeled「左上肋間靜脈 → 左頭臂靜脈」. Bottom banner「明顯增大時，檢視靜脈側支與阻塞病史」. Do not draw a true aneurysm, do not imply nipple is aortic wall tissue.
```

## 醫師覆核

- [ ] 文字與醫學內容
- [ ] 圖像位置與箭頭
- [ ] 此圖是否適合保留／與相關概念共用
