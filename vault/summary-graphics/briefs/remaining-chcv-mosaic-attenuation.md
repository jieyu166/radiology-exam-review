---
publish: false
subspecialty:
  - CH
source_concept: mosaic-attenuation
source_concepts:
  - mosaic-attenuation
  - air-trapping
source_sha256: 41c603d4d26d7044ddd62dfca4b162d04a3ebf59a7ba1b1699d6ad3c9116de5c
status: image-generated-needs-physician-review
---

# Mosaic attenuation｜先找異常的那一區

![[summary-graphics/images/remaining-chcv-mosaic-attenuation-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/mosaic-attenuation]]、[[concepts/air-trapping]]

## 範圍與圖中文字

- 小氣道病：低密度區氣體滯留，呼氣相區域對比更明顯[^1]
- 血管性：低密度區灌流減少，找慢性血栓、webs／bands[^1]
- 浸潤性：高密度GGO區為病灶，结合間隔增厚、實變[^1]
- 低密度區血管細，氣道病與血管病皆可見[^1]
- Mosaic為描述，須整合呼氣相、血管與臨床[^1]

## 來源查核

[^1]: https://pubs.rsna.org/doi/abs/10.1148/rg.2015140308 ; https://pubmed.ncbi.nlm.nih.gov/8523510/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2016/2016-202]]
- [[questions/2016/2016-204]]

## 圖像讀回 QA

明暗區及吸呼氣對照清楚，三機轉與非特異血管口徑警語保留。六角格是密度概念示意、非解剖小葉或校準血管量測。僅涵蓋air-trapping核心影像，未包含原筆記生理發生率。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
Use case scientific-educational. Landscape radiology DDx infographic with Traditional Chinese, white background navy teal. Title 'Mosaic attenuation｜先找異常的那一區'. Three clearly separated columns, each with simple flat grayscale hexagonal lung-lobule tile schematic, NO realistic CT. LEFT '小氣道病' show dark air-trapped tiles and pale normal tiles, below paired labeled '吸氣' and '呼氣' swatches: dark trapped tiles stay dark; normal tiles become brighter in expiration. Exact short text '低密度區氣體滯留' and '呼氣相：區域對比更明顯'. MIDDLE '血管性病因' show dark underperfused tiles with thinner small vessel strokes, text '低密度區灌流減少' and '找慢性血栓、webs／bands 等線索'. RIGHT '浸潤性病因' show brighter groundglass tiles with same vessel caliber across tiles, text '高密度 GGO 區才是病灶' and '結合間隔增厚、實變等徵象'. Bottom caution '低密度區血管細：氣道病與血管病皆可見' plus 'Mosaic 是描述；須整合呼氣相、血管與臨床'. Footer '概念示意圖｜內容待醫師覆核'. Minimal no extra percentages or absolute diagnosis rules. Tiles schematic not anatomy. Clear black-to-gray contrast and easy readable type.
```
