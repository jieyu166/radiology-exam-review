---
publish: false
subspecialty:
  - CH
source_concept: pulmonary-sequestration
source_concepts:
  - pulmonary-sequestration
source_sha256: f1cfdac07dff031579f3bd74212176cfbc1132edf94bba9ecbbbfa1d0579b0ee
status: image-generated-needs-physician-review
---

# Pulmonary sequestration｜肺隔離症

![[summary-graphics/images/remaining-chcv-pulmonary-sequestration-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/pulmonary-sequestration]]

## 範圍與圖中文字

- 體循環動脈供血＋無正常氣道相通[^1]
- ILS 與正常肺共用胸膜，多引流至肺靜脈[^1]
- ELS 獨立胸膜，多引流至體循環靜脈[^1]
- 分型以胸膜關係為核心；靜脈引流仍須逐例追蹤[^1]
- CTA：找供血動脈與引流路徑[^1]

## 來源查核

[^1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC5264173/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC4723995/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2018/2018-045]]
- [[questions/2021/2021-175]]

## 圖像讀回 QA

讀回發現初稿靜脈白色方向箭頭易誤導，已經 imagegen 局部編輯移除；選定圖僅保留標註線。胸膜共用／獨立與動脈來源對比可辨識；靜脈用『多』保留變異。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
Use case scientific-educational. Landscape radiology comparison infographic in Traditional Chinese white navy teal. Title 'Pulmonary sequestration｜肺隔離症'. Top emphasized shared criteria text: '異常肺組織：體循環動脈供血＋無正常氣道相通'. Two equal schematic panels of lower lung and descending aorta: LEFT 'Intralobar｜肺葉內型' show abnormal tissue INSIDE same visceral pleura outline as normal lung, explicit label '與正常肺共用臟層胸膜', a red artery from descending aorta supplying lesion, label '多引流至肺靜脈'. RIGHT 'Extralobar｜肺葉外型' show small separate mass outside lung with its OWN complete pleural envelope, explicit label '獨立臟層胸膜包覆', red feeding branch from aorta, label '多引流至體循環靜脈'. Both diagrams clearly label red trunk '主動脈' and feeding arrow '供血動脈'. Do not draw a normal airway connection into lesions. Bottom caution '分型以胸膜關係為核心；靜脈引流仍須逐例追蹤' and 'CTA：找供血動脈與引流路徑'. Footer '概念示意圖｜內容待醫師覆核'. Generous spacing accurate simple anatomy, no simulated real CT or extra claims.

Edit only vascular flow arrow in this educational infographic. In LEFT Intralobar panel, blue pulmonary vein has a WHITE outlined arrow currently pointing left toward lesion. Remove that white outlined flow arrow entirely and leave smooth blue venous tube. Keep ALL anatomy, title, Chinese text, label callout arrows, colors, sizes, positions and right panel unchanged. Do not add any arrows or text. This corrects a confusing direction cue. All black/blue leader arrows from text boxes should remain unchanged.
```
