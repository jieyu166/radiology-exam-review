---
publish: false
status: image-generated-needs-physician-review
source_concept: pulmonary-amyloidosis
source_sha256: 8885652f52e1ac83d5f8fd620e2f78e5482346ee88a5b7e03de6a2f79b413c5f
---

# 肺 amyloidosis 三種典型表現

![[summary-graphics/images/remaining-rootch-pulmonary-amyloidosis-v1.png]]

> [!warning] 待醫師覆核
> 概念示意，非真實病例影像。

來源：[[concepts/pulmonary-amyloidosis]]

題目：[[2017-152]]、[[2018-185]]

## 圖中文字與來源

- 結節型可鈣化；氣管支氣管型可累及後壁膜；瀰漫肺泡間隔型可呈網狀間隔增厚。[^1]
- 形態線索不等於確診，須病理與全身性評估。[^1]

[^1]: 本輪 2026-09-09 核對 [肺 amyloidosis 三種典型表現 來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC9488920/)。

## 視覺 QA

初版後壁膜未畫沉積與文字矛盾，已 imagegen 修正橘色沉積連續覆蓋後壁；三型限典型形態，未聲稱包括所有肺表現。

## 完整 imagegen prompt

```text
Traditional Chinese radiology infographic landscape16:9 white navy teal title「肺 amyloidosis：三種典型表現」. Three panels. 1「結節型」icon pale lung with few gray solid nodules and white calcific specks; exact「結節／腫塊，可鈣化」. 2「氣管支氣管型」simple airway cross-section, hollow lumen surrounded by uneven orange deposits all around including posterior flat membranous wall at bottom clearly labeled「後壁」; exact「氣道壁增厚，可累及後壁膜」. 3「瀰漫肺泡間隔型」abstract fine irregular network of thickened septal lines; exact「間隔增厚／網狀結節影」. Bottom caution「形態線索不等於確診；仍需病理與全身性評估」 footer「概念示意｜待醫師覆核」. No AL/ATTR ranking, no exclusive all cases classification, no prognosis percentages, no fake CT, no decorative slogans.
Edit:
Correct middle airway diagram ONLY: add thick irregular ORANGE amyloid deposits across the ENTIRE flat posterior membranous wall at the bottom, continuous with orange deposits on both lateral walls, so posterior wall is clearly INVOLVED rather than spared. Keep posterior wall label arrow to bottom involved segment. Do not alter other panels or text.
```

- [ ] 醫學內容
- [ ] 圖像解剖與示意
- [ ] 是否需要此圖