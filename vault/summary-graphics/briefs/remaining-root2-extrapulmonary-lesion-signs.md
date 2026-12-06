---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - CH
source_concept: extrapulmonary-lesion-signs
source_sha256: 2968c9cfc0a2a580adfcf30ea0fb7eddd01572e8b206ecb2cbec6e7f74fbf167
---

# 肺外病灶：先找中心，再看邊界

![[summary-graphics/images/remaining-root2-extrapulmonary-lesion-signs-v1.png]]

> [!warning] 待醫師覆核
> AI 概念示意，非真實病例影像。本輪僅存本機。

來源概念：[[concepts/extrapulmonary-lesion-signs]]

相關題目：[[questions/2016/2016-285]]

## 圖中文字、查證與範圍

核對肺外鈍角、肺實質病灶常銳角；補 PMC3932573 支持推擠肺血管及 incomplete border。原筆記 chest wall tumor 引用題名與年頁不符（正確同名 PMID21571655 為2011;31:749–770），保留原文並列醫師覆核。

本輪 2026-09-09 已核對：[公開文章或摘要](https://pmc.ncbi.nlm.nih.gov/articles/PMC6100645/)。僅使用可讀內容；原文所載訂閱來源的先前查證不等同本輪重新登入。

## 視覺 QA

鈍角/銳角為常見徵象有例外；圖只示意病灶中心與血管推移，不當絕對分類。

首稿肺外病灶呈朝肺野尖出的三角形，已修成胸壁廣基底、肺側圓凸且壁端漸細的隆起；箭頭已改指胸壁交接處，血管繞過病灶。主 agent 重新讀回選定修正版。

補充查證：[Radiological review of pleural tumors](https://pmc.ncbi.nlm.nih.gov/articles/PMC3932573/) 支持推擠肺血管與 incomplete border sign；原筆記同名 chest wall tumor 文獻的正確書目可由 [PubMed](https://pubmed.ncbi.nlm.nih.gov/21571655/) 查核。

## 精確 imagegen prompt

```text
Create a polished Traditional Chinese radiology educational infographic, landscape 16:9, white background, navy headings, teal/coral accents, crisp vector-style raster illustration, spacious, large legible typography. Only requested text, no extra claims, no logos. Footer exact「教學概念圖｜待醫師覆核」. Title「肺外病灶：先找中心，再看邊界」. Two large schematic panels with each chest wall drawn as vertical gray strip at LEFT, lung space right pale blue. Left panel title「肺外／肋膜病灶」: broad-base coral lenticular mass projects from chest wall smoothly into lung, tapering superiorly/inferiorly; highlight soft taper transition, NO numeric angle arc. Blue pulmonary vessels curve AROUND mass and are displaced into lung, do not go through mass. Labels「胸壁或肋膜為中心」「常呈鈍角與漸細邊緣」「推擠肺血管」. Right panel title「肺內病灶」: round coral intrapulmonary nodule centered in lung just touching chest wall at narrow base. labels「中心在肺實質」「常呈銳角」. Small bottom inset text only「Incomplete border：肺野側邊緣清楚，胸壁側邊緣不清」. Final banner「夾角是線索；仍以 CT 確認起源與侵犯範圍」. Not full anatomy or fake clinical image.

QA EDIT:
Edit ONLY the LEFT illustration in this infographic. Replace the triangular pointed orange mass with a broad-based smooth rounded lenticular MOUND against the vertical chest wall: a long flat base along the wall, convex curved surface toward lung, upper and lower ends gradually tapering into the chest wall at the wall contact. NO pointed tip toward the lung. Redirect the arrow from label 常呈鈍角與漸細邊緣 to the LOWER wall-contact transition, not the distal convex surface. Blue vessels curve around and are displaced by the rounded mass; do not pass through it. Keep entire right panel, all exact text, footer, colors, layout unchanged. Preserve teaching schematic status.
```

## 醫師覆核

- [ ] 文字與醫學內容
- [ ] 圖像位置與箭頭
- [ ] 此圖是否適合保留／與相關概念共用
