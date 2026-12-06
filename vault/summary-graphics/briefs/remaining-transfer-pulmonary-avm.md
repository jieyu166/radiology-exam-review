---
publish: false
status: image-generated-needs-physician-review
source_concept: pulmonary-avm
source_concepts:
  - pulmonary-avm
source_sha256: b932780ab21456f7a9c8fc14dd7db73dc59e5209d00338bde41a54a332f1b7ae
---

# Pulmonary Arteriovenous Malformation (AVM)｜概念圖覆核

![[summary-graphics/images/remaining-transfer-pulmonary-avm-v1.png]]

來源：[[concepts/pulmonary-avm]]

> [!warning] 待醫師覆核
> 教學概念圖；原文未修改，未發布。

## 查證及範圍

MDCT 原始病例確認 feeding artery、aneurysmal sac、draining vein；不引用舊稿 HHT 比例或 3 mm 治療閾值。

https://pmc.ncbi.nlm.nih.gov/articles/PMC4261392/

## 圖面 QA

已逐字與圖面核對：PAVM 為動脈到靜脈直接交通；AS 收縮期描繪開口，幾何／有效瓣口不混用；IBP 極小交通與 ULP 寬口對比正確。

## Imagegen prompt

```text
Create a polished landscape scientific-educational radiology concept infographic. Pure WHITE background, navy title, teal/coral accents, clean flat medical diagrams, generous whitespace, large exact Traditional Chinese labels with English terminology. No extra prose beyond requested. No fake clinical scan. Footer exact: 教學概念圖｜待醫師覆核. Title 肺動靜脈畸形 PAVM. Main single vessel connection schematic: blue tube labeled 供血肺動脈 enters aneurysmal sac labeled 異常直接交通; exits purple tube labeled 引流肺靜脈. Flow arrows left to right throughout. Important color note 以血管種類示意，非血氧定量. Bottom cards 繞過微血管網：右向左分流; CT：同時找供血動脈與引流靜脈; 留意 HHT 相關病史. Do not draw capillaries on this direct shunt or lungs realistically. No treatment sizes.
```

## 相關題目

- [[questions/2020/2020-391]]
