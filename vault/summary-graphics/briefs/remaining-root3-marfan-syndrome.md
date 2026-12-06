---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - CV
source_concept: marfan-syndrome
source_sha256: 5731baba226e8936174318b5a08e374c0f95a5dd91cec2b1732c80558caa8ff4
---

# Marfan：辨識跨系統線索

![[summary-graphics/images/remaining-root3-marfan-syndrome-v1.png]]

> [!warning] 待醫師覆核
> AI 概念示意，非真實病例影像。本輪僅存本機。

來源概念：[[concepts/marfan-syndrome]]

相關題目：[[questions/2018/2018-203]]、[[questions/2017/2017-244]]、[[questions/2020/2020-393]]、[[questions/2018/2018-384]]

## 圖中文字、查證與範圍

聚焦主動脈根部、眼科與FBN1／全身徵象，不製作完整Ghent診斷或手術門檻圖。原文混合1996 major/minor與2010修訂標準，且部分題目用詞矛盾，留待醫師修訂。無家族史不能排除，圖不寫必有家族史。

本輪 2026-09-09 已核對：[公開文章或摘要](https://www.ncbi.nlm.nih.gov/books/NBK1335/)。僅使用可讀內容；原文所載訂閱來源的先前查證不等同本輪重新登入。

## 視覺 QA

單一特徵不當確診；根部膨大位置、眼科/遺傳用字逐字核對。

## 精確 imagegen prompt

```text
Create polished Traditional Chinese radiology educational infographic, landscape 16:9, white background, navy headings, teal/coral accents, crisp flat medical illustration, large legible text. Only requested content, no extra claims. Footer exact「教學概念圖｜待醫師覆核」. Title「Marfan：辨識跨系統線索」. Three large cards with one simple icon each. 1 title「主動脈」red upright vessel with bulbous ROOT near lower origin, label「根部擴張」and text「主動脈根部量測」「留意剝離」; no complete heart, no valve leaflets or branch arteries. 2 title「眼科」clean eye icon (symbol only no invented lesion anatomy); text「水晶體異位」「Ectopia lentis」. 3 title「結締組織與遺傳」DNA icon and small spine silhouette; text「FBN1 致病變異」「骨骼與硬脊膜等全身徵象」. Bottom exact「依修訂 Ghent 準則整合；單一徵象不等於確診」. Additional small「此圖不含完整評分與手術門檻」. Do not show diagnostic equations, percentages, or growth thresholds.
```

## 醫師覆核

- [ ] 文字與醫學內容
- [ ] 圖像位置與箭頭
- [ ] 此圖是否適合保留／與相關概念共用
