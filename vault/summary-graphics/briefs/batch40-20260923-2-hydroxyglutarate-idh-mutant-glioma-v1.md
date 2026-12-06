---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-23
source_concept: 2-hydroxyglutarate-idh-mutant-glioma
source_sha256: 1605807617b215656831c2c84756710f28a89cedf4e92015694a5b13d230060f
generation_method: builtin-imagegen
---

# 2-HG：IDH 突變的代謝線索

![[summary-graphics/images/batch40-20260923-2-hydroxyglutarate-idh-mutant-glioma-v1.png]]

來源與考題：[[concepts/2-hydroxyglutarate-idh-mutant-glioma]]
圖片管理：[[summary-graphics/assets/asset-6d4c91e011ffcfd0]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

已移除不可靠的 2-HG 球棒化學結構，改成有標記的代謝物圖示；IDH → 2-HG → MRS 與訊號重疊限制可讀。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: *MR spectroscopy* 與 *2-hydroxyglutarate*. Radiopaedia.org（實際查證 accessed 2026-07-05）：MR spectroscopy 條目明列「2-hydroxyglutarate peak: resonates at 2.25 ppm」，並列於腦部 MRS 代謝物峰（NAA 2.0、Cr 3.0、Cho 3.2、lactate/lipids 1.3、myoinositol 3.5 ppm 等）之中；2-HG 為 IDH 突變之產物。
[^2]: **Tier 1** Brat D, Reuss D, et al.（WHO Classification of Tumours Editorial Board 5th ed.）；相關文獻見 *Astrocytoma, IDH-mutant*. Radiopaedia.org（rID 之引用清單，實際查證 accessed 2026-07-05）：IDH-mutant astrocytoma 為瀰漫性膠質瘤，突變型 IDH 產生 2-HG 可經 MRS 偵測；2021 WHO 將 astrocytoma IDH-mutant 分 grade 2–4；IDH-wild-type glioblastoma 不產生 2-HG。原題出處 Osborn's Brain 2nd ed. P.529。
[^3]: **Tier 1** Suh CH, Kim HS, et al. *False-Positive Measurement at 2-HG MR Spectroscopy in Patients With IDH Wild-Type Glioblastoma.* Radiology. 2019;291(3):752-762（DOI [10.1148/radiol.2019182200](https://doi.org/10.1148/radiol.2019182200)；PMID 30990380；摘要 accessed 2026-07-12）：IDH-wildtype GBM 之 2-HG 偽陽率約 21%，壞死 > 20% 時升至約 50%；建議體素取實質腫瘤、避開壞死以降低偽陽。
[^4]: **Tier 1** Iv M, Bisdas S. *Neuroimaging in the Era of the Evolving WHO Classification of Brain Tumors.* AJR Am J Roentgenol. 2021;217(1):3-15（DOI [10.2214/AJR.20.25246](https://doi.org/10.2214/AJR.20.25246)；摘要 accessed 2026-07-12）：分子資訊（含 IDH 狀態）已整合入 WHO 腦腫瘤分類。

## 精確生成提示詞

```text
Use case scientific-educational. ONE landscape 16:9 Traditional Chinese medical teaching infographic. White background navy titles teal accents, large readable labels with ample spacing. Title「2-HG：IDH 突變的代謝線索」. Three step molecular icons「突變型 IDH」→「2-HG 累積」→「MRS 偵測線索」. Small overlapping schematic peaks no numerical axes, label「訊號重疊可能干擾」. Bottom「MRS 是線索；避免把疑似峰直接當成分子診斷。」. STRICT: only specified claims. No invented anatomy, extra text, treatment algorithm or thresholds. All visuals labelled schematics, no simulated patient scans. Footer MUST exactly「教學示意圖｜待醫師覆核」visible with margin.
```

## 圖像修正提示詞

```text
Replace central ball-and-stick model ONLY with three plain teal circles labelled「2-HG」and a small label「代謝物示意，非分子結構」. Preserve all other text panels and footer. Do not draw atoms or chemical bonds.
```
