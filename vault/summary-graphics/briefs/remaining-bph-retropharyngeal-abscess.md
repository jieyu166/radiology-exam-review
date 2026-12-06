---
publish: false
source_concept: retropharyngeal-abscess
source_sha256: 4ceebad947785f34ce0cd52d1e0fe5f3134feecbcded583abf21c7c3e34a9e54
status: image-generated-needs-physician-review
---

# 咽後膿瘍

![[summary-graphics/images/remaining-bph-retropharyngeal-abscess-v1.png]]

> [!warning] 待醫師覆核
> AI 概念示意，非真實病例影像。本輪僅建立本機審核稿。

來源概念：[[concepts/retropharyngeal-abscess]]

相關題目：[[2018-346]]

## 圖中文字與來源

- 兒童可由化膿性淋巴腺炎演變；咽後積液可向前推移咽後壁。[^1]
- 對比 CT 評估積液、占位效應與延伸，注意氣道及縱膈併發症。[^1]
- 環狀強化不能單獨判定可引流膿瘍，須整合臨床（另核對 https://pmc.ncbi.nlm.nih.gov/articles/PMC7094485/）。[^1]

[^1]: 原概念筆記既有引用；本輪於 2026-09-09 再核對 [咽後膿瘍 相關來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC2999315/)。來源支持核心示意，未追加原文以外數字。

## 視覺 QA

已核對前後順序、積液位於咽壁後方與椎前軟組織前方、箭頭向前。避免原筆記環狀強化等同可引流的過度確定敘述；不以壁厚作單一判準。

## 完整 imagegen prompt

```text
Medical teaching infographic Traditional Chinese 16:9 white/navy/teal. Title「咽後膿瘍 Retropharyngeal abscess」. Clear abstract sagittal neck layered location diagram occupying left half. Left side is anterior labeled 前, right posterior labeled 後. From left to right: AIRWAY dark open lumen; thin pink posterior pharyngeal wall; yellow elongated fluid collection immediately behind wall; prevertebral soft tissue; tan stacked cervical vertebral bodies far right. Label「咽腔」「咽後積液」「椎前軟組織」unambiguous leader lines. Orange arrow points LEFT from collection illustrating anterior displacement of pharyngeal wall; collection remains outside airway. Do not draw detailed fascial layers or danger space. Right three large text cards exact: 「兒童：可由化膿性淋巴腺炎演變」「對比 CT：積液、占位效應與延伸範圍」「警訊：氣道受壓、向縱膈延伸」. Bottom wide caution exact 「環狀強化不能單獨判定可引流膿瘍；須整合臨床與其他影像徵象」. Footer「概念示意｜待醫師覆核」. No treatment dosing no extra numerical claims, no simulated clinical CT.
```

## 醫師覆核

- [ ] 文字及醫學內容
- [ ] 解剖與影像示意
- [ ] 是否需要此概念圖
