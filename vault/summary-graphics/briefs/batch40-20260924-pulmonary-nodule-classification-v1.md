---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-24
source_concept: pulmonary-nodule-classification
source_sha256: 12e975606e00ffccdfb768020e4e28f117f75c6fd29b5101d657bd1cf676fe33
generation_method: builtin-imagegen
---

# 肺結節：Solid 與 Subsolid

![[summary-graphics/images/batch40-20260924-pulmonary-nodule-classification-v1.png]]

來源與考題：[[concepts/pulmonary-nodule-classification]]
圖片管理：[[summary-graphics/assets/asset-3e917a6881be1907]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

讀回確認 solid／subsolid 及 pure GGN／part-solid 分類，未使用有疑義的大小等號。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: MacMahon H, et al. Guidelines for Management of Incidental Pulmonary Nodules Detected on CT Images: From the Fleischner Society 2017. Radiology. 2017;284(1):228-243（據 PubMed；[DOI](https://doi.org/10.1148/radiol.2017161659)）。結節/腫塊定義、subsolid（pure GGN + part-solid）分類、solid component 量測、追蹤門檻。

## 精確生成提示詞

```text
Create one professional Traditional Chinese radiology teaching Summary infographic, 16:9 landscape, opaque white background, navy headings and teal accents, large legible text, generous margins. Use clean conceptual illustrations, not fake patient scans. Do not add clinical claims, citations, invented source names, numerical thresholds or decorative molecular structures. Title exactly「肺結節：Solid 與 Subsolid」. Content and visual specification: Tree「肺結節」branches「Solid」「Subsolid」 secondbranches「Pure ground-glass」「Part-solid」. Three circles: solidopaqueobscures thinvessel; GGNtranslucentpreservesvessel; partsolidtranslucentregion+opaquecore. Bottom「Subsolid 包含純毛玻璃與部分實質。」No sizecutoffs orfollowup. Footer exactly「教學示意圖｜待醫師覆核」. All anatomy schematics must be simplified and accurate; prefer relationship diagrams to uncertain realistic anatomy.
```

## 圖像修正提示詞

```text
本圖無額外編輯提示詞。
```
