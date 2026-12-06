---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-25
source_concept: accessory-cardiac-bronchus
source_sha256: c06c966913ea099b4c9d3fa2b3edb68768e6e724694c927ce8540a7fbb54906c
generation_method: builtin-imagegen
---

# 副心支氣管

![[summary-graphics/images/batch20-20260925-accessory-cardiac-bronchus-v1.png]]

來源筆記：[[concepts/accessory-cardiac-bronchus]]

圖片管理：[[summary-graphics/assets/asset-b47048c58bf93b2a]]

相關題目：請由 [[concepts/accessory-cardiac-bronchus]] 底部考題查詢查看。

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；不是醫師核准版本，尚未公開。

## 圖像讀回與覆核重點

已讀回起源位置、短支氣管及四個文字重點；已移除擬真 CT 並簡化標示。末端小圓點與封閉盲端外觀仍請醫師優先確認。

## 內容取捨

不補充罕見分型與發生率。

## 來源紀錄

以下保留原概念筆記的引用以供回查；本輪未重新驗證全部醫學主張，原有查證日期與全文閱讀紀錄不代表本輪重新查證。

[^1]: 2019 交換考詳解；Webb WR, Higgins CB. Thoracic Imaging, 2005 ed., P. 1。
[^2]: **Tier 1** McGuinness G, Naidich DP, Garay SM, et al. *Accessory cardiac bronchus: CT features and clinical significance*. Radiology 1993;189(2):563-6（據 PubMed，DOI [10.1148/radiology.189.2.8210391](https://doi.org/10.1148/radiology.189.2.8210391)；實際查證 accessed 2026-07-04）——經 CT 與支氣管鏡/手術對照之經典系列，明確記載副心臟支氣管起源自 bronchus intermedius **內側壁**、多為盲端並可伴迷走肺實質，及反覆感染/咳血之臨床意義，直接佐證考點。原「官方/Webb Thoracic Imaging」弱來源已由本次 DOI Tier 1 查核升級。

## 精確生成提示詞

```text
Use case: scientific-educational. Create ONE polished landscape 16:9 medical Summary infographic for a Traditional Chinese radiology Obsidian vault. White background, navy/teal headings, restrained coral pathological highlights, large crisp Traditional Chinese typography with English medical labels. Attractive anatomically meaningful illustrations occupy at least half; concise text panels. It is a teaching SCHEMATIC, NOT a real scan or diagnosis. No invented facts, statistics, references or extra text. All labels exactly as supplied; no numbered citations. Include small but clearly readable footer verbatim: 「教學示意｜待醫師覆核」. Title verbatim: 副心支氣管. Composition: Three panels: central anterior-view bronchial tree with patient R on viewer left; show short blind-ending accessory branch arising medially from bronchus intermedius toward heart, separate from normal right middle/lower branches. A close-up CT-style diagram labelled 示意 (not real scan), plus location contrast.. Text verbatim (one phrase per panel; bars separate labels): 常見起源：bronchus intermedius 內側壁|多為短小、盲端支氣管|CT：MPR／minIP 協助追蹤走向|多為偶然發現；可伴反覆感染或咳血|定位提醒：與起源較高的 tracheal bronchus 區分.
```

## 修正提示詞

```text
Revise this infographic into a simpler accurate teaching diagram. Keep title 副心支氣管, colors, 16:9 and footer 教學示意｜待醫師覆核. REMOVE ALL simulated CT images, entire right comparison column, all extraneous bronchial labels. Draw one clear anterior schematic bronchialtree with patient R on viewerleft: trachea bifurcates; right main gives off right upper lobe bronchus then continues as bronchus intermedius, which subsequently divides middle and lowerbronchi. ONE short smoothly CLOSED blind-ending accessory pouch arises from medialwall of bronchusintermedius pointingmediallytowardheart. It must NOT fork, must NOT end in open cut tubes. Label only: 氣管, Bronchus intermedius, 副心支氣管 (leader to blind pouch). Adjacent textcards verbatim: 常見起源：bronchus intermedius 內側壁; 多為短小、盲端支氣管; CT：MPR／minIP 協助追蹤走向; 多為偶然發現；可伴反覆感染或咳血. No other labels. No scans.
Make exactly ONE tiny local change: close the coral accessory cardiac bronchus endpoint around center x=35%, y=62%. Replace its currently visibly open cut circular lumen with a smooth convex rounded solid cap matching the coral tissue, so it is a CLOSED blind-ending pouch. No hole, no cut end. Keep origin, leader, all anatomy, all text and layout unchanged.
```
