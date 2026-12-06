---
publish: false
source_concept: breast-mri-kinetics
source_sha256: 6fa5db55b76841d352cf5ecac8188f62bb2de399aaaedec69c2ae26e64f73621
status: image-generated-needs-physician-review
---

# 乳房MRI：延遲期動態曲線

![[summary-graphics/images/remaining-bph-breast-mri-kinetics-v1.png]]

> [!warning] 待醫師覆核
> AI 概念示意，非真實病例影像。本輪僅建立本機審核稿。

來源概念：[[concepts/breast-mri-kinetics]]

相關題目：[[2016-287]]、[[2018-010]]、[[2021-010]]、[[2021-011]]

## 圖中文字與來源

- Persistent持續上升、plateau平台、washout下降。[^1]
- 曲線型態有良惡性重疊，形態與完整影像評估優先。[^1]

[^1]: 原概念筆記既有引用；本輪於 2026-09-09 再核對 [乳房MRI：延遲期動態曲線 相關來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC4115717/)。來源支持核心示意，未追加原文以外數字。

## 視覺 QA

三條曲線走向與文字相符；無數字切點或把washout直接等同惡性的描述。

## 完整 imagegen prompt

```text
Scientific educational radiology concept infographic, landscape 3:2 white navy teal and muted coral. Title '乳房 MRI：延遲期動態曲線'. Large line graph, horizontal axis '時間', vertical axis '相對強化'. Three smooth curves share initial rise then separate in later phase: teal continuously rises labeled 'Persistent 持續上升'; gold stays flat labeled 'Plateau 平台'; coral slopes downward labeled 'Washout 下降'. No numerical ticks, no percentages. Under graph two cards exactly '曲線型態有良惡性重疊' and '形態與完整影像評估優先'. Footer '概念示意圖｜待醫師覆核'. No red curve equated to proven cancer, no photographs, no extra slogans or claims.
```

## 醫師覆核

- [ ] 文字及醫學內容
- [ ] 解剖與影像示意
- [ ] 是否需要此概念圖
