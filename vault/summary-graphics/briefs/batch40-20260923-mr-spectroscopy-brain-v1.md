---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-23
source_concept: mr-spectroscopy-brain
source_sha256: 044004dc42e6a2c14a4a06dbfd780ed2cecb5bd41676c83dfba6ffc556d3b736
generation_method: builtin-imagegen
---

# 腦 MRS：NAA 與乳酸先分清

![[summary-graphics/images/batch40-20260923-mr-spectroscopy-brain-v1.png]]

來源與考題：[[concepts/mr-spectroscopy-brain]]
圖片管理：[[summary-graphics/assets/asset-012ef7ee909ea13b]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

約 2.02 ppm NAA 與約 1.3 ppm lactate doublet 可讀；移除不準確的數值座標，保留 TE 與訊號重疊限制。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: *Clinical Proton MR Spectroscopy in Central Nervous System Disorders.* Radiographics 2006;26 Suppl 1:S173-89（2018 交換考題詳解 p.228 引用；Tier 1 期刊；查證 accessed 2026-07-10）。Lactate 1.3 ppm doublet（J-coupling；短TE正立、intermediate TE 144ms倒轉區分lipid、long TE譜線乾淨故較易辨識，非僅long TE才有doublet）；NAA 2.02 ppm 為神經元標記；Canavan disease NAA增加；Choline為acetylcholine前驅物；meningioma 具特徵性 alanine peak（~1.47–1.5 ppm）且缺 NAA。
[^2]: *MR spectroscopy*. Radiopaedia.org rID 1630（DOI 10.53347/rID-1630；實際查證 accessed 2026-07-10）：Grossman & Yousem 名言「everything except Canavan has low NAA, high choline」；**non-glial tumors will have little, if any, NAA peak**（腦膜瘤為外軸/非神經膠質腫瘤，故無 NAA、可見 alanine）；MRS 可增加特異性、協助預測組織學分級。

## 精確生成提示詞

```text
Use case scientific-educational. ONE landscape 16:9 Traditional Chinese medical teaching infographic. White background navy titles teal accents, large readable labels with ample spacing. Title「腦 MRS：NAA 與乳酸先分清」. Two conceptual spectral cards. NAA singlepeak xlabel「約 2.02 ppm」 caption「神經元／軸突相關指標」. Lactate doublepeak xlabel「約 1.3 ppm」 caption「Doublet；相位受 TE 影響」. Bottom「譜峰需合看 TE、取樣位置與訊號重疊。」 Avoid cholineanddiagnoses.. STRICT: only specified claims. No invented anatomy, extra text, treatment algorithm or thresholds. All visuals labelled schematics, no simulated patient scans. Footer MUST exactly「教學示意圖｜待醫師覆核」visible with margin.
```

## 圖像修正提示詞

```text
Keep the two peaks and all text. Remove ALL numerical ticks and tick marks from both horizontal axes. Replace the axis label with「譜峰示意，非比例座標」. Preserve labels 約 2.02 ppm and 約 1.3 ppm and footer. This avoids inaccurate peak positioning on numbered axes.
```
