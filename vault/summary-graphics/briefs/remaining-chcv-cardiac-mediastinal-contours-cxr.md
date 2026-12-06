---
publish: false
subspecialty:
  - CH
source_concept: cardiac-mediastinal-contours-cxr
source_concepts:
  - cardiac-mediastinal-contours-cxr
  - silhouette-sign
source_sha256: c87c6b8a954ba10b5abe45512b090a67aa669ce8870c3e665b88ec8a64945952
status: image-generated-needs-physician-review
---

# 胸片輪廓與定位

![[summary-graphics/images/remaining-chcv-cardiac-mediastinal-contours-cxr-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/cardiac-mediastinal-contours-cxr]]、[[concepts/silhouette-sign]]

## 範圍與圖中文字

- 右輪廓主要 SVC/RA，左由主動脈結、肺動脈幹、左心耳及左心室構成。[^1]
- 右心緣消失定位右中葉、左心緣舌葉、橫膈緣同側下葉，需整合其他所見。[^1]

## 來源查核

[^1]: https://www.ncbi.nlm.nih.gov/books/NBK355/ ；https://pubs.rsna.org/doi/full/10.1148/55.3.363 ；https://pubs.rsna.org/doi/full/10.1148/radiol.232558；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2020/2020-225]]
- [[questions/2021/2021-329]]
- [[questions/2022/2022-452]]

## 圖像讀回 QA

已逐張視覺讀回，核心定位與限制清楚，內容待醫師覆核。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
繁體中文教學圖白底深藍青綠，標題「胸片輪廓與 Silhouette 定位」。上半部兩垂直列表，不要畫任何心解剖或假X光：左側列表標「病人右側輪廓」由上而下「SVC 上腔靜脈」「RA 右心房」；右側列表標「病人左側輪廓」由上而下「主動脈結」「肺動脈幹」「左心耳」「左心室」。中段簡單抽象原理兩色方塊相鄰有清楚界面、同色方塊融合界面消失，字「相鄰病灶使正常介面不清」。下半部三列清楚對應表「右心緣消失 → 右中葉」「左心緣消失 → 舌葉」「橫膈緣消失 → 同側下葉」。底部提醒「定位線索需整合側位或橫斷影像與其他所見」。頁腳「概念示意，非真實胸片｜內容待醫師覆核」。
```
