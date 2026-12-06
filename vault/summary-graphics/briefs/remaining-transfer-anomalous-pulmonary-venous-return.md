---
publish: false
status: image-generated-needs-physician-review
source_concept: anomalous-pulmonary-venous-return
source_concepts:
  - anomalous-pulmonary-venous-return
source_sha256: 299c2dfb47ba82d947a0bb9306df20b41265ad444ec9ee617885743db0594e7c
---

# Anomalous Pulmonary Venous Return (TAPVR/PAPVR)｜概念圖覆核

![[summary-graphics/images/remaining-transfer-anomalous-pulmonary-venous-return-v1.png]]

來源：[[concepts/anomalous-pulmonary-venous-return]]

> [!warning] 待醫師覆核
> 教學概念圖；原文未修改，未發布。

## 查證及範圍

聚焦正常、部分及完全異常肺靜脈回流的終點差異；TAPVR 分型、阻塞點與 scimitar 留原筆記。CHOP 官方解剖說明及成人 CT 原始研究查證。原文正常肺靜脈數目的排除診斷語句過度絕對，另有正常變異；圖不複製此斷言。

https://www.chop.edu/conditions-diseases/total-anomalous-pulmonary-venous-return-tapvr
https://pubmed.ncbi.nlm.nih.gov/14501365/

## 圖面 QA

已讀回三組 PV 箭頭：4 入 LA、3 入 LA／1 異常、4 異常加心房交通；四支為簡化且條數可變，未據條數排除疾病。

## Imagegen prompt

```text
Create a polished landscape scientific-educational radiology concept infographic. Pure WHITE background, navy title, teal/coral accents, clean flat medical diagrams, generous whitespace, large exact Traditional Chinese labels with English terminology. No extra prose beyond requested. No fake clinical scan. Footer exact: 教學概念圖｜待醫師覆核. Title '肺靜脈回流：逐支追蹤終點'. Three horizontal PANELS using NODE-AND-ARROW FLOW DIAGRAMS ONLY, not realistic hearts or anatomy. Panel1 '正常回流': four small nodes labeled PV1 PV2 PV3 PV4 each arrow to a large pink node 'LA 左心房'. Panel2 'PAPVR 部分異常': 3 PV nodes arrow to pink LA, 1 PV node arrow to blue box '體靜脈／RA'. Panel3 'TAPVR 完全異常': all 4 PV nodes arrow to blue box '體靜脈／RA', then arrow labeled '心房間交通' to pink LA. Make arrow counts correct. Bottom three compact icons/text '看引流終點' '找狹窄與阻塞' '評估右心負荷'. Footnote '四支為簡化示意；肺靜脈條數可有正常變異。'. Keep mechanisms conceptual; do not imply four universal inlets.
```

## 相關題目

- [[questions/2022/2022-257]]
