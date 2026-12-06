---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-23
source_concept: cardiac-ct-artifacts
source_sha256: 9e0c5d1dda5c87d8a234a7a40b6088bbebe8f11bbd0cf2d250cec72570982e6e
generation_method: builtin-imagegen
---

# 心臟 CT 假影：三種不同成因

![[summary-graphics/images/batch40-20260923-cardiac-ct-artifacts-v1.png]]

來源與考題：[[concepts/cardiac-ct-artifacts]]
圖片管理：[[summary-graphics/assets/asset-34596fd2c28423fb]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

Beam hardening、noise、slab 間差異分開展示，未將假影當成病灶。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: 官方 2017 詳解；RadioGraphics 2016;36:2064-2083：beam-hardening 用高 kVp/濾片/虛擬單能量;noise 用 iterative reconstruction;slab/banding 因掃描期間對比變化。
[^2]: *Artifacts at Cardiac CT: Physics and Solutions.* RadioGraphics 2016;36:page 2066（2018 交換考題詳解 p.72 引用；Tier 1）。Beam hardening、metal/streak artifact、quantum mottle 皆可由增加 tube potential 改善；slab/banding 成因為掃描期間對比劑強化變化，改善靠增加每心週期 z 覆蓋範圍/減少心週期數/維持均勻對比強化，與 tube potential 無關。
[^3]: 官方2020詳解；Ref: Bushberg JT et al., The Essential Physics of Medical Imaging, 3rd Ed., 2011, p.367-368（題目所引）；RadioGraphics 2004——後顱窩岩骨間黑色帶狀假影為beam hardening artifact，可用calibration correction + iterative beam hardening correction降低。

## 精確生成提示詞

```text
Use case scientific-educational. ONE landscape 16:9 Traditional Chinese medical teaching infographic. White background navy titles teal accents, large readable labels with ample spacing. Title「心臟 CT 假影：三種不同成因」. Three conceptual square scan patches notpatients.「Beam hardening」 densewhiteobjects darkbandbetween;「Noise」 granularpatch;「Slab／banding」 steps in gray between stackedslabs. Below each「高密度物旁暗帶」「光子不足的雜訊」「分段間強化差異」. Bottom「先辨假影型態，再檢查取像條件。」. STRICT: only specified claims. No invented anatomy, extra text, treatment algorithm or thresholds. All visuals labelled schematics, no simulated patient scans. Footer MUST exactly「教學示意圖｜待醫師覆核」visible with margin.
```

## 圖像修正提示詞

```text
本圖無額外編輯提示詞。
```
