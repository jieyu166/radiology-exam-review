---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-14
source_concept: true-diverticulum
source_sha256: aa51a89182f90bf4932d8c7ebae23a41a41e8fe97db87de3a2f8119984d4bf5f
generation_method: builtin-imagegen
---

# 真憩室與假憩室：壁層不同

![[summary-graphics/images/batch20-20260914-true-diverticulum-v1.png]]

來源與考題：[[concepts/true-diverticulum]]
圖片管理：[[summary-graphics/assets/asset-d11e156e2621472f]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

已移除初稿層次標線端點錯誤；真憩室全層與假憩室肌層缺口的核心比較保留，頁尾待覆核標示已補回。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: **Tier 1** Zaheer A, Federle MP. *Meckel Diverticulum*（Gastrointestinal, Dx）. STATdx，last updated 2025-04-01. Elsevier（實際查證 accessed 2026-07-03，25 references）：Meckel 為**消化道最常見先天異常、true diverticulum（含所有層）**、卵黃管殘留、遠端迴腸腸繫膜對側緣、距迴盲瓣 50–60 cm；Rule of 2s；50% 含異位胃黏膜（出血者 90%）；兒童 <2 歲 GI 出血、成人憩室炎 20%/阻塞 40%；Tc-99m pertechnetate 敏 90%/特 97%；enteroclysis 最佳、inverted MD 20% 可為套疊 lead point；M:F 4:1、一生 4% 症狀、~5% 併腫瘤；無症狀不治療、有症狀手術。
[^2]: 官方 2019 詳解（題目所引）；原引 Gore RM, Levine MS. *Textbook of Gastrointestinal Radiology*. 4th ed.——true diverticulum 含腸壁全層、false/pseudo 僅黏膜黏膜下經肌層薄弱處疝出；Meckel 為小腸唯一常見真憩室，十二指腸/空腸/結腸憩室多為假憩室——已由 [^1] STATdx 一手來源查核並補強影像判讀與臨床。

## 精確生成提示詞

```text
Use case scientific-educational. Generate ONE polished Traditional Chinese radiology summary infographic, landscape 16:9, white background navy title teal accent, spacious readable text. All images pedagogical schematics not patient scans. Title「真憩室與假憩室：壁層不同」. Two bowelwall crosssection cutaway pouches. True all layers continuously extend around pouch labelled「真憩室：腸壁全層外突」「典型例：Meckel 憩室」. False mucosa/submucosa herniate through gap in muscularis with no muscularcoat around pouch labelled「假憩室：黏膜與黏膜下層疝出」「經肌層薄弱處」. Bottom「Meckel 典型位於遠端迴腸腸繫膜對側。」 Use ONLY the specified claims and labels, no invented findings thresholds therapy recommendations sources or logos. All Chinese Traditional. Footer exactly「教學示意圖｜待醫師覆核」. Ensure scientifically correct relationships and legible labels.
```
