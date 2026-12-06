---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-23
source_concept: cardiomyopathy-mri
source_sha256: 3c1aaf31f1c0a3daa800f4b347aff3e772428f3eda873158c07edeea55d63090
generation_method: builtin-imagegen
---

# 心肌病影像：擴大、肥厚與組織特徵

![[summary-graphics/images/batch40-20260923-cardiomyopathy-mri-v1.png]]

來源與考題：[[concepts/cardiomyopathy-mri]]
圖片管理：[[summary-graphics/assets/asset-100eae23cbbde143]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

DCM 擴腔與 HCM 肥厚示意分開；組織特徵用 LGE／T2* 補充，非病患影像。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: 心肌病 MRI（Radiopaedia *cardiomyopathy*／心臟 MR 教科書）：DCM 心室擴大室壁薄、HCM 室壁肥厚心室不擴大;**constrictive pericarditis 心包增厚 >4 mm,MRI 可與 restrictive CM 區分**;GRE T2* blooming＝鐵沉積。
[^2]: 官方2016詳解；Clinical Cardiac MRI, Springer-Verlag Berlin Heidelberg 2012, p.279-333（題目所引；輔助來源）——myocarditis典型LGE分布於subepicardial myocardium（分布可變，mid-interventricular與focal transmural亦可見）；LGE分布依病因分層：subendocardial/transmural＝梗塞、mid-wall＝HCM/右室壓力負荷/idiopathic DCM、epicardial/subepicardial＝sarcoidosis/myocarditis/Anderson-Fabry/Chagas。
[^3]: **Tier 1** Cummings KW, Bhalla S, Javidan-Nejad C, et al. *A pattern-based approach to assessment of delayed enhancement in nonischemic cardiomyopathy at MR imaging*. RadioGraphics 2009;29(1):89-103（據 PubMed，DOI [10.1148/rg.291085052](https://doi.org/10.1148/rg.291085052)；實際查證 accessed 2026-07-04）——**延遲增強 CMR 由缺血/存活擴展至非缺血性心肌病**；**梗塞＝subendocardial/transmural 循血管；非缺血＝不循血管**；**依 location（subendocardial/transmural/subepicardial/mesocardial）+ pattern（patchy/diffuse）分辨缺血 vs 非缺血並縮小 DDx**（mid-wall＝idiopathic DCM/HCM/RV 壓力、subepicardial＝myocarditis/sarcoid/Fabry/Chagas、global subendocardial＝amyloid）；結構化途徑有助早期偵測與治療。原「官方/教科書」弱來源已由本次 RadioGraphics DOI Tier 1 查核升級。

## 精確生成提示詞

```text
Use case scientific-educational. ONE landscape 16:9 Traditional Chinese medical teaching infographic. White background navy titles teal accents, large readable labels with ample spacing. Title「心肌病影像：擴大、肥厚與組織特徵」. Two schematic ventricularringcrosssections: largecavitythinnerwall「DCM：心室擴大」, smaller cavity thickerwall「HCM：心肌肥厚」. Third icon magnetic map「LGE／T2*：補充組織特徵」. Bottom「形態只是起點；需整合功能、組織訊號與臨床。」 No specific LGEpatterns.. STRICT: only specified claims. No invented anatomy, extra text, treatment algorithm or thresholds. All visuals labelled schematics, no simulated patient scans. Footer MUST exactly「教學示意圖｜待醫師覆核」visible with margin.
```

## 圖像修正提示詞

```text
本圖無額外編輯提示詞。
```
