---
publish: false
source_concept: pseudoangiomatous-stromal-hyperplasia
source_sha256: 302bd74b41d9a926a06c3b619aa8d2581b035f4112463644d98bf855a9b240d2
status: image-generated-needs-physician-review
---

# PASH：假血管瘤樣間質增生

![[summary-graphics/images/remaining-bph-pseudoangiomatous-stromal-hyperplasia-v1.png]]

> [!warning] 待醫師覆核
> AI 概念示意，非真實病例影像。本輪僅建立本機審核稿。

來源概念：[[concepts/pseudoangiomatous-stromal-hyperplasia]]

相關題目：[[2020-208]]

## 圖中文字與來源

- 良性間質增生形成假血管樣空裂隙。[^1]
- 可呈邊界清楚腫塊或不對稱，影像非特異並與纖維腺瘤等重疊。[^1]
- 需病理與影像一致性，不能忽略可疑影像。[^1]

[^1]: 原概念筆記既有引用；本輪於 2026-09-09 再核對 [PASH：假血管瘤樣間質增生 相關來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC9901424/)。來源支持核心示意，未追加原文以外數字。

## 視覺 QA

已視覺檢查：空裂隙中沒有血球，乳房腫塊與文字清楚，病理為示意而非真實組織切片。待醫師覆核。

## 完整 imagegen prompt

```text
Create clean white opaque 16:9 Traditional Chinese medical summary navy teal, title 'PASH：假血管瘤樣間質增生'. Left large breast oval mass schematic with label '可呈邊界清楚腫塊或不對稱'. Right large simplified histology schematic pink fibrous stroma with branching EMPTY slit spaces, no red blood cells; label '良性間質增生：假血管樣空裂隙'. Bottom three short cards exact '影像非特異', '可與纖維腺瘤等重疊', '確診依病理與影像一致性'. Bottom caution '可疑影像不可僅因 PASH 名稱而忽略'. Footer '概念示意｜待醫師覆核'. Do not draw real histology, no microscopy texture, no false blood vessels, no treatment, no extra words.
```

## 醫師覆核

- [ ] 文字及醫學內容
- [ ] 解剖與影像示意
- [ ] 是否需要此概念圖
