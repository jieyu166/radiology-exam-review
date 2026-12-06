---
publish: false
status: image-generated-needs-physician-review
source_concept: cardiac-tumors
source_concepts:
  - cardiac-tumors
source_sha256: 6b6e5ef60342de5db2ba6285cfaab38af0989795d5214694d767248f1f7eadfa
---

# Cardiac Tumors — Most Common｜概念圖覆核

![[summary-graphics/images/remaining-transfer-cardiac-tumors-v1.png]]

來源：[[concepts/cardiac-tumors]]

> [!warning] 待醫師覆核
> 教學概念圖；原文未修改，未發布。

## 查證及範圍

僅比較三種常見良性腫瘤的典型附著位置，屬原文核心子集。JACC CardioOncology 與病理影像對照文章公開段落查證。原文『整體最常見心臟腫塊＝轉移』與血栓段落定義不一致，圖不重複此排名；未將各種腫瘤全納入一圖。

https://pmc.ncbi.nlm.nih.gov/articles/PMC8352246/
https://pmc.ncbi.nlm.nih.gov/articles/PMC7547967/

## 圖面 QA

已讀回黏液瘤附著心房中隔 LA 側、PFE 瓣膜與 rhabdomyoma 心室壁；保留位置只是線索，未使用最常見排名。

## Imagegen prompt

```text
Create a polished landscape scientific-educational radiology concept infographic. Pure WHITE background, navy title, teal/coral accents, clean flat medical diagrams, generous whitespace, large exact Traditional Chinese labels with English terminology. No extra prose beyond requested. No fake clinical scan. Footer exact: 教學概念圖｜待醫師覆核. Title '常見良性心臟腫瘤：先看附著位置'. Three equally sized cards, no full anatomically detailed fourchamber heart: 1 'Myxoma 黏液瘤' show TWO adjacent atrial chamber blobs separated by vertical septum, left chamber labeled RA and right chamber LA (patient convention); small stalk arises from middle septum into LA with round mass. Label leader '左心房／卵圓窩附近'. 2 'Papillary fibroelastoma' show isolated valve leaflet strip with stalk and tiny feathery sea-anemone mass, label '瓣膜附著'. 3 'Rhabdomyoma 橫紋肌瘤' show simple ventricular myocardium crosssection with two round pale masses within ventricular wall protruding inward, label '兒童／心室心肌' and '可與 TSC 相關'. Bottom '位置提供線索；仍需結合組織特性與臨床。'. Do not use 'most common' or probabilities, no thrombus/metastasisranking.
```

## 相關題目

- [[questions/2018/2018-051]]
- [[questions/2018/2018-231]]
- [[questions/2018/2018-261]]
