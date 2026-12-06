---
publish: false
subspecialty:
  - CH
source_concept: consolidation-vs-atelectasis
source_concepts:
  - consolidation-vs-atelectasis
source_sha256: 5a10e4da6161b16fcc5579fba1fcec8cd9c0de84530fe8a6f26524d31a866c05
status: image-generated-needs-physician-review
---

# 實變 vs 塌陷：看容積

![[summary-graphics/images/remaining-chcv-consolidation-vs-atelectasis-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/consolidation-vs-atelectasis]]

## 範圍與圖中文字

- 實變通常無明顯容積減少；塌陷有容積減少及結構移位。[^1]
- Air bronchogram 可見於兩者，實變與塌陷亦可並存。[^1]

## 來源查核

[^1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC10902601/ （2024 Fleischner glossary）；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2020/2020-239]]

## 圖像讀回 QA

已核對右側縮小輪廓与葉裂牽引方向；左側支氣管深灰、肺實質淺灰。是局部比例示意，不代表特定肺葉塌陷模式。待醫師覆核。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
繁體中文肺影像概念比較圖，白底深藍青綠，橫式大字。標題「實變 vs 塌陷：看容積」。左欄「Consolidation 肺實變」用一個完整肺葉簡化輪廓，內部淡灰不透光但大小保留，含深灰分枝含氣支氣管，文字「肺泡內空氣被物質取代」「通常無明顯容積減少」。右欄「Atelectasis 肺塌陷」用同樣肺葉原大小虛線輪廓，裡面縮小的深灰肺葉，葉裂被拉向縮小肺葉，文字「含氣量與容積減少」「葉裂移位、血管支氣管擠聚」。兩欄都明確是局部示意而非真實CT。底部「Air bronchogram 兩者皆可見；不能單靠此徵區分」「實變與塌陷可並存」。頁腳「概念示意｜內容待醫師覆核」。不要把所有實變容積必然正常，避免畫膨脹塌陷。
```
