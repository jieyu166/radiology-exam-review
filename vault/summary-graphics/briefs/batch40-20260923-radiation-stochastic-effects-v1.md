---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-23
source_concept: radiation-stochastic-effects
source_sha256: 50aa7938e6aaa4fe0d041962e8b1c5227822b7a21d867b80bc8af3db5aceb1ce
generation_method: builtin-imagegen
---

# 機率效應：劑量影響發生機率

![[summary-graphics/images/batch40-20260923-radiation-stochastic-effects-v1.png]]

來源與考題：[[concepts/radiation-stochastic-effects]]
圖片管理：[[summary-graphics/assets/asset-e63ae019065adddd]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

同大小圓點示意機率增加；未將嚴重度隨劑量增加混同，無閾值風險模型明確。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: 輻射災害第一線應變人員手冊，page 65（2018 交換考題詳解 p.103 引用；Tier 2 官方手冊）。確定效應有劑量低限值、超過才發生；機率效應(致癌/遺傳)無劑量低限值、劑量越大越可能發生；急性曝露或年有效劑量達100 mSv時，每萬人約55人可能致癌、2人可能出現遺傳效應。**權威一手來源**：ICRP Publication 103（2007 Recommendations, icrp.org，accessed 2026-07-05）——全人口輻射總損害（detriment）名目風險係數約 5.7×10⁻²/Sv（其中致癌約 5.5×10⁻²/Sv、遺傳效應約 0.2×10⁻²/Sv），與本手冊「100 mSv 時致癌 55/10000、遺傳 2/10000」一致。

## 精確生成提示詞

```text
Use case scientific-educational. ONE landscape 16:9 Traditional Chinese medical teaching infographic. White background navy titles teal accents, large readable labels with ample spacing. Title「機率效應：劑量影響發生機率」. Two abstract groups of dots lowdosefewcolored higherdosemorecolored labelled「發生機率隨劑量增加」. Equal size colored dots, caption「不表示每次傷害的嚴重度隨劑量增加」. Bottom「輻射防護常採無閾值風險模型；不作個人風險預測。」 No numericrisk.. STRICT: only specified claims. No invented anatomy, extra text, treatment algorithm or thresholds. All visuals labelled schematics, no simulated patient scans. Footer MUST exactly「教學示意圖｜待醫師覆核」visible with margin.
```

## 圖像修正提示詞

```text
本圖無額外編輯提示詞。
```
