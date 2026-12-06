---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - CV
source_concept: tetralogy-of-fallot
source_sha256: 7355ffbd1b833a252e842c34a362ee4b772f6f5bf02175bfbc9f488bed1c4e1e
---

# TOF：四個核心要素

![[summary-graphics/images/remaining-root3-tetralogy-of-fallot-v1.png]]

> [!warning] 待醫師覆核
> AI 概念示意，非真實病例影像。本輪僅存本機。

來源概念：[[concepts/tetralogy-of-fallot]]

相關題目：[[questions/2022/2022-365]]、[[questions/2018/2018-129]]、[[questions/2020/2020-330]]

## 圖中文字、查證與範圍

限四要素與術前核心檢查，不涵蓋完整合併畸形、術後CMR門檻及處置。原文PDA=pentalogy、絕對手術禁忌等過度簡化不帶入圖。

本輪 2026-09-09 已核對：[公開文章或摘要](https://pmc.ncbi.nlm.nih.gov/articles/PMC12754553/)。僅使用可讀內容；原文所載訂閱來源的先前查證不等同本輪重新登入。

## 視覺 QA

四個分開示意不混成完整切面；VSD 格保留中隔間隙，RVH 僅為結果。主動脈跨騎格前兩稿的中隔與主動脈根部相接，容易誤讀，最終改為 Ao 同時連接 RV／LV 的純概念關係圖，並保留「主動脈根部跨越中隔缺損」說明；此格不是解剖切面。

## 精確 imagegen prompt

```text
Create polished Traditional Chinese radiology educational infographic, landscape 16:9, white background, navy headings, teal/coral accents, crisp flat medical illustration, large legible text. Only requested content, no extra claims. Footer exact「教學概念圖｜待醫師覆核」. Title「TOF：四個核心要素」subtitle「Tetralogy of Fallot」. Four equal cards with CLEAR SEPARATE symbolic local diagrams, NOT a full heart. Card1「RVOT 阻塞」blue short vessel tube with focal narrowing; text「評估阻塞位置與程度」. Card2「VSD」two side-by-side labelled chambers「RV」「LV」 separated by pink vertical septum containing one clear gap, no flow arrows; text「心室中隔缺損」. Card3「主動脈跨騎」separate schematic: RV on left LV on right, central pink septum ends BELOW a large upward red tube labeled「Ao」, the open tube spans BOTH sides of septal crest; text「Overriding aorta」; not two separate outflow pipes. Card4「右心室肥厚」single schematic circular chamber marked「RV」with thick pink muscular rim; text「壓力負荷的結果」. Bottom banner「術前再看：肺動脈發育、冠狀動脈走行與側支」. Footer supplement「局部關係示意，非完整切面」. No full vessel tree, no cyanotic prognosis claims.

QA EDIT:
Edit ONLY third panel 主動脈跨騎. Make a clear OPEN blood-filled space ABOVE the central ventricular septal crest and BELOW the aortic lumen. Shorten the central pink septum downward so it does NOT touch the aortic root. The red aortic lumen must open continuously to BOTH RV and LV through a broad shared opening above the crest, with no leaflets or closed barriers. Keep RV on left LV on right, and Ao above. Preserve all other panels/text/layout/footer. This is a local schematic illustrating overriding of an aorta over a VSD, not a separate normal valve.

QA EDIT 2:
Replace the ENTIRE third illustration 主動脈跨騎 with a PURE CONCEPT RELATIONSHIP diagram. Do not preserve any anatomical drawing from that panel. A red rounded rectangle Ao at top center; two lower simple outlined circles RV on left and LV on right; two thin connector lines (NO arrowheads) from Ao to RV and LV. Under the diagram exact small caption「主動脈根部跨越中隔缺損」. NO muscle, NO septum drawing, NO valve, NO tubes, NO anatomy. Keep third-panel title and English Overriding aorta, and every other panel, footer, title, layout unchanged.
```

## 醫師覆核

- [ ] 文字與醫學內容
- [ ] 圖像位置與箭頭
- [ ] 此圖是否適合保留／與相關概念共用
