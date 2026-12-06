---
publish: false
source_concept: breast-dcis
source_sha256: 100436f33e652a5b236ca60517bea13df1c1a44dfa6ca562b1465dff002f7294
status: image-generated-needs-physician-review
---

# DCIS：MRI看非腫塊強化

![[summary-graphics/images/remaining-bph-breast-dcis-v1.png]]

> [!warning] 待醫師覆核
> AI 概念示意，非真實病例影像。本輪僅建立本機審核稿。

來源概念：[[concepts/breast-dcis]]

相關題目：[[2022-286]]

## 圖中文字與來源

- MRI常見節段或線狀NME，內部成簇或異質強化。[^1]
- 動力學多變，NME並非DCIS專屬。[^1]

[^1]: 原概念筆記既有引用；本輪於 2026-09-09 再核對 [DCIS：MRI看非腫塊強化 相關來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC6537897/)。來源支持核心示意，未追加原文以外數字。

## 視覺 QA

已視覺檢查節段楔形尖端朝乳頭、線狀分布清楚；標示為強化示意非鈣化。待醫師覆核。

## 完整 imagegen prompt

```text
Create clean white opaque 16:9 Traditional Chinese medical infographic navy teal. Title 'DCIS：MRI 看非腫塊強化'. Two large simplified breast profiles side-by-side. Both nipple at LEFT tip. Left breast shows clusters of small teal enhancement dots forming triangular segment with apex at nipple and broad base deeper RIGHT; label 'Segmental：節段分布'. Right shows thin linear branching teal clumps extending along one duct distribution; label 'Linear：線狀分布'. Dots/clumps are enhancement symbol not calcification; label '強化型態示意，非鈣化圖'. Bottom cards '常見 NME：成簇或異質強化', '動力學多變，不能單靠曲線排除', 'NME 並非 DCIS 專屬'. Footer '概念示意｜待醫師覆核'. No actual MRI, no percentages, no automatic grade, no treatment.
```

## 醫師覆核

- [ ] 文字及醫學內容
- [ ] 解剖與影像示意
- [ ] 是否需要此概念圖
