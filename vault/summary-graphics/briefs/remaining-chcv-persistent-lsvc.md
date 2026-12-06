---
publish: false
subspecialty:
  - CV
source_concept: persistent-lsvc
source_concepts:
  - persistent-lsvc
source_sha256: 425862c28555e2528a44edd1ca5eab9d05ea0941a8e7d271b9e3de0d362195ab
status: image-generated-needs-physician-review
---

# PLSVC：追到引流終點

![[summary-graphics/images/remaining-chcv-persistent-lsvc-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/persistent-lsvc]]

## 範圍與圖中文字

- 常經冠狀竇入右心房，少數可入左心房並產生右向左分流。[^1]
- 冠狀竇擴大是線索，術前及置管前需辨識。[^1]

## 來源查核

[^1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC7561662/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2016/2016-270]]

## 圖像讀回 QA

流程圖兩條路徑與箭頭正確，未混成同時存在。明標路徑示意非解剖比例。待醫師覆核。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
製作繁體中文放射科概念圖，白底青綠深藍，標題「永存左上腔靜脈 PLSVC」。用平面流程圖表示引流而非擬真解剖心臟。中央上方一條藍色垂直管標「左側縱膈下行靜脈」，向下藍箭頭接「PLSVC」，再分兩条互斥路徑：左邊粗青綠箭頭標「常見」，接框「冠狀竇 CS」再箭頭接「右心房 RA」；右邊細橘箭頭標「少數變異」，接框「左心房 LA」，下方「可能右→左分流」。左下小卡「冠狀竇擴大：追蹤靜脈來源」，右下小卡「置管／導線／心臟手術前應辨識」。底部大字「看見左側血管，更要追到引流終點」。頁腳「引流路徑示意，非解剖比例｜內容待醫師覆核」。不要畫血液回流相反箭頭，不寫所有患者雙側SVC或固定百分比，不加假CT。
```
