---
publish: false
status: image-generated-needs-physician-review
source_concept: small-bowel-disease-distribution
source_sha256: a7c8b6f82c345ed031ddab68c10288fd04f11f72c861f65b56732af6be002a20
generation_method: builtin-imagegen
date: 2026-09-14
---

# 小腸疾病分布：位置先縮小鑑別

![[summary-graphics/images/remaining-20260914-small-bowel-disease-distribution-v1.png]]

來源概念：[[concepts/small-bowel-disease-distribution]]
圖片管理：[[summary-graphics/assets/asset-7b61a3c4d26ac41d]]

> [!warning] 待醫師覆核
> AI 教學示意，非真實病例影像；本機圖稿尚未發布。請確認文字與圖示均符合教學用途。

## 來源與查證範圍

依原概念筆記既有整理及引文 Herlinger & Ekberg, GI Radiology, 2nd ed., pp.746–758；Bhavsar et al., RadioGraphics 2013;33:135–153，DOI 10.1148/rg.331125097。本輪未重新取得全文；圖中文字保留原筆記的不確定性。

## 圖像讀回與限制

近遠端分組與皺襞增減文字可讀；保留 Giardia 與 Sprue 都可偏近端。Lymphoma 圖示以腫塊為主，並非精確展示動脈瘤樣擴張；Yersinia 與 Crohn 外形僅為示意，不作特異診斷依據。

## 相關題目

- [[questions/2018/2018-411]]

## 生成提示詞

```text
Use case: scientific-educational. Create a clean Traditional Chinese radiology teaching infographic, landscape 16:9, white background navy and teal headings with orange accents. Title「小腸疾病分布：位置先縮小鑑別」. Two equal columns, each uses a simple elongated schematic bowel tube NOT realistic radiograph. Left column heading「近端：十二指腸／空腸」 containing two separate clear cards:「Giardiasis」「環狀皺襞增厚」 and「Celiac disease／Sprue」「空腸皺襞減少，迴腸皺襞增多」. Draw small tube insets with thickened folds for Giardia; paired labeled jejunum and ileum insets with fewer and more folds for celiac, do not mix microscopic villi with macroscopic folds. Right column heading「遠端：迴腸」 with separate cards「Lymphoma」「可見腫塊或動脈瘤樣擴張」 and「Yersinia」「末端迴腸；可類似 Crohn／闌尾炎」 and smaller card「Crohn disease」「末端迴腸常受累，可跳躍分布」. Bottom caution exactly「Giardiasis 與 Sprue 都可偏近端；好發位置不能單獨確診。」 Footer「教學示意圖｜待醫師覆核」. Use large crisp text, simple accurately labeled visual comparisons, no invented CT scans, no treatment rules, no prevalence percentages, no exam answer letters, no additional text.
```
