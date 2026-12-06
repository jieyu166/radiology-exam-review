---
publish: false
subspecialty:
  - CH
source_concept: pneumopericardium-signs
source_concepts:
  - pneumopericardium-signs
source_sha256: 3c1f04763f4c04601d9168bbe4ddbfeb5c0b2341de22a4c5713c253c04512b17
status: image-generated-needs-physician-review
---

# 心包氣與縱膈氣：看氣體邊界

![[summary-graphics/images/remaining-chcv-pneumopericardium-signs-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/pneumopericardium-signs]]

## 範圍與圖中文字

- 心包腔氣體包繞心緣，受心包反折限制。[^1]
- 縱膈氣可延伸到上縱膈與頸部。[^1]
- Continuous diaphragm 可見於兩者，不能獨立鑑別。[^1]

## 來源查核

[^1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC3236154/ ；https://pmc.ncbi.nlm.nih.gov/articles/PMC1767368/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2022/2022-280]]

## 圖像讀回 QA

已逐張視覺讀回，核心定位與限制清楚，內容待醫師覆核。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
繁體中文放射教學圖白底深藍青綠，標題「心包氣與縱膈氣：看氣體邊界」。兩欄純概念示意而非假胸片：左簡單心形外有封閉淡色氣體環，標「心包氣」「氣體沿心緣，受心包反折限制」；右簡單中央縱膈長條區向上頸部延伸不規則淡色氣泡，旁標「縱膈氣」「可延伸上縱膈／頸部」。不要畫精細血管或誤導氣體解剖，左氣體環不向頸部延伸。下方大文字「Continuous diaphragm sign 可見於兩者」「單一徵象無法區分：結合氣體分布與必要的 CT」。最底「合併血流動力學異常須警覺張力效應」。不給穿刺細節。頁腳「概念示意，非真實胸片｜內容待醫師覆核」。
```
