---
publish: false
status: image-generated-needs-physician-review
source_concept: pleural-metastases
source_sha256: 2e5d3a5b46764e53eea739516aa924294f4217f3550a2cc4451068a84e653eda
---

# 肋膜轉移

![[summary-graphics/images/remaining-rootch-pleural-metastases-v1.png]]

> [!warning] 待醫師覆核
> 概念示意，非真實病例影像。

來源：[[concepts/pleural-metastases]]

題目：[[2016-274]]、[[2021-132]]

## 圖中文字與來源

- 常見原發為肺癌與乳癌。[^1]
- 肋膜結節/增厚與積液為重要 CT 線索，但影像不單獨確診轉移。[^1]

[^1]: 本輪 2026-09-09 核對 [肋膜轉移 來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC9431864/)。

## 視覺 QA

結節在肋膜表面、積液位於肺外胸膜腔且在橫膈上；引線與待覆核標示清楚，未把任何積液直接稱惡性。

## 完整 imagegen prompt

```text
Traditional Chinese radiology infographic landscape16:9 white navy teal title「肋膜轉移 Pleural metastases」. Left simple coronal lung illustration within one hemithorax: pale blue lung, thin dark pleural outline surrounding it, small orange nodules along pleural surface including lateral and diaphragmatic border, blue fluid crescent inferiorly OUTSIDE lung INSIDE pleural cavity. Label「肋膜結節／增厚」「肋膜積液」. Right cards exact「常見原發：肺癌、乳癌」「CT：找結節狀肋膜病灶」「與 mesothelioma、感染等鑑別」. Bottom caution「影像提示惡性不等於確診轉移；須整合病史與取樣」 footer「位置概念示意｜待醫師覆核」. No percentages, no claim effusion always malignant, no fake CT no decorative slogans.
```

- [ ] 醫學內容
- [ ] 圖像解剖與示意
- [ ] 是否需要此圖