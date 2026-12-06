---
publish: false
status: image-generated-needs-physician-review
source_concept: aortic-stenosis
source_concepts:
  - aortic-stenosis
source_sha256: 3a92b0c7e7122a86e430784dce7818708ea13fc3907e4e47f437239ea0ab99b1
---

# Aortic Stenosis (AS) — Imaging & CT｜概念圖覆核

![[summary-graphics/images/remaining-transfer-aortic-stenosis-v2.png]]

來源：[[concepts/aortic-stenosis]]

> [!warning] 待醫師覆核
> 教學概念圖；原文未修改，未發布。

## 查證及範圍

原始研究方法使用 midsystolic 最大開啟時相 direct planimetry；保留 CT / Echo 面積非可直接互換。

https://pmc.ncbi.nlm.nih.gov/articles/PMC10492957/

## 圖面 QA

已逐字與圖面核對：PAVM 為動脈到靜脈直接交通；AS 收縮期描繪開口，幾何／有效瓣口不混用；IBP 極小交通與 ULP 寬口對比正確。

## Imagegen prompt

```text
Create a polished landscape scientific-educational radiology concept infographic. Pure WHITE background, navy title, teal/coral accents, clean flat medical diagrams, generous whitespace, large exact Traditional Chinese labels with English terminology. No extra prose beyond requested. No fake clinical scan. Footer exact: 教學概念圖｜待醫師覆核. Title 主動脈瓣狹窄：CT 瓣口量測. Two stylized en-face aortic valves, THREE cusps each. Left valve closed labeled 舒張期：瓣膜關閉. Right calcific valve partially opened small central triangular orifice outlined teal labeled 收縮期：最大開啟瓣口. Below formula-style callout Planimetry：描繪瓣口面積. Banner ECG-gated CT 選取最大開啟時相. Tiny note CT 幾何瓣口與 Echo 有效瓣口不完全相同. No numerical threshold, no treatment. Show schematic valves only.
```

## 相關題目

- [[questions/2018/2018-373]]
- [[questions/2021/2021-139]]
- [[questions/2021/2021-160]]

## QA 修正版 v2

主 agent 獨立覆核指出鈣化應在兩時相均存在，v2 舒張期與收縮期瓣葉均加入鈣化；已讀回確認並保留前版。

保留前版：[[summary-graphics/images/remaining-transfer-aortic-stenosis-v1.png]]

```text
Create a polished landscape scientific-educational radiology concept infographic. Pure WHITE background, navy title, teal/coral accents, clean flat medical diagrams, generous whitespace, large exact Traditional Chinese labels with English terminology. No extra prose beyond requested. No fake clinical scan. Footer exact: 教學概念圖｜待醫師覆核. Title 主動脈瓣狹窄：CT 瓣口量測. Two stylized en-face aortic valves, THREE cusps each. Left valve closed labeled 舒張期：瓣膜關閉. Right calcific valve partially opened small central triangular orifice outlined teal labeled 收縮期：最大開啟瓣口. Below formula-style callout Planimetry：描繪瓣口面積. Banner ECG-gated CT 選取最大開啟時相. Tiny note CT 幾何瓣口與 Echo 有效瓣口不完全相同. No numerical threshold, no treatment. Show schematic valves only.
QA edit: Only edit LEFT diastolic valve image: add the same calcific thickened white/yellow deposits on all THREE leaflets as present in right systolic valve, so calcification exists in both phases. Preserve complete closed three-leaflet coaptation in LEFT diastole. Keep right systolic valve and all text/layout unchanged.
```
