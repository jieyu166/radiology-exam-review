---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-23
source_concept: breast-mri-enhancement-patterns
source_sha256: e798bcacb23f70109e63c96f05d35e90072a7aa0245c6b45bf24dce3268d1f54
generation_method: builtin-imagegen
---

# 乳房 MRI：看強化的形態

![[summary-graphics/images/batch40-20260923-breast-mri-enhancement-patterns-v1.png]]

來源與考題：[[concepts/breast-mri-enhancement-patterns]]
圖片管理：[[summary-graphics/assets/asset-79f5c35576684f44]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

暗色不強化內隔已修正為亮色腫塊中的暗隔，與周邊環狀／成簇 NME 分開；不以單型態確診。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: ACR BI-RADS Atlas, 5th ed（2013）Breast MRI section — 乳房 MRI 之 mass/non-mass enhancement lexicon（分佈、內部強化型態與良惡性關聯）之參考標準；併附下列 PubMed 驗證來源以強化出處。
[^2]: Benndorf M, Baltzer PAT, Kaiser WA. Assessing the degree of collinearity among the lesion features of the MRI BI-RADS lexicon. Eur J Radiol. 2010;80(3):e322-4. 據 PubMed，[DOI](https://doi.org/10.1016/j.ejrad.2010.11.030)（以 BI-RADS MRI lexicon 特徵分析 mass/non-mass 病灶之良惡性關聯）。
[^3]: Linda A, et al. Magnetic resonance imaging of radial sclerosing lesions (radial scars) of the breast. Eur J Radiol. 2012;81(11):3201-7. 據 PubMed，[DOI](https://doi.org/10.1016/j.ejrad.2012.01.038)（依 BI-RADS MRI lexicon 描述 mass/NME 之形態與動力學型態）。
[^4]: *Breast MRI*. Radiopaedia.org（實際查證 accessed 2026-07-06）：乳房 MRI 為偵測乳癌**敏感度最高（>90%）** 之方法；DCE-MRI 提供病灶形態與功能資訊；ACR 適應症含**高風險篩檢**（BRCA1/2、mantle radiotherapy >4 Gy、Li-Fraumeni、終生風險高族群）、疾病範圍評估、術後殘餘與新輔助化療反應評估。
[^5]: **Tier 1** Mann RM, Kuhl CK, Moy L. *Breast MRI: State of the Art*. Radiology 2019;292(3):520-536, DOI 10.1148/radiol.2019182947（實際查證 accessed 2026-07-06）：乳房 MRI 對高風險女性提高癌症偵測敏感度、但特異度較低、偽陽性率較高；MRI+乳房攝影之癌症偵測率高於（非低於）超音波+乳房攝影；MRI 為俯臥（prone）姿勢、需靜脈釓對比劑、成本較高。

## 精確生成提示詞

```text
Use case scientific-educational. ONE landscape 16:9 Traditional Chinese medical teaching infographic. White background navy titles teal accents, large readable labels with ample spacing. Title「乳房 MRI：看強化的形態」. Three schematic lesion circles「暗色不強化內隔」 circlewithdarkseptum,「周邊環狀強化」 brightcircumferentialrim,「成簇強化」 clusterbrightspots labelNME. Bottom「型態與動力學合併判讀；單一強化型態不能確診。」. STRICT: only specified claims. No invented anatomy, extra text, treatment algorithm or thresholds. All visuals labelled schematics, no simulated patient scans. Footer MUST exactly「教學示意圖｜待醫師覆核」visible with margin.
```

## 圖像修正提示詞

```text
Correct LEFT diagram only: draw a bright uniformly enhancing oval mass on black background, divided by several thin DARK non-enhancing septa. The lobules must be bright and septa dark, not dark cysts with bright walls. Use clean flat schematic shapes and add「訊號示意」under the three panels. Preserve middle rim and right clumped patterns, all text and footer.
```
