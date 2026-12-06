---
publish: false
subspecialty:
  - CV
source_concept: left-ventricular-aneurysm-vs-pseudoaneurysm
source_concepts:
  - left-ventricular-aneurysm-vs-pseudoaneurysm
source_sha256: 2538cdf4a0958d86f14b846fa2aa1cc145408f1660971b88af3f564cf1ae5093
status: image-generated-needs-physician-review
---

# 左心室膨出：真性 vs 假性動脈瘤

![[summary-graphics/images/remaining-chcv-left-ventricular-aneurysm-vs-pseudoaneurysm-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/left-ventricular-aneurysm-vs-pseudoaneurysm]]

## 範圍與圖中文字

- 真性：寬頸較典型，心肌壁變薄但延續，常見於前壁／心尖[^1]
- 假性：窄頸較典型，心肌中斷，由心包／血栓包覆破裂，常見於下壁／後外側[^1]
- 頸部是線索；瘤壁有無心肌連續性更重要[^1]
- 假性破裂風險較高，需儘速專科評估[^1]

## 來源查核

[^1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC7666661/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC4666692/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2022/2022-290]]

## 圖像讀回 QA

瘤壁連續與中斷、寬窄頸差異清楚；初稿錯放量測箭頭，已編輯移除兩個雙向箭頭，保留文字標註。示意非精確剖面定位；不以頸比單獨定診。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
Use case scientific-educational. Landscape white navy teal radiology DDx infographic, clear Traditional Chinese. Title '左心室膨出：真性 vs 假性動脈瘤'. Two equal panels of simple isolated LEFT VENTRICULAR CHAMBER cross-section, do NOT draw complex whole heart. LEFT 'True aneurysm｜真性' show wide-neck outward bulge, continuous but thinned myocardial wall around bulge. Exact labels '寬頸較典型' ; '心肌壁變薄但延續' ; '常見於前壁／心尖'. RIGHT 'Pseudoaneurysm｜假性' show narrow-neck rupture gap in myocardium, sac outside LV bounded only by thin pericardial fibrous tissue with some mural clot. Clearly show myocardial ends stopping abruptly at neck. Exact labels '窄頸較典型' ; '心肌中斷，心包／血栓包覆破裂' ; '常見於下壁／後外側'. Bottom strong teaching line '頸部是線索；瘤壁有無心肌連續性更重要'. Small caution '假性破裂風險較高，需儘速專科評估'. Footer '概念示意圖｜內容待醫師覆核'. No numerical neck ratio cutoff, no rupture percentage, no treatment algorithm. Diagrams schematic, not clinical MRI. All labels must point accurately.

Edit:
Edit only the two double-headed measurement arrows in this image: remove the double-headed horizontal arrow inside the upper wall of the LEFT true aneurysm drawing; remove the tiny double-headed arrow in the RIGHT narrow neck. Keep both single-ended leader arrows from labels. Keep all artwork, Chinese and English text, labels, title, colors, and all other arrows exactly unchanged. Do not add measurement lines or new elements. This avoids implying an inaccurate neck measurement.
```
