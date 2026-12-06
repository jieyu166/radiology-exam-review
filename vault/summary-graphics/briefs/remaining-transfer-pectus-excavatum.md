---
publish: false
status: image-generated-needs-physician-review
source_concept: pectus-excavatum
source_concepts:
  - pectus-excavatum
source_sha256: 483710789941e7a061815b8af7462c687fddfa887dd0872e126647343b2a587c
---

# Pectus Excavatum (Funnel Chest) & Haller Index｜概念圖覆核

![[summary-graphics/images/remaining-transfer-pectus-excavatum-v1.png]]

來源：[[concepts/pectus-excavatum]]

> [!warning] 待醫師覆核
> 教學概念圖；原文未修改，未發布。

## 查證及範圍

原始影像量測研究確認內胸廓最大橫徑／最小胸骨椎體前後徑；不以單數值決定手術。

https://pmc.ncbi.nlm.nih.gov/articles/PMC8859892/

## 圖面 QA

已讀回修正版：A 置於最大胸廓內橫徑，B 位於胸骨後至椎體前；非脊髓管，仍待醫師覆核個別量測慣例。

## Imagegen prompt

```text
Create a polished landscape scientific-educational radiology concept infographic. Pure WHITE background, navy title, teal/coral accents, clean flat medical diagrams, generous whitespace, large exact Traditional Chinese labels with English terminology. No extra prose beyond requested. No fake clinical scan. Footer exact: 教學概念圖｜待醫師覆核. Title 漏斗胸：Haller index 怎麼量. Large simple axial thoracic diagram, ANTERIOR top with sternum centrally depressed downward, POSTERIOR bottom with vertebral body projecting upward. Two lungs pale teal and heart simple neutral gray. Draw horizontal arrow A spanning INNER ribcage widest width and short vertical arrow B from posterior surface of depressed sternum to ANTERIOR vertebral body surface. A and B never extend outside bone. Big formula Haller index = A ÷ B. Cards A：胸廓內側最大橫徑; B：胸骨後緣至椎體前緣最短距離. Footer note 同一最凹陷層面量測；數值越大，凹陷越明顯. Do not mention surgery thresholds.
QA edit:
Correct ONLY measurement/pointer positions. Move horizontal red A arrow DOWN to the widest internal ribcage transverse diameter at mid-height of the lungs (not near anterior sternum). Its ends touch inner rib boundaries. Keep green B arrow at minimum AP sternum-to-anterior-vertebral-body distance. Change 椎體 / Vertebral body pointer endpoint to the CENTER of the rounded speckled vertebral BODY, NOT spinal canal. Keep everything else including footer unchanged.
```

## 相關題目

- [[questions/2022/2022-426]]
