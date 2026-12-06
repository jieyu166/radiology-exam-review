---
publish: false
status: image-generated-needs-physician-review
source_concept: pulmonary-vein-anatomy
source_concepts:
  - pulmonary-vein-anatomy
source_sha256: 664b36818a5c4976d2e376fd30be003244af8680bbe7980afc7c92623e5e81d1
---

# Normal Pulmonary Vein Anatomy｜概念圖覆核

![[summary-graphics/images/remaining-transfer-pulmonary-vein-anatomy-v2.png]]

來源：[[concepts/pulmonary-vein-anatomy]]

> [!warning] 待醫師覆核
> 教學概念圖；原文未修改，未發布。

## 查證及範圍

102 病人 CT 原始研究支持典型四 PV、左 common PV、右 accessory PV；不把條數變異等同異常引流。

https://pubmed.ncbi.nlm.nih.gov/29151328/

## 圖面 QA

已讀回典型 4 開口、左共同幹 3 開口；右副肺靜脈改節點圖明確 3 右＋2 左＝5 開口，全部血管紅色。

## Imagegen prompt

```text
Create a polished landscape scientific-educational radiology concept infographic. Pure WHITE background, navy title, teal/coral accents, clean flat medical diagrams, generous whitespace, large exact Traditional Chinese labels with English terminology. No extra prose beyond requested. No fake clinical scan. Footer exact: 教學概念圖｜待醫師覆核. Title 肺靜脈開口：正常變異要數清楚. Three small diagrams of a simple LA circle with inlet branches: 典型：左右各二 labelled RSPV/RIPV on leftsideofpage and LSPV/LIPV onright; 左側共同幹 show two left PV join ONE trunk before LA, righttwo stayseparate; 右側副肺靜脈 showTHREEright openingsandtwoleft. Every vein terminates inLA, no otherchamber. Clearly label 患者右側 on left page, 患者左側 on right. Banner 條數與開口可變；重點是逐支追蹤引流. No percentages ordiameters.
QA edit: Correct RIGHTMOST panel: must show THREE separate pulmonary veins entering patient's right side of LA (viewer LEFT): top RSPV, middle MRPV, bottom RIPV. Currently only TWO tubes despite THREE labels. Add third distinct MIDDLE vein/tube with independent LA opening, point MRPV label there. This panel must have FIVE total inlets: 3 viewer left plus 2 viewer right. All pulmonary veins carry oxygenated blood: recolor ALL veins across ALL panels red/pink, no blue right veins. Preserve center left-common-trunk shared inlet (3total LA inlets) and leftpanel 4inlets.
QA edit: Redesign ONLY rightmost accessory-vein PANEL as a SIMPLE NODE DIAGRAM, abandoning the failed anatomical tubular LA silhouette. Central pink rectangle 'LA 左心房'. THREE separate red rectangular nodes vertically stacked to its LEFT: 'RSPV', 'MRPV', 'RIPV', each ONE horizontal arrow pointing right into central LA. TWO red nodes to its RIGHT: 'LSPV', 'LIPV', each ONE horizontal arrow pointing left into central LA. Exactly FIVE input arrows and FIVE labeled PV nodes. No vessel tubes in this panel. Preserve first and second panels and title/footer unchanged. Add under rightpanel small '5 個開口示意'.
```

## 相關題目

- [[questions/2021/2021-029]]
- [[questions/2021/2021-158]]

## QA 修正版 v2

主 agent 指出第一欄 LIPV 下方中文誤標右下。兩次單字更正仍生成錯字，改用英文標示；已讀回 v2 只有 LIPV／Left Inferior Pulmonary Vein，錯誤中文已移除，其他位置與五開口節點保留。v1 留存。

保留前版：[[summary-graphics/images/remaining-transfer-pulmonary-vein-anatomy-v1.png]]

```text
Create a polished landscape scientific-educational radiology concept infographic. Pure WHITE background, navy title, teal/coral accents, clean flat medical diagrams, generous whitespace, large exact Traditional Chinese labels with English terminology. No extra prose beyond requested. No fake clinical scan. Footer exact: 教學概念圖｜待醫師覆核. Title 肺靜脈開口：正常變異要數清楚. Three small diagrams of a simple LA circle with inlet branches: 典型：左右各二 labelled RSPV/RIPV on leftsideofpage and LSPV/LIPV onright; 左側共同幹 show two left PV join ONE trunk before LA, righttwo stayseparate; 右側副肺靜脈 showTHREEright openingsandtwoleft. Every vein terminates inLA, no otherchamber. Clearly label 患者右側 on left page, 患者左側 on right. Banner 條數與開口可變；重點是逐支追蹤引流. No percentages ordiameters.
QA edit: Correct RIGHTMOST panel: must show THREE separate pulmonary veins entering patient's right side of LA (viewer LEFT): top RSPV, middle MRPV, bottom RIPV. Currently only TWO tubes despite THREE labels. Add third distinct MIDDLE vein/tube with independent LA opening, point MRPV label there. This panel must have FIVE total inlets: 3 viewer left plus 2 viewer right. All pulmonary veins carry oxygenated blood: recolor ALL veins across ALL panels red/pink, no blue right veins. Preserve center left-common-trunk shared inlet (3total LA inlets) and leftpanel 4inlets.
QA edit: Redesign ONLY rightmost accessory-vein PANEL as a SIMPLE NODE DIAGRAM, abandoning the failed anatomical tubular LA silhouette. Central pink rectangle 'LA 左心房'. THREE separate red rectangular nodes vertically stacked to its LEFT: 'RSPV', 'MRPV', 'RIPV', each ONE horizontal arrow pointing right into central LA. TWO red nodes to its RIGHT: 'LSPV', 'LIPV', each ONE horizontal arrow pointing left into central LA. Exactly FIVE input arrows and FIVE labeled PV nodes. No vessel tubes in this panel. Preserve first and second panels and title/footer unchanged. Add under rightpanel small '5 個開口示意'.
QA edit v2: Edit ONLY one Chinese character in LEFTMOST panel, below LIPV label at approximately x30%,y62%: it currently incorrectly reads 右下肺靜脈. Change EXACTLY to 左下肺靜脈 (Left inferior pulmonary vein). Keep its LIPV abbreviation and English Left Inferior Pulmonary Vein unchanged. All other labels, geometry, colors and layout must remain identical, especially RIPV correctly retains 右下肺靜脈. Do not change anything else.
QA edit: Correction essential: in the FIRST/LEFTMOST card, BOTTOM RIGHT label under LIPV still incorrectly says 右下肺靜脈. ERASE that entire Chinese line then write this new label clearly: 左下肺靜脈. First character must be 左 (left), with 工 inside, NOT 右 (right) with 口 inside. Larger font allowed for this one label. Exact three line block: LIPV / 左下肺靜脈 / Left Inferior Pulmonary Vein. Do not merely sharpen the original wrong text. All remaining card content unchanged.
QA edit: Remove the Chinese text line below LIPV in the bottom-right corner of the FIRST card entirely. Leave ONLY these English labels in that small block: 'LIPV' and 'Left Inferior Pulmonary Vein'. No Chinese text whatsoever between LIPV and Left Inferior Pulmonary Vein. Fill erased Chinese line with matching white background. Keep all other Chinese labels and all diagrams unchanged. This is a localized deletion of an erroneous text line, not translation.
```
