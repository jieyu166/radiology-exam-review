---
publish: false
status: image-generated-needs-physician-review
source_concept: rasmussen-aneurysm
source_sha256: 52253ce21c3af82fe50fe8590342a3b9457e3a21dc232a0c1fb8ef0c35183ac3
---

# Rasmussen aneurysm

![[summary-graphics/images/remaining-rootch-rasmussen-aneurysm-v1.png]]

> [!warning] 待醫師覆核
> 概念示意，非真實病例影像。

來源：[[concepts/rasmussen-aneurysm]]

題目：[[2017-274]]

## 圖中文字與來源

- 結核空洞內或鄰近之肺動脈假性動脈瘤，CTA 找與動脈相連的強化囊。[^1]
- 可造成嚴重咳血；TB 咳血仍較常為支氣管循環。[^1]

[^1]: 本輪 2026-09-09 核對 [Rasmussen aneurysm 來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC11320490/)。

## 視覺 QA

空洞與藍色動脈分支、相連假瘤之空間關係正確，未畫真性三層動脈壁或錯稱支氣管動脈。

## 完整 imagegen prompt

```text
Traditional Chinese radiology infographic landscape16:9 white navy teal title「Rasmussen aneurysm」 subtitle「結核空洞旁的肺動脈假性動脈瘤」. Left large abstract local diagram: hollow round lung cavity with thick tan irregular wall, next to it a BLUE pulmonary artery branch passing along cavity wall. A blue saccular outpouching connected by short neck to the artery projects into cavity at its margin. Blood-filled sac and artery both same blue; hollow remaining cavity pale white. Label「結核空洞」「肺動脈分支」「假性動脈瘤」clear noncrossing leader lines. Right cards「CTA：找與肺動脈相連的強化囊」「位於空洞內或鄰近」「破裂可造成嚴重咳血」. Bottom caution「TB 咳血較常來自支氣管循環；不可漏掉肺動脈來源」 footer「關係概念示意｜待醫師覆核」. No procedure directions or percentages, no true aneurysm three-layer wall, no fake CT.
```

- [ ] 醫學內容
- [ ] 圖像解剖與示意
- [ ] 是否需要此圖