---
publish: false
status: image-generated-needs-physician-review
source_concept: egpa-churg-strauss
source_sha256: 0a31cfb82f4c56565927358226176f851b0538d09e89141fcfd927556c1c32af
---

# EGPA 肺部概念

![[summary-graphics/images/remaining-rootch-egpa-churg-strauss-v1.png]]

> [!warning] 待醫師覆核
> 概念示意，非真實病例影像。

來源：[[concepts/egpa-churg-strauss]]

題目：原筆記未列固定題號，請由來源概念考題區檢視。

## 圖中文字與來源

- 氣喘、嗜酸性球增多與血管炎為核心脈絡。[^1]
- 周邊 GGO/實變可游走；影像不具特異性。[^1]
- ANCA 可陰性，陽性常見 MPO；另核對 https://pmc.ncbi.nlm.nih.gov/articles/PMC10193253/。[^1]

[^1]: 本輪 2026-09-09 核對 [EGPA 肺部概念 來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC7191307/)。

## 視覺 QA

初次/追蹤周邊斑片位置不同，為非真實 CT 分布示意。ANCA 陰性可能性保留，未將 PR3 當絕對排除條件；文字可讀。

## 完整 imagegen prompt

```text
Traditional Chinese medical infographic landscape16:9 white navy teal. Title「EGPA：肺部概念」 subtitle「嗜酸性肉芽腫性多血管炎」. Upper horizontal three icon cards exact「氣喘」「嗜酸性球增多」「血管炎」. Lower left TWO identical simple lung silhouettes side by side labelled「初次影像」「追蹤影像」with small orange irregular peripheral cloud opacities in different locations, arrowbetween representing changing distribution. Caption「周邊 GGO／實變，可呈游走性」. Right card「ANCA 可陰性；陽性時常見 MPO-ANCA」. Bottom amber「影像不具特異性：結合氣喘、嗜酸性球及全身表現」. Footer「分布示意，非真實 CT｜待醫師覆核」. Keep exact content only no prevalence no absolute PR3 exclusion no fake CT.
```

- [ ] 醫學內容
- [ ] 圖像解剖與示意
- [ ] 是否需要此圖