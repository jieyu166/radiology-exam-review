---
publish: false
subspecialty:
  - CH
source_concept: lam
source_concepts:
  - lam
  - plch
source_sha256: adc42ab65c264c5cd6bd0b649ce49b6dc5401feb9d9168f9a6d15dc34bab56dd
status: image-generated-needs-physician-review
---

# 囊性肺病：LAM vs PLCH

![[summary-graphics/images/remaining-chcv-lam-plch-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/lam]]、[[concepts/plch]]

## 範圍與圖中文字

- LAM：瀰漫分布，包含肋膈角；薄壁圓形囊腫[^1]
- LAM：女性為主，可伴腎 AML、乳糜胸[^1]
- PLCH：上中肺為主，肋膈角相對保留；結節＋不規則囊腫[^1]
- PLCH：成人多與吸菸相關[^1]
- 先看分布，再看囊壁與伴隨結節；兩者皆可氣胸[^1]

## 來源查核

[^1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC5474378/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC5442966/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2018/2018-041]]
- [[questions/2018/2018-042]]
- [[questions/2022/2022-262]]

## 圖像讀回 QA

兩組分布與囊形清楚，PLCH 下肺相對少、LAM 肋膈角受累；標註方向正確。LAM 圓囊大小有些變化，未寫絕對大小一致；未納入原筆記骨病變爭議。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
Use case scientific-educational. Radiology DDx infographic landscape white background navy headings teal accents, Traditional Chinese. Title '囊性肺病：LAM vs PLCH'. Two equal columns each with large coronal lung silhouette with cysts. LEFT 'LAM' show evenly scattered round thin-walled cysts throughout both lungs INCLUDING lung bases and both costophrenic angles. Text '瀰漫分布，包含肋膈角' ; '薄壁、圓形囊腫' ; '女性為主；可伴腎 AML、乳糜胸'. RIGHT 'PLCH' show upper and middle zone irregular bizarre cysts mixed with small nodules, leave basal costophrenic angles free. Text '上中肺為主，肋膈角相對保留' ; '結節＋不規則囊腫' ; '成人多與吸菸相關'. Small bottom strip '先看分布，再看囊壁與伴隨結節；兩者皆可氣胸'. Footer '概念示意圖｜內容待醫師覆核'. Schematic NOT real CT, no demographics ages percentages or bone involvement. Precisely point costophrenic angle callout arrows to bottom outer corners of both lung diagrams. Clean academic useful visual, no ornamental icons.
```
