---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - CH
source_concept: pleural-calcification
source_sha256: 426dff1f01b5094774973d2de93b2af97a146b839bc3e1f46d2299141884f367
---

# 肋膜高密度：分布＋病史

![[summary-graphics/images/remaining-root2-pleural-calcification-v2.png]]

> [!warning] 待醫師覆核
> AI 概念示意，非真實病例影像。本輪僅存本機。

來源概念：[[concepts/pleural-calcification]]

相關題目：原概念未列可核對的明確題號，請從原文考題索引檢視。

## 圖中文字、查證與範圍

核對石綿斑塊、陳舊血胸/膿胸及talc pleurodesis擬鈣化。原筆記將吸入/靜脈talcosis與肋膜鈣化相連，圖改依直接來源明確寫胸膜沾黏術病史，待醫師確認原文。

本輪 2026-09-09 已核對：[公開文章或摘要](https://pmc.ncbi.nlm.nih.gov/articles/PMC6459740/)。僅使用可讀內容；原文所載訂閱來源的先前查證不等同本輪重新登入。

## 視覺 QA

石綿局部雙側斑塊與單側胸膜殼對比；talc 明確限於沾黏術，不混用吸入性talcosis。

## 精確 imagegen prompt

```text
Create a polished Traditional Chinese radiology educational infographic, landscape 16:9, white background, navy headings, teal/coral accents, crisp vector-style raster illustration, spacious, large legible typography. Only requested text, no extra claims, no logos. Footer exact「教學概念圖｜待醫師覆核」. Title「肋膜高密度：分布＋病史」. Three equal cards with simplified FRONT lung outline icon (not CT). 1「石綿相關斑塊」two pale-blue lungs, separated patchy gold plaques on BILATERAL lateral pleural outlines and diaphragm outlines, no entire smooth encasement. Text「雙側斑塊；可累及橫膈肋膜」. 2「陳舊血胸／膿胸」two lungs with one side smaller and continuous thick gold pleural shell along ONE lung outline only. Text「常偏單側；看感染或出血病史」. 3「Talc pleurodesis」icon medical history document plus small gold granular material icon, NO procedure needle; text「滑石胸膜沾黏術後」「高密度沉積可模仿鈣化」. Bottom「CT 確認位置與形態；鈣化不能單獨證明良性」. No dosage, instructions, stages or prevalence.
```

## 醫師覆核

- [ ] 文字與醫學內容
- [ ] 圖像位置與箭頭
- [ ] 此圖是否適合保留／與相關概念共用

## 獨立讀回與 v2 校正

獨立讀回發現石綿斑塊觸及兩側肋膈角；v2 移除兩端斑塊，保留穹頂與側胸壁分布。主 agent 已讀回確認。[CT 研究支持肋膈角通常不受累](https://pmc.ncbi.nlm.nih.gov/articles/PMC4559786/)。

```text
Edit ONLY the gold pleural plaques in the LEFTMOST 石綿相關斑塊 panel. Preserve both COSTOPHRENIC ANGLES: remove the gold deposits from the extreme outer lower corners of BOTH lung silhouettes, leaving a clearly visible clean blue empty margin at those sharp outer lower corners. Keep gold plaques on the CENTRAL diaphragm domes and lateral chest wall away from the corners. Also keep apices free of plaque. Do not change the two lungs, text, center old hemothorax panel or right talc panel, title or footer. Make the sparing visible but do not add any new labels.
```
