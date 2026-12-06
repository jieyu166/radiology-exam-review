---
publish: false
source_concept: breast-hamartoma
source_sha256: 24c3f95d914e1ba0438c4dc408ee085e59646e784c9e02ea2b1afdd57af5d848
status: image-generated-needs-physician-review
---

# 乳房錯構瘤 Breast hamartoma

![[summary-graphics/images/remaining-bph-breast-hamartoma-v1.png]]

> [!warning] 待醫師覆核
> AI 概念示意，非真實病例影像。本輪僅建立本機審核稿。

來源概念：[[concepts/breast-hamartoma]]

相關題目：[[2021-215]]

## 圖中文字與來源

- 典型乳攝呈界清、混合脂肪與纖維腺體密度，周圍薄假包膜。[^1]
- 典型外觀具診斷線索；非典型仍需評估。[^1]
- 含脂肪不代表所有病灶皆良性。[^1]

[^1]: 原概念筆記既有引用；本輪於 2026-09-09 再核對 [乳房錯構瘤 Breast hamartoma 相關來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC3522368/)。來源支持核心示意，未追加原文以外數字。

## 視覺 QA

已逐字檢視：標題、脂肪與纖維腺體圖例、假包膜及待覆核均可讀；示意非真實乳攝。

## 完整 imagegen prompt

```text
Use case: scientific-educational. Create one polished Traditional Chinese radiology teaching infographic, landscape 3:2, white background navy and teal, clear readable typography, large schematic illustration of an oval breast hamartoma with thin pseudocapsule and interspersed fat (yellow) and fibroglandular tissue (teal) in breast outline. Schematic only, not real mammogram. Title exactly '乳房錯構瘤 Breast hamartoma'. Main headline 'Breast within a breast'. Three concise cards with exact text: '乳攝：界清、混合脂肪與纖維腺體密度'; '薄假包膜 pseudocapsule'; '典型外觀具診斷線索；非典型仍需評估'. Legend '脂肪' '纖維腺體'. Bottom caution '含脂肪不代表所有病灶皆良性'. Footer exactly '概念示意圖｜待醫師覆核'. No other facts, no numerical thresholds, no fake clinical scan, no logo.
```

## 醫師覆核

- [ ] 文字及醫學內容
- [ ] 解剖與影像示意
- [ ] 是否需要此概念圖
