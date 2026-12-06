---
publish: false
status: image-generated-needs-physician-review
source_concept: lymphoid-interstitial-pneumonia
source_sha256: 0b1e1bc2642da623583254471e96fb5b97ddbb738ba3e36b8ffd2ad3452cb9ce
---

# LIP：磨玻璃＋薄壁囊

![[summary-graphics/images/remaining-rootch-lymphoid-interstitial-pneumonia-v1.png]]

> [!warning] 待醫師覆核
> 概念示意，非真實病例影像。

來源：[[concepts/lymphoid-interstitial-pneumonia]]

題目：[[2018-263]]、[[2020-221]]、[[2021-218]]

## 圖中文字與來源

- 薄壁囊可伴 GGO、小葉中心結節。[^1]
- 結合免疫/自體免疫背景；囊不單獨確診 LIP，新生結節腫塊須另評估。[^1]

[^1]: 本輪 2026-09-09 核對 [LIP：磨玻璃＋薄壁囊 來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC7545736/)。

## 視覺 QA

初版過似合成 CT，已改為抽象平面示意，薄壁囊無蜂窩排列；保留非真實 CT 與待覆核標記。未將 AIDS 歷史排序或淋巴瘤轉化比例硬列圖上。

## 完整 imagegen prompt

```text
Traditional Chinese radiology teaching infographic landscape16:9 white navy teal title「LIP：磨玻璃＋薄壁囊」 subtitle「Lymphoid interstitial pneumonia」. Left large lung silhouette faint diffuse teal cloudy shading, scattered thin outlined hollow air cysts of different modest sizes, no honeycomb stacking. One magnified inset showing thin-walled hollow cyst within hazy parenchyma with small nearby vessel; label「薄壁囊」「GGO」. Right exact three cards「可伴小葉中心結節」「結合免疫／自體免疫背景」「囊性病灶本身不能確診 LIP」. Bottom「影像須整合臨床；新生結節或腫塊需另評估」 footer「分布概念示意，非真實 CT｜待醫師覆核」. Do not give HIV historical prevalence or lymphoma percentages. No other disease claims.
Edit:
Simplify this exact infographic. Replace all lung and inset photorealistic CT textures with clean flat vector teal haze and thin dark outlined hollow circles. Inset should look like a teaching cartoon: pale teal haze, one transparent/white circular thin-walled cyst and one simple nearby red vessel line, same labels. Remove all decorative slogans in four corners and outside panels. Preserve title, right three cards, bottom clinical caution and footer「分布概念示意，非真實 CT｜待醫師覆核」. Do not render synthetic CT texture.
```

- [ ] 醫學內容
- [ ] 圖像解剖與示意
- [ ] 是否需要此圖