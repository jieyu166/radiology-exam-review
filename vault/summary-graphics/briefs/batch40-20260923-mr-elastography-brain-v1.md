---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-23
source_concept: mr-elastography-brain
source_sha256: 3592651421e55f330ce74dc17fc54e06245ebb47d38e5395cb10eb709bf91758
generation_method: builtin-imagegen
---

# 腦 MRE：從剪切波估計硬度

![[summary-graphics/images/batch40-20260923-mr-elastography-brain-v1.png]]

來源與考題：[[concepts/mr-elastography-brain]]
圖片管理：[[summary-graphics/assets/asset-9c72facf3389b118]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

機械振動 → MRI 編碼剪切波 → 硬度圖；CSF、部分容積及邊緣效應提醒可讀。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: Fattahi N, et al. MR Elastography Demonstrates Increased Brain Stiffness in Normal Pressure Hydrocephalus. AJNR Am J Neuroradiol. 2015;37(3):462-7. 據 PubMed，[DOI](https://doi.org/10.3174/ajnr.A4560)（非侵入性 MRE；NPH 於 cerebrum、occipital/parietal/temporal lobe 硬度顯著增加）。
[^2]: Wymer DT, et al. Phase-Contrast MRI: Physics, Techniques, and Clinical Applications. RadioGraphics. 2020;40(1):122-140. 據 PubMed，[DOI](https://doi.org/10.1148/rg.2020190039)（MRE 屬 phase-contrast MRI：shear wave 波速正比於 shear modulus／硬度之原理）。

## 精確生成提示詞

```text
Use case scientific-educational. ONE landscape 16:9 Traditional Chinese medical teaching infographic. White background navy titles teal accents, large readable labels with ample spacing. Title「腦 MRE：從剪切波估計硬度」. Three visual steps「機械振動」 wavegenerator icon →「MRI 編碼剪切波」 wavybrainoutline →「重建硬度圖」 abstractcolor mapwithlabel示意. Bottom「邊緣效應、部分容積與 CSF 都會影響估計。」 No linearrelationshipequationdiagnosis.. STRICT: only specified claims. No invented anatomy, extra text, treatment algorithm or thresholds. All visuals labelled schematics, no simulated patient scans. Footer MUST exactly「教學示意圖｜待醫師覆核」visible with margin.
```

## 圖像修正提示詞

```text
本圖無額外編輯提示詞。
```
