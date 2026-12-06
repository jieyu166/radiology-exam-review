---
publish: false
subspecialty:
  - CH
source_concept: thymic-hyperplasia
source_concepts:
  - thymic-hyperplasia
  - thymoma
source_sha256: 59863f6add2d5dd66d3f70e763f90e9813485cf897824ca1b27125561c7a99e6
status: image-generated-needs-physician-review
---

# 胸腺增生 vs 胸腺瘤

![[summary-graphics/images/remaining-chcv-thymic-hyperplasia-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/thymic-hyperplasia]]、[[concepts/thymoma]]

## 範圍與圖中文字

- 增生：多為瀰漫平滑，保留胸腺形態；可於壓力恢復期反彈[^1]
- 微量脂肪使增生胸腺反相位可降訊號[^1]
- 胸腺瘤：局部實質腫塊，可分葉／囊變；通常無明顯反相位下降[^1]
- 留意胸膜種植、鄰近侵犯與重症肌無力[^1]
- 化學位移為輔助；年齡與脂肪含量影響判讀[^1]

## 來源查核

[^1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC8794420/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8762255/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2018/2018-383]]
- [[questions/2021/2021-177]]

## 圖像讀回 QA

初稿自加 CT 樣背景造成胸腺定位與大小易誤解，已編輯移除背景，改為單純器官形態及訊號示意。反相位增生訊號降低、腫瘤無明顯降低對比清楚；仍待醫師判斷適用性。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
Use case scientific-educational. Landscape white/navy/teal radiology DDx infographic Traditional Chinese. Title '胸腺增生 vs 胸腺瘤'. Two equal columns. LEFT 'Thymic hyperplasia｜胸腺增生' show smooth symmetric triangular thymus outline interspersed with small fat droplets, text '多為瀰漫、平滑，保留胸腺形態'. Below show two abstract rectangular signal swatches (not real MRI), 'In-phase' medium gray thymus silhouette and 'Opposed-phase' darker silhouette, text '微量脂肪：反相位可降訊號'. Small context '可見於壓力恢復期反彈'. RIGHT 'Thymoma｜胸腺瘤' show focal solid lobulated thymic mass, text '局部實質腫塊，可見分葉／囊變'. Below two equal-brightness schematic swatches labelled 'In-phase' and 'Opposed-phase', text '通常無明顯反相位訊號下降'. Small context '留意胸膜種植、鄰近侵犯與重症肌無力'. Bottom caution '化學位移是輔助線索；年齡與脂肪含量會影響判讀'. Footer '概念示意圖｜內容待醫師覆核'. No exact age ranges, no rigid diagnostic rule, no claim enhancement absent. Large readable text, no other added content.

Edit:
Edit only TOP ROW anatomical backgrounds of this image. Remove the grayscale axial chest/CT-like background behind each top thymus illustration: lungs, ribs, vertebra, aorta and trachea. Replace these backgrounds with plain white. Retain only the isolated pale pink triangular thymus with yellow fat dots on LEFT, and isolated lobulated thymic mass on RIGHT, at their same size and position. This is an organ morphology conceptual diagram, not an axial anatomical section. Preserve ALL text, lower in-phase/opposed-phase swatches, panels, typography, footer and colors unchanged. Do not add anything.
```
