---
publish: false
status: image-generated-needs-physician-review
source_concept: acute-papillary-muscle-rupture
source_concepts:
  - acute-papillary-muscle-rupture
source_sha256: 8c00fc9060117aaf992134257239b4e9ae5753c11ce8ba490b1c0e0902a6fbfb
---

# Acute Papillary Muscle Rupture｜概念圖覆核

![[summary-graphics/images/remaining-transfer-acute-papillary-muscle-rupture-v2.png]]

來源：[[concepts/acute-papillary-muscle-rupture]]

> [!warning] 待醫師覆核
> 教學概念圖；原文未修改，未發布。

## 查證及範圍

病例原始證據支持乳突肌斷裂急性 MR 與單側肺水腫；不將右上葉分布列為必然，不採用原文單一 RCA 供血與發生率。

https://pmc.ncbi.nlm.nih.gov/articles/PMC10791320/

## 圖面 QA

已逐字及圖面檢查；修正模型額外添加易誤讀的解剖，保留核心走行／逆流箭頭與限定語；待醫師覆核。

## Imagegen prompt

```text
Create a polished landscape scientific-educational radiology concept infographic. Pure WHITE background, navy title, teal/coral accents, clean flat medical diagrams, generous whitespace, large exact Traditional Chinese labels with English terminology. No extra prose beyond requested. No fake clinical scan. Footer exact: 教學概念圖｜待醫師覆核. Title 急性乳突肌斷裂. Four causal cards left to right connected arrows: 心肌梗塞 -> 乳突肌斷裂 -> 急性二尖瓣逆流 -> 肺水腫. Small simplified LV/LA diagram showing broken papillary muscle and mitral leaflet prolapsing; arrow must point LV into LA. Pulmonary edema schematic lungs icon. Two bottom cards exact text: 可有不對稱肺水腫; 急性期心影可未擴大. Do not label exact timing, vascular supply or incidence.

QA edit:
Edit ONLY large lower-left heart illustration: remove the full anatomy and all its pointer labels, replace with three clean large text nodes 乳突肌斷裂 → 瓣葉失去支撐 → LV → LA 逆流, use broken support icon. This is a mechanistic diagram, no anatomical valve drawing. Keep top four cards and lower right two cards and footer unchanged.
```

## 相關題目

- [[questions/2022/2022-367]]

## QA 修正版 v2

主 agent 獨立覆核指出第三欄似三尖結構，v2 改為純 LV→LA 逆流箭頭；已讀回確認移除瓣葉圖。保留 v1，不覆寫已登錄檔。

保留前版：[[summary-graphics/images/remaining-transfer-acute-papillary-muscle-rupture-v1.png]]

```text
Create a polished landscape scientific-educational radiology concept infographic. Pure WHITE background, navy title, teal/coral accents, clean flat medical diagrams, generous whitespace, large exact Traditional Chinese labels with English terminology. No extra prose beyond requested. No fake clinical scan. Footer exact: 教學概念圖｜待醫師覆核. Title 急性乳突肌斷裂. Four causal cards left to right connected arrows: 心肌梗塞 -> 乳突肌斷裂 -> 急性二尖瓣逆流 -> 肺水腫. Small simplified LV/LA diagram showing broken papillary muscle and mitral leaflet prolapsing; arrow must point LV into LA. Pulmonary edema schematic lungs icon. Two bottom cards exact text: 可有不對稱肺水腫; 急性期心影可未擴大. Do not label exact timing, vascular supply or incidence.

QA edit:
Edit ONLY large lower-left heart illustration: remove the full anatomy and all its pointer labels, replace with three clean large text nodes 乳突肌斷裂 → 瓣葉失去支撐 → LV → LA 逆流, use broken support icon. This is a mechanistic diagram, no anatomical valve drawing. Keep top four cards and lower right two cards and footer unchanged.
Independent QA edit:
Edit ONLY top THIRD card picture under 急性二尖瓣逆流. Remove whole valve anatomy (incorrect three-leaflet appearance). Replace with plain rounded lower node LV and upper node LA connected by a large UPWARD red arrow, no anatomical drawing. Keep title, English and all other panels and footer exactly unchanged.
```
