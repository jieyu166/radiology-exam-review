---
publish: false
source_concept: breast-spiculated-mass
source_sha256: e737f3f178131b6f62227f6c3e7f7841118f6698914cb0fd391d10ef8fcaee35
status: image-generated-needs-physician-review
---

# 乳房毛刺狀腫塊：常見 DDx

![[summary-graphics/images/remaining-bph-breast-spiculated-mass-v1.png]]

> [!warning] 待醫師覆核
> AI 概念示意，非真實病例影像。本輪僅建立本機審核稿。

來源概念：[[concepts/breast-spiculated-mass]]

相關題目：原筆記未列固定題號，請由來源概念的考題區檢視。

## 圖中文字與來源

- 侵襲性乳癌、radial scar、術後瘢痕與 fat necrosis 均可呈毛刺外觀。[^1]
- 核對術區及舊片、脂肪成分；不能單靠毛刺判良惡性。[^1]

[^1]: 原概念筆記既有引用；本輪於 2026-09-09 再核對 [乳房毛刺狀腫塊：常見 DDx 相關來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC2718101/)。來源支持核心示意，未追加原文以外數字。

## 視覺 QA

四欄可讀、相似示意明確呈現重疊，未假裝提供影像特異性或 BI-RADS。未沿用原文對 mucinous carcinoma 的絕對排除。

## 完整 imagegen prompt

```text
Traditional Chinese radiology infographic landscape16:9 white navy teal, title「乳房毛刺狀腫塊：常見 DDx」 subtitle「Spiculated mass」. Four equally sized parallel cards, each abstract stellate mass icon visibly similar to emphasize overlap, not fake mammogram. Card1 navy 「侵襲性乳癌」「包括 tubular carcinoma」「毛刺是可疑徵象」. Card2 teal 「Radial scar」「硬化性病灶」「可模仿癌」. Card3 teal 「術後瘢痕」「核對手術位置」「比較舊片變化」. Card4 teal 「Fat necrosis」「留意脂肪成分」「可伴發炎與纖維化」. Very readable Chinese, no tiny text. Bottom wide amber caution「外觀可重疊：不能只靠毛刺判定良惡性」. Footer「概念示意｜待醫師覆核」. Do not imply any benign diagnosis certain or give BI-RADS category. No other labels.
```

## 醫師覆核

- [ ] 文字及醫學內容
- [ ] 解剖與影像示意
- [ ] 是否需要此概念圖
