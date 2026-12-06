---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-23
source_concept: breast-mri-morphology-features
source_sha256: effc3088cfdbab7b283ffdec2be63d809db5ba4c200cc86b0128cd47c84e53da
generation_method: builtin-imagegen
---

# 乳房 MRI 動力學：三種曲線

![[summary-graphics/images/batch40-20260923-breast-mri-morphology-features-v1.png]]

來源與考題：[[concepts/breast-mri-morphology-features]]
圖片管理：[[summary-graphics/assets/asset-60b20ab82df52145]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

Persistent 上升、plateau 高原與 washout 下降曲線可讀；無風險百分比或確診結論。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: 官方2020詳解；Ref: Breast Imaging: The Requisites 3rd edition Ch7（題目所引）——良性型態：輕微強化、邊緣清楚或輕度分葉、均質強化、無強化內部分隔、沿Cooper's韌帶排列、中央先強化；惡性型態：明亮強化、針狀極不規則邊緣、環狀強化、異質強化、線狀/線狀分支/節段狀強化、聚集叢集環狀強化。
[^2]: 官方2020詳解（題目所引DDx補充）——中央強化(central enhancement)為病灶內核心顯著強化，與高惡性度乳管癌相關。
[^3]: 官方2020詳解；Ref: Grainger & Allison's Diagnostic Radiology Essentials, 2nd ed., p.676-689; radiopaedia.org/articles/breast-mri-enhancement-curves（題目所引）——Type I漸進/持續型多良性(僅9%惡性)；Type II高原型具惡性疑慮；Type III廓清型washout最強烈提示惡性。
[^4]: **參考標準** American College of Radiology. *ACR BI-RADS Atlas 5th edition — Breast MRI lexicon*（BI-RADS 2013；使用者館藏 `0筆記\Radiology\3. Resources\論文s\Books\BI-RADS 2013.pdf`）——MRI 詞彙以 **mass（shape/margin/internal enhancement）** 與 **non-mass enhancement（distribution：focal/linear/segmental/regional；internal pattern：homogeneous/heterogeneous/clumped/clustered ring）** 加上 **kinetic curve（initial + delayed phase）** 描述病灶；佐證本卡良/惡性型態詞彙與 NME 惡性分布/內部型態之判讀依據。
[^5]: **Tier 1** Kuhl CK, Mielcareck P, Klaschik S, et al. *Dynamic breast MR imaging: are signal intensity time course data useful for differential diagnosis of enhancing lesions?* Radiology 1999;211(1):101-10（據 PubMed，DOI [10.1148/radiology.211.1.r99ap38101](https://doi.org/10.1148/radiology.211.1.r99ap38101)；實際查證 accessed 2026-07-04）——266 病灶（101 惡性/165 良性）之動態 MR 研究：**time-signal intensity 曲線分 type I（steady）、II（plateau）、III（washout）；乳癌之曲線分布 type I 8.9%/II 33.6%/III 57.4%，良性 type I 83.0%/II 11.5%/III 5.5%（p<.001）；曲線型態敏感度 91%、特異度 83%、準確度 86%，遠優於單看強化率（特異度 37%）；type III washout 為惡性之強指標且獨立於其他準則**。佐證本卡 kinetic curve 三型與其良惡性判別價值之原始實證。原「官方/Radiopaedia」弱來源已由本次 Radiology DOI Tier 1 查核升級。

## 精確生成提示詞

```text
Use case scientific-educational. ONE landscape 16:9 Traditional Chinese medical teaching infographic. White background navy titles teal accents, large readable labels with ample spacing. Title「乳房 MRI 動力學：三種曲線」. One plot with x時間 and y相對強化, no numericalticks. Three colored curves commoninitialrise then: persistentkeepsrising「Persistent 持續上升」, plateauflat「Plateau 高原」, washoutfalls「Washout 下降」. Bottom「曲線與良惡性有重疊；必須合看形態。」. STRICT: only specified claims. No invented anatomy, extra text, treatment algorithm or thresholds. All visuals labelled schematics, no simulated patient scans. Footer MUST exactly「教學示意圖｜待醫師覆核」visible with margin.
```

## 圖像修正提示詞

```text
本圖無額外編輯提示詞。
```
