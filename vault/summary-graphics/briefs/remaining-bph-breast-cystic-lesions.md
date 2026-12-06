---
publish: false
source_concept: breast-cystic-lesions
source_sha256: fbec52a14303ab473a1de16682e5ee560f7cb271816879c6db46ab76a1094ab0
status: image-generated-needs-physician-review
---

# 乳房囊性病灶：先看內部成分

![[summary-graphics/images/remaining-bph-breast-cystic-lesions-v1.png]]

> [!warning] 待醫師覆核
> AI 概念示意，非真實病例影像。本輪僅建立本機審核稿。

來源概念：[[concepts/breast-cystic-lesions]]

相關題目：[[2017-310]]、[[2018-151]]、[[2018-196]]

## 圖中文字與來源

- Simple cyst：薄壁、無回音、後方增強。[^1]
- Complicated cyst：內部碎屑／低位準回音，沒有明確實質結節。[^1]
- Complex cystic and solid mass：實質結節、厚壁或厚分隔，需進一步評估。[^1]

[^1]: 原概念筆記既有引用；本輪於 2026-09-09 再核對 [乳房囊性病灶：先看內部成分 相關來源](https://pubmed.ncbi.nlm.nih.gov/12668745/)。來源支持核心示意，未追加原文以外數字。

## 視覺 QA

三欄平面示意與術語清楚，刻意不使用原文可能需更新的BI-RADS歸類或精確百分比。

## 完整 imagegen prompt

```text
Scientific educational infographic, landscape white background navy teal, Traditional Chinese large font. Title '乳房囊性病灶：先看內部成分'. Three equal FLAT concept schematic panels, no realistic ultrasound texture. LEFT 'Simple cyst' shows anechoic black oval with smooth thin border and bright area behind it, labels '薄壁、無回音' '後方增強'. CENTER 'Complicated cyst' same thin-wall cyst but fine low-level dots/debris settling at bottom, labels '內部碎屑／低位準回音' '沒有明確實質結節'. RIGHT 'Complex cystic and solid mass' shows fluid black cavity with a clear red vascular solid mural nodule attached to wall and thickened septum, labels '實質結節／厚壁或厚分隔' '須進一步評估'. Bottom 'Complicated 不等於 complex cystic and solid；勿僅因含液體就判定良性'. Footer '概念示意圖｜待醫師覆核'. Do NOT add BI-RADS categories or cutoffs or percentages; do NOT add extra facts, logos, slogans.
```

## 醫師覆核

- [ ] 文字及醫學內容
- [ ] 解剖與影像示意
- [ ] 是否需要此概念圖
