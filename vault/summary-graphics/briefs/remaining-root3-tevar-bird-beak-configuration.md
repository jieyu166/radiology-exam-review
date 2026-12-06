---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - CV
source_concept: tevar-bird-beak-configuration
source_sha256: 7b5b6914ba5c4ab17c639eaf853288dc7fb84a2c890f1610402de51b7043cf85
---

# TEVAR：Bird-beak configuration

![[summary-graphics/images/remaining-root3-tevar-bird-beak-configuration-v1.png]]

> [!warning] 待醫師覆核
> AI 概念示意，非真實病例影像。本輪僅存本機。

來源概念：[[concepts/tevar-bird-beak-configuration]]

相關題目：[[questions/2022/2022-435]]

## 圖中文字、查證與範圍

Ueda2010研究支持近端小彎貼合不全及typeIa endoleak風險關聯；圖不把鳥嘴等同已發生內漏，不加長度/角度切點或新處置。

本輪 2026-09-09 已核對：[公開文章或摘要](https://pmc.ncbi.nlm.nih.gov/articles/PMC6939947/)。僅使用可讀內容；原文所載訂閱來源的先前查證不等同本輪重新登入。

## 視覺 QA

確認楔形間隙位於管腔內的小彎與支架間，非血管壁外；不等同已發生內漏。

## 精確 imagegen prompt

```text
Create polished Traditional Chinese radiology educational infographic, landscape 16:9, white background, navy headings, teal/coral accents, crisp flat medical illustration, large legible text. Only requested content, no extra claims. Footer exact「教學概念圖｜待醫師覆核」. Title「TEVAR：Bird-beak configuration」. Large left LOCAL magnified longitudinal schematic of aortic INNER CURVATURE and proximal stent-graft edge, not whole aortic arch. The arterial wall is a thick pink gently concave-up curve along bottom, labelled「主動脈弓內側／小彎」. Arterial lumen is ABOVE pink wall. A blue stent-graft wall inside that lumen lies against the pink wall at the RIGHT side but its proximal LEFT tip lifts up, forming a clearly triangular gold WEDGE GAP between graft underside and pink wall; gold gap wholly INSIDE arterial lumen. Blue graft membrane with gray zigzag stent supports, label「近端覆膜支架」. Teal arrow precisely targets gold gap, label「楔形間隙」. Text small「局部放大示意」. Right three stacked cards:「近端貼合不全」「留意 Type Ia endoleak」「可能伴內折／塌陷風險」. Bottom exact「Bird-beak 是風險線索；仍須檢查是否真正內漏」. No outside-wall rupture, no extravasation, no numeric angles.
```

## 醫師覆核

- [ ] 文字與醫學內容
- [ ] 圖像位置與箭頭
- [ ] 此圖是否適合保留／與相關概念共用
