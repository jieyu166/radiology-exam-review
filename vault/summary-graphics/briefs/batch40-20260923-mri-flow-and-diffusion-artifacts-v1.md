---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-23
source_concept: mri-flow-and-diffusion-artifacts
source_sha256: bb22ceeac77ab6d111ad8cf6ba37704ac53b22ae0dac54c0c90ae237ebaa9c82
generation_method: builtin-imagegen
---

# DWI 假影：變形、動作與鬼影

![[summary-graphics/images/batch40-20260923-mri-flow-and-diffusion-artifacts-v1.png]]

來源與考題：[[concepts/mri-flow-and-diffusion-artifacts]]
圖片管理：[[summary-graphics/assets/asset-92187acee5fa11e7]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

渦電流幾何扭曲、動作模糊與 ghosting 重複影像均有區別。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: *J Magn Reson Imaging*. 2006 Sep;24(3):478-88（2018 交換考題詳解 p.61 引用；Tier 1）。Diffusion MRI 常見偽影含渦電流、動作偽影、鬼影。
[^2]: *Magnetic Resonance Imaging - E-Book: Physical and Biological Principles*, p.334（2018 交換考題詳解 p.62 引用；Tier 3 教科書）。Flow-related enhancement 受 TR 長短、flip angle 大小、slice thickness 厚薄共同影響。

## 精確生成提示詞

```text
Use case scientific-educational. ONE landscape 16:9 Traditional Chinese medical teaching infographic. White background navy titles teal accents, large readable labels with ample spacing. Title「DWI 假影：變形、動作與鬼影」. Three abstract gridpatches: sheared grid「渦電流：幾何扭曲」; blurred circle「動作：模糊或失配」; repeated ghost circles「Ghosting：重複影像」. Bottom「先確認影像品質，再解讀擴散異常。」. STRICT: only specified claims. No invented anatomy, extra text, treatment algorithm or thresholds. All visuals labelled schematics, no simulated patient scans. Footer MUST exactly「教學示意圖｜待醫師覆核」visible with margin.
```

## 圖像修正提示詞

```text
本圖無額外編輯提示詞。
```
