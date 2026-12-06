---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-24
source_concept: dbt-artifact
source_sha256: a01a6f0afab14884b2d78e42e89732dcfba1dc209b7045f9c27c46082a522e6e
generation_method: builtin-imagegen
---

# DBT 假影：高對比與重建限制

![[summary-graphics/images/batch40-20260924-dbt-artifact-v1.png]]

來源與考題：[[concepts/dbt-artifact]]
圖片管理：[[summary-graphics/assets/asset-9bda5c502770e19e]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

讀回確認 DBT ripple、truncation 與表淺解析度限制。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: Tirada N, et al. Digital Breast Tomosynthesis: Physics, Artifacts, and Quality Control Considerations. RadioGraphics. 2019;39(2):413-426. 據 PubMed，[DOI](https://doi.org/10.1148/rg.2019180046)（原文：「Motion artifacts are difficult to recognize because of inherent out-of-plane blurring」）。
[^2]: Sujlana PS, et al. Digital breast tomosynthesis: Image acquisition principles and artifacts. Clin Imaging. 2018;55:188-195. 據 PubMed，[DOI](https://doi.org/10.1016/j.clinimag.2018.07.013)（DBT 有限角度取樣造成之偽影物理與辨識）。

## 精確生成提示詞

```text
Create one professional Traditional Chinese radiology teaching Summary infographic, 16:9 landscape, opaque white background, navy headings and teal accents, large legible text, generous margins. Use clean conceptual illustrations, not fake patient scans. Do not add clinical claims, citations, invented source names, numerical thresholds or decorative molecular structures. Title exactly「DBT 假影：高對比與重建限制」. Content and visual specification: Three abstractpanels「高對比物：相鄰層漣漪」brightmetal dot withghosts across stackedlayers;「視野邊緣：截斷」rectanglecroppedshape;「表淺組織：解析度下降」surfaceedgeblur. Bottom「假影需跨切面核對，勿把重建殘影當病灶。」 Footer exactly「教學示意圖｜待醫師覆核」. All anatomy schematics must be simplified and accurate; prefer relationship diagrams to uncertain realistic anatomy.
```

## 圖像修正提示詞

```text
本圖無額外編輯提示詞。
```
