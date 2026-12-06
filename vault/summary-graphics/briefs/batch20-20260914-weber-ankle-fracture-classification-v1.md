---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-14
source_concept: weber-ankle-fracture-classification
source_sha256: f4be596f4a4af25727fa9854ffc1c75ef640b743c0a389b935776f968857e30b
generation_method: builtin-imagegen
---

# Weber：看腓骨骨折與聯合的高度

![[summary-graphics/images/batch20-20260914-weber-ankle-fracture-classification-v1.png]]

來源與考題：[[concepts/weber-ankle-fracture-classification]]
圖片管理：[[summary-graphics/assets/asset-4b522900663dec53]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

A／B／C 的骨折高度相對聯合標示正確，保留穩定度需合併其他損傷評估。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: **Tier 1** Malleolus Fracture. STATdx（Musculoskeletal, Dx），last updated 2026-01-28. Elsevier（實際查證 accessed 2026-07-03，28 references）：Weber（AO-Danis-Weber）依腓骨骨折於脛骨 plafond 之高度分型——A 下方(橫向, supination-adduction, 內踝完整時穩定)、B 平面(螺旋, SER, 最常見)、C 上方(常伴韌帶聯合傷; C1 pronation-abduction／C2 更高 PER)；Weber 不描述內/後踝、不預測韌帶傷；mortise view 優於 AP、孤立內/後踝骨折須疑 Maisonneuve、部分 LM/PM 僅側位可見；CT 用於後踝/三踝/骨折脫位/韌帶聯合。
[^2]: **Tier 1/2** *Weber classification of ankle fractures*. Radiopaedia.org（實際查證 accessed 2026-07-03）：依外踝骨折相對遠端脛腓骨韌帶聯合之高度分 A（infrasyndesmotic, supination-adduction, 內踝完整多穩定→護具負重 6 週）／B（trans-syndesmotic, SER）／C（suprasyndesmotic, PER）；有指導治療之角色。
[^3]: 官方 2020 詳解（題目所引）；原引 Emergency Radiology: The Requisites, 7th ed., Ch.4, pp.115-164——已由上述 [^1][^2] 一手來源查核取代並補強。

## 精確生成提示詞

```text
Use case scientific-educational. Generate ONE polished Traditional Chinese radiology summary infographic, landscape 16:9, white background navy title teal accent, spacious readable text. All images pedagogical schematics not patient scans. Title「Weber：看腓骨骨折與聯合的高度」. Three frontal ankle diagram sameposition fibula lateral tibia medial talusbottom. Mark syndesmosis horizontal shaded narrow band. A fracture BELOW band B AT band C ABOVE band. Labels「A 聯合下方」「B 聯合平面」「C 聯合上方」. Bottom「還要評估內側與韌帶損傷，不能只憑 A／B／C 判斷穩定度。」 Use ONLY the specified claims and labels, no invented findings thresholds therapy recommendations sources or logos. All Chinese Traditional. Footer exactly「教學示意圖｜待醫師覆核」. Ensure scientifically correct relationships and legible labels.
```
