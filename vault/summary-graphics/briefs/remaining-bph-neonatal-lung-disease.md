---
publish: false
source_concept: neonatal-lung-disease
source_sha256: adea67075a9c1cfe8d916958fdc3aab64c0d2782f08fb04b34d2e4cafc5adc10
status: image-generated-needs-physician-review
---

# 新生兒呼吸窘迫：三種常見影像型態

![[summary-graphics/images/remaining-bph-neonatal-lung-disease-v1.png]]

> [!warning] 待醫師覆核
> AI 概念示意，非真實病例影像。本輪僅建立本機審核稿。

來源概念：[[concepts/neonatal-lung-disease]]

相關題目：[[2017-335]]、[[2018-138]]

## 圖中文字與來源

- RDS/HMD早產兒，低肺容積與瀰漫細顆粒。[^1]
- TTN肺液清除延遲，間質紋理、葉間裂積液。[^1]
- MAS足月／過期產，過度充氣與斑片混濁；需結合臨床，徵象可重疊。[^1]

[^1]: 原概念筆記既有引用；本輪於 2026-09-09 再核對 [新生兒呼吸窘迫：三種常見影像型態 相關來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC7954172/)。來源支持核心示意，未追加原文以外數字。

## 視覺 QA

三欄肺容積差異清楚，未使用診斷必然語句；TTN積液為葉間裂概念表示，非患者X光。

## 完整 imagegen prompt

```text
Scientific educational comparison infographic landscape 3:2, white navy teal and gold. Traditional Chinese title '新生兒呼吸窘迫：三種常見影像型態'. Three equal columns with small flat lung pair diagrams, no radiographic texture or fake scans. LEFT 'RDS / HMD' small-volume lungs with diffuse fine dots and visible branching air bronchograms, labels '早產兒' '低肺容積＋瀰漫細顆粒'. CENTER 'TTN' normal-to-large lungs with perihilar fine linear markings and small fissural fluid streak, labels '肺液清除延遲' '間質紋理／葉間裂積液'. RIGHT 'MAS' hyperinflated lungs with irregular scattered patchy opacities and lucent areas, labels '足月／過期產' '過度充氣＋斑片混濁'. Bottom '肺容積＋分布＋臨床背景一起判讀；徵象可重疊'. Footer '概念示意圖｜待醫師覆核'. No precise timing, statistics, treatment, side labels, or added slogans.
```

## 醫師覆核

- [ ] 文字及醫學內容
- [ ] 解剖與影像示意
- [ ] 是否需要此概念圖

## 共用來源概念

- [[concepts/neonatal-chest-disease]]：[[2020-299]]、[[2021-211]]
