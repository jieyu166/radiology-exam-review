---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-23
source_concept: synthetic-mammography
source_sha256: 59e7f428f68110353d1c208bdcbce8172fac8a18a55bc8d3aea47593d97517a9
generation_method: builtin-imagegen
---

# 合成 2D：由 DBT 資料產生

![[summary-graphics/images/batch40-20260923-synthetic-mammography-v1.png]]

來源與考題：[[concepts/synthetic-mammography]]
圖片管理：[[summary-graphics/assets/asset-a3cbf5134306a35f]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

同一 DBT 資料生成斷層與合成 2D；合成 2D 本身不另曝光，偽鈣化／模糊提醒。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: Chikarmane SA. Synthetic Mammography: Review of Benefits and Drawbacks in Clinical Use. J Breast Imaging. 2022;4(2):124-134. 據 PubMed，[DOI](https://doi.org/10.1093/jbi/wbac008)（SM 之優缺點、偽影與臨床效能回顧）。
[^2]: Svahn TM, Houssami N, Sechopoulos I, Mattsson S. Review of radiation dose estimates in digital breast tomosynthesis relative to those in two-view full-field digital mammography. Breast. 2015;24(2):93-9. 據 PubMed，[DOI](https://doi.org/10.1016/j.breast.2014.12.002)（以合成 2D 取代 FFDM 使乳房劑量約減半）。

## 精確生成提示詞

```text
Use case scientific-educational. ONE landscape 16:9 Traditional Chinese medical teaching infographic. White background navy titles teal accents, large readable labels with ample spacing. Title「合成 2D：由 DBT 資料產生」. Workflow source stack「DBT 資料」 branches to thinlayers「斷層影像」 and single overview「合成 2D」. Smallwarning「可能出現偽鈣化或模糊」. Bottom「合成 2D 本身不需另一次曝光；與 DBT 合併判讀。」. STRICT: only specified claims. No invented anatomy, extra text, treatment algorithm or thresholds. All visuals labelled schematics, no simulated patient scans. Footer MUST exactly「教學示意圖｜待醫師覆核」visible with margin.
```

## 圖像修正提示詞

```text
本圖無額外編輯提示詞。
```
