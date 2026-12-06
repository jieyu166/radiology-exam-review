---
publish: false
status: image-generated-needs-physician-review
source_concept: sinus-venosus-atrial-septal-defect
source_concepts:
  - sinus-venosus-atrial-septal-defect
source_sha256: 25f82f598ef6ea07bdcd7e303556216df8d2d883a1500d9e7899775fa2cd948c
---

# Sinus Venosus Atrial Septal Defect (SV-ASD)｜概念圖覆核

![[summary-graphics/images/remaining-transfer-sinus-venosus-atrial-septal-defect-v1.png]]

來源：[[concepts/sinus-venosus-atrial-septal-defect]]

> [!warning] 待醫師覆核
> 教學概念圖；原文未修改，未發布。

## 查證及範圍

MDCT 原始病例核對 superior sinus venosus 與 PAPVR；採位置提示與回流拓樸，避免生成錯誤房間隔切面。

https://pmc.ncbi.nlm.nih.gov/articles/PMC4213413/

## 圖面 QA

已讀回加 LA 至 SVC-RA 交通關係，缺損位置在上方交界而非卵圓窩；圖為關係示意，不代表視角標準。

## Imagegen prompt

```text
Create a polished landscape scientific-educational radiology concept infographic. Pure WHITE background, navy title, teal/coral accents, clean flat medical diagrams, generous whitespace, large exact Traditional Chinese labels with English terminology. No extra prose beyond requested. No fake clinical scan. Footer exact: 教學概念圖｜待醫師覆核. Title Superior sinus venosus defect：兩個一起找. Do NOT draw complex full heart. TWO main cards with schematic topology nodes: 1 缺損位置：SVC－RA 交界附近; small simple SVC blue vertical tube ending in RA oval with coral highlighted upper junction. 2 伴隨 PAPVR：右上肺靜脈 → SVC; show red node右上肺靜脈 arrow blue SVC then RA. Bottom banner 右心擴大時，追蹤肺靜脈回流. Small note 位於卵圓窩上方；圖為關係示意. Do not show defect into a ventricular chamber.
QA edit: Replace misspelled red Chinese label 上腔靜脈寶型缺損 in first panel with English-only 'Superior sinus venosus defect'. Add small pink LA chamber adjoining RIGHT side of SVC-RA upper junction, with short communication opening between LA and the dashed red marked site. Label LA 左心房. The red defect should represent LA communication at SVC-RA junction, not a hole to exterior. Preserve schematic disclaimer and secondpanel.
```

## 相關題目

- [[questions/2022/2022-399]]

## 公開版本紀錄（2026-10-18）

- 經醫師授權，以專案 `Manager.upload()` 上傳 v1：[公開 v1](https://img-hosting.jieyu166.workers.dev/i/WocmhXa.png)（資產 [[summary-graphics/assets/asset-97dbd7bed41f85f9]]）。
- 下載公開圖 SHA256 `c2b989913756b88cb0507c1a3e83858f26143fba4457a5f36f325f9b17f88a5e`，與本機 v1 相符。
- concept callout 改為公開 URL，移除 brief 連結，維持「待醫師覆核」；上傳發布不等於醫師覆核。
- 部署：commit `83c0b925`，[Actions run 39049637914](https://github.com/jieyu166/radiology-exam-review/actions/runs/39049637914) build／deploy 成功；線上確認圖片正常顯示。
