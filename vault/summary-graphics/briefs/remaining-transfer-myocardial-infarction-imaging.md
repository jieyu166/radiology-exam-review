---
publish: false
status: image-generated-needs-physician-review
source_concept: myocardial-infarction-imaging
source_concepts:
  - myocardial-infarction-imaging
source_sha256: 815ac667603b62958af92ff401c429a90b07459bd6b3b969966ba8b67148b0ca
---

# Myocardial Infarction Imaging (Acute vs Chronic)｜概念圖覆核

![[summary-graphics/images/remaining-transfer-myocardial-infarction-imaging-v1.png]]

來源：[[concepts/myocardial-infarction-imaging]]

> [!warning] 待醫師覆核
> 教學概念圖；原文未修改，未發布。

## 查證及範圍

原始 CMR 診斷研究比較 edema、MO、壁變薄；避免將 T2 一刀切為新舊梗塞絕對分界。

https://pubmed.ncbi.nlm.nih.gov/17149626/

## 圖面 QA

已讀回修正：慢性壁薄箭頭改徑向，次心內膜 LGE 直接接觸心室腔邊緣；急慢性均可 LGE，未作絕對新舊分類。

## Imagegen prompt

```text
Create a polished landscape scientific-educational radiology concept infographic. Pure WHITE background, navy title, teal/coral accents, clean flat medical diagrams, generous whitespace, large exact Traditional Chinese labels with English terminology. No extra prose beyond requested. No fake clinical scan. Footer exact: 教學概念圖｜待醫師覆核. Title 心肌梗塞：急性與慢性影像線索. Two equal schematic myocardial ring cross sections, do not mimic real MRI. Acute left ring normal thickness with small pale-blue edematous segment, label 急性：常見心肌水腫. Chronic right ring with thinner scar segment, label 慢性：可見壁變薄. Third wide bottom ring illustrating subendocardial band highlighted gold with text 缺血型 LGE：急、慢性皆可出現. Bottom banner 勿只靠 LGE 判定新舊；結合 T2、壁厚與病史. Small note 為典型線索，非絕對分界.
QA edit: Fix two anatomical teaching errors only: in lower circular myocardial cross section, yellow subendocardial LGE must directly TOUCH the inner cavity border, no intervening red/dark myocardium between yellow and cavity; preserve outer red myocardium. In top right chronic infarct circle draw focal RADIAL wall thinning: outer and inner contours approach one another in right-sided scar, and measure with short HORIZONTAL double arrow through scar from cavity edge to epicardial edge. Remove current vertical arrow measuring circumferential length. Keep text/layout.
```

## 相關題目

