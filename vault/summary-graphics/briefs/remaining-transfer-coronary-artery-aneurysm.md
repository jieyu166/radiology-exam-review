---
publish: false
status: image-generated-needs-physician-review
source_concept: coronary-artery-aneurysm
source_concepts:
  - coronary-artery-aneurysm
source_sha256: 84a4c655ca3a321726547393491f4d9c71697fe39be3c584e80e57973fc90431
---

# Coronary Artery Aneurysm (CAA)｜概念圖覆核

![[summary-graphics/images/remaining-transfer-coronary-artery-aneurysm-v1.png]]

來源：[[concepts/coronary-artery-aneurysm]]

> [!warning] 待醫師覆核
> 教學概念圖；原文未修改，未發布。

## 查證及範圍

ACC 病例的 CAA 定義與併發症查證，補充局限與瀰漫型差異。原筆記 giant 成人門檻 >5 cm 與 >20 mm 並列，及全球病因排名需醫師查核；本圖刻意不提供 giant 統一門檻或病因排名。

https://www.acc.org/Education-and-Meetings/Patient-Case-Quizzes/A-Patient-With-a-Giant-Coronary-Artery-Aneurysm
https://pmc.ncbi.nlm.nih.gov/articles/PMC6654377/

## 圖面 QA

已讀回徑比、壁附血栓及局部對瀰漫；修正下方誤加囊狀文字為局部擴張，不混淆形態，giant 閾值留覆核。

## Imagegen prompt

```text
Create a polished landscape scientific-educational radiology concept infographic. Pure WHITE background, navy title, teal/coral accents, clean flat medical diagrams, generous whitespace, large exact Traditional Chinese labels with English terminology. No extra prose beyond requested. No fake clinical scan. Footer exact: 教學概念圖｜待醫師覆核. Title '冠狀動脈瘤：局部擴大與血栓'. Large top diagram horizontal coronary artery with short normal segment left narrow, focal saccular dilation center then normal narrow segment right. Doubleheaded VERTICAL diameter arrows at reference and maximal aneurysm, label '局部直徑 ≥ 鄰近正常段的 1.5 倍'. Small dark red mural thrombus adhering to interior sidewall of aneurysm sac with leader '可伴壁附血栓', leave patent lumen. Bottom left two small tubular silhouettes 'CAA：局限擴張' vs 'Ectasia：瀰漫擴張' showing focalbulge vs longexpanded. Bottomright checklist '量大小／看形態／找血栓與狹窄'. Footnote 'Giant 定義因來源而異，另行核對。'. No numericalgiantthreshold, no3histologiclayers.
QA edit: Only change the lower-left Chinese caption '局部、囊狀擴張' to '局部擴張'. The drawing is circumferential fusiform/focal, not necessarily saccular, so remove 囊狀 and comma. Do not change any other text or diagram.
```

## 相關題目

- [[questions/2018/2018-232]]
- [[questions/2022/2022-378]]
- [[questions/2022/2022-473]]
- [[questions/2022/2022-474]]
