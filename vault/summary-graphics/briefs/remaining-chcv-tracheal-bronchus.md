---
publish: false
subspecialty:
  - CH
source_concept: tracheal-bronchus
source_concepts:
  - tracheal-bronchus
  - accessory-cardiac-bronchus
source_sha256: 3345a01d3e9c6ed5c265bc6c004c9c56d25667926b3d39456f2090a88cdda759
status: image-generated-needs-physician-review
---

# 先天性異常支氣管：看起源

![[summary-graphics/images/remaining-chcv-tracheal-bronchus-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/tracheal-bronchus]]、[[concepts/accessory-cardiac-bronchus]]

## 範圍與圖中文字

- 氣管支氣管常由隆突上方氣管壁分出，通向右上葉。[^1]
- 副心臟支氣管常由中間支氣管內側分出，可為盲端或連接肺組織。[^1]
- 異常分支起源是影像鑑別關鍵。[^1]

## 來源查核

[^1]: https://pubmed.ncbi.nlm.nih.gov/8210391/ ；https://pubmed.ncbi.nlm.nih.gov/27442525/ ；https://pubmed.ncbi.nlm.nih.gov/40229776/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2016/2016-140]]

## 圖像讀回 QA

原三維版本局部編輯兩次仍有管口陰影，棄用。改成平面實線重新生成。最終讀回：左側異常分支從隆突上方分出、不回接主支氣管；右側於上葉分支以下的中間支氣管內側分出，末端為實心圓點，明確封閉盲端。R 方位及標籤正確。簡化示意非臨床或醫師覆核。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
Create a clean flat 2D medical schematic infographic in Traditional Chinese, white background, navy and teal, large typography. TITLE: 先天性異常支氣管：看起源. Two panels, front view with patient right shown on viewer left. Use ONLY SOLID THICK LINES WITH ROUNDED ENDS for airways, no 3D tubes, no hollow openings, no shading, no radiology scans. LEFT: title 氣管支氣管 / Tracheal bronchus. A navy vertical trachea divides into right and left bronchial branches. One teal branch arises from the viewer-left wall of trachea ABOVE the carina and branches independently toward upper viewer-left. It must NEVER loop back into the normal lower bronchial tree. Three short text lines: 隆突上方氣管壁分出 / 常通向右上葉 / 氣道處置前應辨識. RIGHT: title 副心臟支氣管 / Accessory cardiac bronchus. Navy trachea bifurcates normally, patient right bronchus (viewer left) branches outward to upper lobe then continues down as bronchus intermedius. A short teal SOLID rounded line extends MEDIALLY (toward viewer right) from bronchus intermedius after upper lobe takeoff and ENDS as a solid filled round dot, representing a CLOSED BLIND END, absolutely no hole or ring. Leader labels only: 右上葉支氣管 / 中間支氣管 / 封閉盲端示意. Three short text lines: 常由中間支氣管內側分出 / 可為盲端或連接肺組織 / 可伴感染或咳血. Show R at viewer left of both diagrams. Bottom key: 鑑別重點：異常分支起源. Footer: 簡化解剖示意｜內容待醫師覆核. Do not add other labels, complexity, percentages, or diagrams.
```
