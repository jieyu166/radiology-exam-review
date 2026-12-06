---
publish: false
source_concept: breast-mastitis-abscess
source_sha256: 44e4cf74fd962e36554ec146d568626598ebd054382b7f29fbb73e264d504ec2
status: image-generated-needs-physician-review
---

# 乳腺炎與乳房膿瘍

![[summary-graphics/images/remaining-bph-breast-mastitis-abscess-v1.png]]

> [!warning] 待醫師覆核
> AI 概念示意，非真實病例影像。本輪僅建立本機審核稿。

來源概念：[[concepts/breast-mastitis-abscess]]

相關題目：[[2017-174]]

## 圖中文字與來源

- 乳腺炎可見皮膚增厚與間質水腫；膿瘍有複雜積液與碎屑。[^1]
- 膿瘍可周邊充血，液體中心無血流。[^1]
- US確認積液及範圍；臨床不典型或未改善須重新排除惡性。[^1]

[^1]: 原概念筆記既有引用；本輪於 2026-09-09 再核對 [乳腺炎與乳房膿瘍 相關來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC3781252/)。來源支持核心示意，未追加原文以外數字。

## 視覺 QA

已視覺檢查左側無局限膿腔、右側碎屑位於液體中且血管在周邊，文字完整。待醫師覆核。

## 完整 imagegen prompt

```text
Create clean white opaque 16:9 Traditional Chinese radiology teaching infographic navy teal. Title '乳腺炎與乳房膿瘍'. Two panels of simple cross-sectional breast tissue diagram with skin at top. LEFT '乳腺炎' shows thickened skin and diffuse interstitial edema with increased red vessel symbols but NO focal cavity; labels '皮膚增厚、間質水腫'. RIGHT '膿瘍' shows thick-walled dark fluid cavity with scattered pale debris and peripheral red/blue Doppler symbols OUTSIDE cavity only, absolutely no central blood-flow symbols; labels '複雜積液、內部碎屑', '周邊充血，液體中心無血流'. Bottom cards 'US：確認有無積液與評估範圍' and '臨床不典型或未改善：重新排除惡性'. Footer '概念示意｜待醫師覆核'. Not fake ultrasound image, no automatic biopsy or antibiotic instructions, no percentages, no additional slogans.
```

## 醫師覆核

- [ ] 文字及醫學內容
- [ ] 解剖與影像示意
- [ ] 是否需要此概念圖
