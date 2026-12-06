---
publish: false
source_concept: ccam
source_sha256: 5de7536832af6d3c43cb68b209a9e7b064f874d4daa266b472346c7fb5cf34d5
status: image-generated-needs-physician-review
---

# CPAM：先天性肺呼吸道畸形

![[summary-graphics/images/remaining-bph-ccam-v1.png]]

> [!warning] 待醫師覆核
> AI 概念示意，非真實病例影像。本輪僅建立本機審核稿。

來源概念：[[concepts/ccam]]

相關題目：[[2016-130]]

## 圖中文字與來源

- 產前以可辨識囊腔的大囊型與可呈高回音實質樣的微囊型作核心比較。[^1]
- 多為單側單肺葉；需評估縱隔移位、胎兒水腫及供血。[^1]
- 體循環供血提示 hybrid／sequestration；影像型態不等於完整病理分型。[^1]

[^1]: 原概念筆記既有引用；本輪於 2026-09-09 再核對 [CPAM：先天性肺呼吸道畸形 相關來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC11201397/)。來源支持核心示意，未追加原文以外數字。

## 視覺 QA

已視覺檢查：大囊與微囊對比清楚、文字完整，圖為概念示意；未加入來源原文複雜分類比例、CVR或治療門檻。肺葉位置為簡化示意，待醫師覆核。

## 完整 imagegen prompt

```text
Create a polished 16:9 Traditional Chinese medical summary infographic, white background navy title teal accents, generous whitespace, only flat educational diagrams not real ultrasound. Title 'CPAM：先天性肺呼吸道畸形'. Two equal panels titled 'Macrocystic 大囊型' and 'Microcystic 微囊型'. Each shows simplified lung silhouette with focal lesion confined to part of lung. Left lesion has several clearly resolved fluid cyst circles. Right lesion has dense tiny unresolved cyst dots, and a small magnification inset showing microscopic tiny cysts. Text left '產前超音波：可辨識囊腔'; right '產前超音波：可呈高回音實質樣'. Bottom three compact cards exactly '多為單側、單肺葉', '評估縱隔移位與胎兒水腫', '確認供血：體循環血管提示 hybrid／sequestration'. Bottom caution '影像型態不等於完整病理分型'. Footer '概念示意｜待醫師覆核'. Preserve Traditional Chinese exact wording. No numeric thresholds, no treatment, no fabricated scans, no Stocker labels, no extra medical statements.
```

## 醫師覆核

- [ ] 文字及醫學內容
- [ ] 解剖與影像示意
- [ ] 是否需要此概念圖
