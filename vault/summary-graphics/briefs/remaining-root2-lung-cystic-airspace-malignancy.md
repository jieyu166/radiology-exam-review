---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - CH
source_concept: lung-cystic-airspace-malignancy
source_sha256: 61583aa18a8bda05bc18d132528b7e951a0e5c5c154fa4f5f61db0d57d21cbb5
---

# 囊性含氣腔相關肺癌：四種型態

![[summary-graphics/images/remaining-root2-lung-cystic-airspace-malignancy-v1.png]]

> [!warning] 待醫師覆核
> AI 概念示意，非真實病例影像。本輪僅存本機。

來源概念：[[concepts/lung-cystic-airspace-malignancy]]

相關題目：原概念未列可核對的明確題號，請從原文考題索引檢視。

## 圖中文字、查證與範圍

Mascalchi 原始研究摘要核對四型，使用正確作者拼字；非其他研究不同編號分類。省略處置時程與FDG閾值。

本輪 2026-09-09 已核對：[公開文章或摘要](https://pubmed.ncbi.nlm.nih.gov/25279848/)。僅使用可讀內容；原文所載訂閱來源的先前查證不等同本輪重新登入。

## 視覺 QA

四型並列非演化順序；核對囊內外結節位置、III 無結節、IV 多囊。

## 精確 imagegen prompt

```text
Create a polished Traditional Chinese radiology educational infographic, landscape 16:9, white background, navy headings, teal/coral accents, crisp vector-style raster illustration, spacious, large legible typography. Only requested text, no extra claims, no logos. Footer exact「教學概念圖｜待醫師覆核」. Title「囊性含氣腔相關肺癌」subtitle「Mascalchi：四種型態」. Four equal cards, SIMPLE flat circle morphology icons (not fake CT), navy thin cyst outline, pale interior, coral soft tissue. Card1 title「I：囊外貼壁結節」: single coral round nodule OUTSIDE right edge of hollow circle, touching outer wall, not penetrating cavity. Card2「II：囊內突起結節」: coral round nodule INSIDE cavity on right inner wall. Card3「III：囊壁增厚」: uniformly thick coral circular wall, no nodule, empty center. Card4「IV：多囊＋軟組織」: several connected air spaces with coral tissue between. Bottom large banner「進行性壁增厚或新生結節：提高肺癌警覺」. Smaller exact「應比較前次影像；型態本身不等於病理確診」. No implication chronological sequence; NO arrows between four types.
```

## 醫師覆核

- [ ] 文字與醫學內容
- [ ] 圖像位置與箭頭
- [ ] 此圖是否適合保留／與相關概念共用
