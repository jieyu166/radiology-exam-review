---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - CH
source_concept: lung-nodule-margins
source_sha256: 2f5cf786bd1b914073b17185e6c71b19b97fccae215121858f6d2d03332b8bd8
---

# 肺結節：看邊緣，也看生長

![[summary-graphics/images/remaining-root2-lung-nodule-margins-v1.png]]

> [!warning] 待醫師覆核
> AI 概念示意，非真實病例影像。本輪僅存本機。

來源概念：[[concepts/lung-nodule-margins]]

相關題目：原概念未列可核對的明確題號，請從原文考題索引檢視。

## 圖中文字、查證與範圍

NELSON 原始研究支持實質非鈣化結節大小及分葉/毛刺風險方向；圖不沿用特定樣本LR，不把多發結節疾病清單定成診斷法。

本輪 2026-09-09 已核對：[公開文章或摘要](https://pubmed.ncbi.nlm.nih.gov/17920800/)。僅使用可讀內容；原文所載訂閱來源的先前查證不等同本輪重新登入。

## 視覺 QA

分葉呈圓鈍起伏、毛刺呈放射細線；避免 smooth＝benign。

## 精確 imagegen prompt

```text
Create a polished Traditional Chinese radiology educational infographic, landscape 16:9, white background, navy headings, teal/coral accents, crisp vector-style raster illustration, spacious, large legible typography. Only requested text, no extra claims, no logos. Footer exact「教學概念圖｜待醫師覆核」. Title「肺結節：看邊緣，也看生長」subtitle「實質性結節的形態線索」. Three large side-by-side clean circular morphology icons, NOT CT: first smooth filled teal circle label「平滑 Smooth」under「不能單獨排除惡性」; second coral round lobulated nodule (smooth rounded lobules) label「分葉 Lobulated」; third coral nodule with fine radial irregular spicules label「毛刺 Spiculated」. Bracket below second+third exact「提高惡性可能，仍須整合判讀」. Bottom four small icons with exact labels「大小」「生長變化」「密度類型」「臨床風險」. Footer addition「示意不含風險百分比或追蹤時程」.
```

## 醫師覆核

- [ ] 文字與醫學內容
- [ ] 圖像位置與箭頭
- [ ] 此圖是否適合保留／與相關概念共用
