---
publish: false
subspecialty:
  - CH
source_concept: tree-in-bud
source_concepts:
  - tree-in-bud
source_sha256: f900d592456df639dbd8a33b3601ce7fbe4ec6494484b786f53a61a7177cb20a
status: image-generated-needs-physician-review
---

# Tree-in-bud｜樹芽徵

![[summary-graphics/images/remaining-chcv-tree-in-bud-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/tree-in-bud]]

## 範圍與圖中文字

- 小葉中心結節＋分支線狀影[^1]
- 常見小氣道感染／分泌物[^1]
- 看分布：結核、NTM、吸入等鑑別[^1]
- 同時找支氣管擴張、管壁增厚、空洞[^1]
- 不是結核專屬，少數可為血管性腫瘤微栓塞[^1]

## 來源查核

[^1]: https://pubmed.ncbi.nlm.nih.gov/15888626/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6082770/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目



## 圖像讀回 QA

分支與末端小結節、氣道內填充示意清晰；非結核專屬警語可辨識。比例為概念放大，不將粗大示意支氣管當實際HRCT尺度。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
Use case scientific-educational. Landscape 1536x1024 radiology infographic Traditional Chinese white navy teal. Title 'Tree-in-bud｜樹芽徵'. Large LEFT conceptual branch with terminal buds, cutaway bronchiole showing yellow mucus/pus filling the lumen. Label '小葉中心結節＋分支線狀影'. Three RIGHT cards with limited exact text: '常見：小氣道感染／分泌物' ; '看分布：結核、NTM、吸入等鑑別' ; '同時找：支氣管擴張、管壁增厚、空洞'. Bottom contrasting caution strip exact '不是結核專屬；少數可為血管性腫瘤微栓塞'. Footer exactly '概念示意圖｜內容待醫師覆核'. Do not draw fake CT, microscopy, bacteria species, patient images, numeric rates or additional paragraphs. Schematic must show branching luminal impaction with tiny rounded distal buds, not tree leaves. Strong educational clarity and readable spacing.
```
