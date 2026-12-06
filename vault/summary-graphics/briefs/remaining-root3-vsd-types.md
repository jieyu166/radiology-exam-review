---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - CV
source_concept: vsd-types
source_sha256: 498b5ac6d1b1a0bd37ebafc35b2caa2f27d8ba7808031baa139b6ae28ac88e2a
---

# VSD：先看缺損邊界

![[summary-graphics/images/remaining-root3-vsd-types-v1.png]]

> [!warning] 待醫師覆核
> AI 概念示意，非真實病例影像。本輪僅存本機。

來源概念：[[concepts/vsd-types]]、[[concepts/ventricular-septal-defect]]

相關題目：[[questions/2018/2018-184]]

## 圖中文字、查證與範圍

兩篇共用圖。本輪查證指出 doubly committed juxta-arterial 同時緊鄰Ao與PV，原文『不在主動脈瓣下』過度絕對，圖不沿用；四類是常用描述、可有延伸/重疊，不當互斥。省略手術/傳導束/超音波鐘點。

本輪 2026-09-09 已核對：[公開文章或摘要](https://pmc.ncbi.nlm.nih.gov/articles/PMC4316658/)。僅使用可讀內容；原文所載訂閱來源的先前查證不等同本輪重新登入。

## 視覺 QA

肌部孔四周皆肌肉；雙動脈瓣同時與缺損相鄰，沒有not-subaortic錯誤；四類不宣稱互斥。

第四欄原始孔洞示意容易誤認具有完整肌肉緣，已改純 Ao valve／PV valve 與缺損的關係圖；不是實際解剖。主 agent 已重新讀回選定版。原筆記「subarterial 不在主動脈瓣下」請醫師依雙動脈瓣相鄰關係覆核。

## 精確 imagegen prompt

```text
Create polished Traditional Chinese radiology educational infographic, landscape 16:9, white background, navy headings, teal/coral accents, crisp flat medical illustration, large legible text. Only requested content, no extra claims. Footer exact「教學概念圖｜待醫師覆核」. Title「VSD：先看缺損邊界」subtitle「常用描述，型態可有延伸與重疊」. FOUR 2x2 cards, only abstract BORDER RELATIONSHIP motifs, no full heart. 1「Perimembranous 膜周型」icon small hole touching white fibrous edge of pink tissue patch; text「累及膜周中隔」. 2「Muscular 肌部型」pink muscle patch with three holes each COMPLETELY surrounded by pink muscle; text「缺損四周為肌肉」「多發可呈 Swiss cheese」. 3「Inlet 流入道型」simple AV valve SYMBOL above small septal opening, no specified leaflets; text「靠近房室瓣」. 4「Doubly committed juxta-arterial」abstract two small outlined circles labelled「Ao valve」「PV valve」side by side above ONE shared opening; text「緊鄰雙動脈瓣」「留意主動脈瓣脫垂／逆流」. Bottom「超音波：定位缺損、評估分流與瓣膜」. Footer supplement「邊界關係示意，非實際切面比例」. No claim that all outlet defects equal this subtype. No percentages, no full anatomical map.

QA EDIT:
Edit ONLY illustration in bottom-right card 4 Doubly committed juxta-arterial. Remove pink muscle patch and hole entirely. Replace with a pure RELATIONSHIP diagram: two circles labelled Ao valve and PV valve directly next to each other at top; two thin unarrowed connector lines descend and meet at ONE outlined box below labelled 缺損. This is not an anatomy drawing; do not show muscle rim or valve leaflets. Preserve card title and exact explanatory text 緊鄰雙動脈瓣 / 留意主動脈瓣脫垂／逆流, all other panels and footer unchanged.
```

## 醫師覆核

- [ ] 文字與醫學內容
- [ ] 圖像位置與箭頭
- [ ] 此圖是否適合保留／與相關概念共用
