---
publish: false
status: image-generated-needs-physician-review
source_concept: coronary-fistula
source_concepts:
  - coronary-fistula
  - coronary-av-fistula
source_sha256: 74ea92677631504f38d5b87b4d62236da29f9a1c385bf3abe8fab29b512cba9a
---

# Coronary Artery Fistula｜概念圖覆核

![[summary-graphics/images/remaining-transfer-coronary-fistula-v1.png]]

來源：[[concepts/coronary-fistula]]、[[concepts/coronary-av-fistula]]、[[concepts/coronary-av-fistula]]、[[concepts/coronary-av-fistula]]

> [!warning] 待醫師覆核
> 教學概念圖；原文未修改，未發布。

## 查證及範圍

核對 CTA 起源、擴張供血支與引流點；與 coronary-av-fistula 共用一般瘻管概念圖，不引用原文 LCA/LAD 頻率混用與預防性抗生素段落。

https://pubs.rsna.org/doi/10.1148/rg.293085120

## 圖面 QA

已逐字及圖面檢查；PFE 保留良性仍可栓塞，心包鈣化與縮窄分開；瘻管已修正為無中介微血管網的直接交通。

## Imagegen prompt

```text
Create a polished landscape scientific-educational radiology concept infographic. Pure WHITE background, navy title, teal/coral accents, clean flat medical diagrams, generous whitespace, large exact Traditional Chinese labels with English terminology. No extra prose beyond requested. No fake clinical scan. Footer exact: 教學概念圖｜待醫師覆核. Title 冠狀動脈瘻管：找起源與引流點. Simple flow diagram: 主動脈 -> 冠狀動脈 which splits into two paths. Normal small thin branch -> 心肌微循環. Larger abnormal curved branch labeled 瘻管 -> 低壓受血結構. Use nodes not real heart anatomy, arrow rightward. Three lower cards CTA 追蹤起源 / 擴張迂曲的供血支 / 確認引流點. Footer banner 大分流可伴冠狀動脈竊血. No named drainage prevalence, no treatment protocols.
QA edit:
Correct two misleading capillary-network icons. In top right '低壓受血結構' replace mesh network icon with a plain single blue chamber outline WITHOUT internal branching. In lower card 3 '確認引流點' replace entire capillary mesh image with one red fistula tube opening DIRECTLY into one plain blue chamber, no intervening network. This must illustrate direct connection bypassing capillaries. Preserve all other text, flow arrows, layout, and footer.
```

## 相關題目

- [[questions/2016/2016-098]]

共用來源：[[concepts/coronary-av-fistula]]
