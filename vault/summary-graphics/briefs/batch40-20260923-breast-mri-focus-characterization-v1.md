---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-23
source_concept: breast-mri-focus-characterization
source_sha256: fb759356cee13b6c9a81cc59c6663e52907a6867bf7d163665734a2f33ebdddd
generation_method: builtin-imagegen
---

# 乳房 MRI 小焦點：重點是變化與背景

![[summary-graphics/images/batch40-20260923-breast-mri-focus-characterization-v1.png]]

來源與考題：[[concepts/breast-mri-focus-characterization]]
圖片管理：[[summary-graphics/assets/asset-5c72253e181eb8bf]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

小焦點合看前次、T2／動力學與臨床背景；T2 高訊號仍有惡性例外。所有影像為 AI 示意。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: *Focus (MR)* (Dx). STATdx, updated 04/25/19. Elsevier——focus＝**≤4 mm 孤立圓/卵圓點狀強化、太小無法定性、惡性率低於 mass/NME**；偏良性特徵組合＝**persistent kinetics、T2 hyperintensity、premenopausal、stability**；警訊（washout、停經後新現 solitary、與已知癌同側/同象限）→ BI-RADS 4（20-53% 惡性）；baseline/對側 solitary focus BI-RADS 3 約 1-2% 惡性；**無 US correlate 不可靠代表良性**。原「官方 2020 詳解／ACR BI-RADS Atlas 2013 p33」弱來源已由此一手來源查核佐證。

## 精確生成提示詞

```text
Use case scientific-educational. ONE landscape 16:9 Traditional Chinese medical teaching infographic. White background navy titles teal accents, large readable labels with ample spacing. Title「乳房 MRI 小焦點：重點是變化與背景」. Central tinyenhancingspot magnified with「Focus：太小，型態難以定性」. Threecards「對照前次」「合看 T2 與動力學」「納入臨床背景」. Bottom「T2 高訊號也有惡性例外；不能只看亮暗。」 No mmthresholdorBIRADScategory.. STRICT: only specified claims. No invented anatomy, extra text, treatment algorithm or thresholds. All visuals labelled schematics, no simulated patient scans. Footer MUST exactly「教學示意圖｜待醫師覆核」visible with margin.
```

## 圖像修正提示詞

```text
本圖無額外編輯提示詞。
```
