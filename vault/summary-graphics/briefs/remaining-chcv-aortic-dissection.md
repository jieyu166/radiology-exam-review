---
publish: false
subspecialty:
  - CV
source_concept: aortic-dissection
source_concepts:
  - aortic-dissection
source_sha256: 146124854091fcb6558c94601e2d084cd4f1e3bed6ad345368eee3501e6dba6d
status: image-generated-needs-physician-review
---

# Aortic dissection｜Stanford 分類

![[summary-graphics/images/remaining-chcv-aortic-dissection-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/aortic-dissection]]

## 範圍與圖中文字

- Type A：累及升主動脈[^1]
- Type B：未累及升主動脈[^1]
- 分類依受累範圍，不只看原發破口[^1]
- 弓部受累但升主動脈保留：傳統 Stanford 仍屬 B[^1]
- 另須描述分支灌流、破裂及其他併發症[^1]

## 來源查核

[^1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC9876736/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2022/2022-359]]

## 圖像讀回 QA

Type A 升主動脈段有剝離，Type B 升段保留；標註與圖例一致。不將傳統 Stanford 與新式 non-A non-B 命名混為一談，未納入過度簡化治療。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
Use case scientific-educational. White/navy/teal radiology infographic in Traditional Chinese, landscape. Title 'Aortic dissection｜Stanford 分類'. Subtitle large '先看升主動脈是否受累'. Two equal simple aortic arch schematic drawings in longitudinal view, main ascending arch descending with three arch branches, no heart or extra structures. LEFT 'Type A' highlight diseased flap in ASCENDING segment and continuing through arch/descending, label '累及升主動脈'. RIGHT 'Type B' highlight flap in DESCENDING segment only with normal ascending, label '未累及升主動脈'. Explicitly label ascending aorta with a fine leader line on EACH drawing. Small lower teaching panel '分類依受累範圍，不只看原發破口' and '弓部受累但升主動脈保留：傳統 Stanford 仍屬 B'. Small final caution '另須描述分支灌流、破裂及其他併發症'. Footer '概念示意圖｜內容待醫師覆核'. No treatment labels or percentages, no DeBakey classification, no diagnostic CT fake. Correct smooth aortic anatomy. Different color shading must be easy to see.
```
