---
publish: false
subspecialty:
  - CH
source_concept: ntm
source_concepts:
  - ntm
source_sha256: dc6af90c8b606f52ad75752dfc67f0738346611a3b7fb2475c8421848d7e7723
status: image-generated-needs-physician-review
---

# NTM 肺病：兩大影像型態

![[summary-graphics/images/remaining-chcv-ntm-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/ntm]]

## 範圍與圖中文字

- 纖維空洞型可以上肺空洞與纖維化表現，與 TB 重疊。[^1]
- 結節支氣管擴張型常累及右中葉及舌葉，伴小葉中心結節或 tree-in-bud。[^1]
- 診斷需臨床、影像與微生物整合；不能只靠單次培養或影像。[^1]

## 來源查核

[^1]: https://www.idsociety.org/practice-guideline/nontuberculous-mycobacterial-ntm-diseases/ ；https://doi.org/10.2214/AJR.07.2074；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目



## 圖像讀回 QA

已逐張視覺讀回：型態示意與診斷限制清楚，未裁切。原筆記抑制咳嗽致病與傳染性絕對化敘述未沿用。內容待醫師覆核。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
繁體中文教學圖白底深藍青綠，標題「NTM 肺病：兩大影像型態」。左右兩欄：左「纖維空洞型」用純平面雙肺圖在上肺畫空洞環和纖維線，字「上肺空洞／纖維化」「與 TB 可重疊」。右「結節支氣管擴張型」不用定位肺葉圖，改用放大之擴張支氣管和分枝小結節簡圖，字「常累及右中葉與舌葉」「支氣管擴張＋小葉中心結節／tree-in-bud」。底部三圓相連「臨床」「影像」「微生物」，大字「單次培養陽性或影像型態，均不能單獨確診」。不要族群刻板印象、抑制咳嗽致病說、治療、傳染性絕對化。頁腳「概念示意，非真實病例影像｜內容待醫師覆核」。
```
