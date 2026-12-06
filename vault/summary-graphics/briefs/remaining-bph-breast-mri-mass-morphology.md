---
publish: false
source_concept: breast-mri-mass-morphology
source_sha256: 1bdae823ea5e9d5ebd1459c4af2bcee8b45cf9f9ad6d860946201fdcab8d259f
status: image-generated-needs-physician-review
---

# 乳房 MRI：Rim enhancement

![[summary-graphics/images/remaining-bph-breast-mri-mass-morphology-v1.png]]

> [!warning] 待醫師覆核
> AI 概念示意，非真實病例影像。本輪僅建立本機審核稿。

來源概念：[[concepts/breast-mri-mass-morphology]]

相關題目：[[2018-009]]

## 圖中文字與來源

- 環狀強化為周邊強化比中心明顯，屬可疑形態徵象。[^1]
- 良性發炎、脂肪壞死等亦可呈環狀強化。[^1]
- 須合併形態、T2／脂肪訊號、動力學及臨床，不能單一徵象定良惡。[^1]

[^1]: 原概念筆記既有引用；本輪於 2026-09-09 再核對 [乳房 MRI：Rim enhancement 相關來源](https://pubmed.ncbi.nlm.nih.gov/21956365/)。來源支持核心示意，未追加原文以外數字。

## 視覺 QA

已視覺檢查三種強化型態區分、環狀強化中心較周邊淡，文字完整；未照原文一律BI-RADS4–5或環厚薄良惡規則。待醫師覆核。

## 完整 imagegen prompt

```text
Create clean 16:9 white opaque Traditional Chinese radiology infographic navy/teal. Title '乳房 MRI：Rim enhancement'. Three large stylized flat circles/ovals on soft gray panels. LEFT uniformly teal filled oval '均質強化'. CENTER irregular patchy teal oval '異質強化'. RIGHT oval with thick bright teal enhancing rim and pale center '環狀強化：周邊比中心明顯'. These are signal-pattern diagrams not real MRI, no axes. Bottom two cards exactly 'Rim enhancement 是可疑形態徵象' and '良性發炎、脂肪壞死等也可呈環狀強化'. Bottom full-width caution '合併形態、T2／脂肪訊號、動力學與臨床；不能單一徵象定良惡'. Footer '概念示意｜待醫師覆核'. No automatic BI-RADS grades, no ring-thickness rule, no extra claims.
```

## 醫師覆核

- [ ] 文字及醫學內容
- [ ] 解剖與影像示意
- [ ] 是否需要此概念圖
