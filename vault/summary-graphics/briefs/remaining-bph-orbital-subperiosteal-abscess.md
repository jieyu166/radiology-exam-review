---
publish: false
source_concept: orbital-subperiosteal-abscess
source_sha256: fb5c89576f3e4eebbd7a5c7a32fd40b2c62370897418e9618a2ddf96f1762524
status: image-generated-needs-physician-review
---

# 眼眶骨膜下膿瘍

![[summary-graphics/images/remaining-bph-orbital-subperiosteal-abscess-v1.png]]

> [!warning] 待醫師覆核
> AI 概念示意，非真實病例影像。本輪僅建立本機審核稿。

來源概念：[[concepts/orbital-subperiosteal-abscess]]

相關題目：原筆記未列固定題號，請由來源概念的考題區檢視。

## 圖中文字與來源

- 常繼發篩竇炎，內側extraconal最常見。[^1]
- 積液位於眶骨壁與骨膜之間，可將內直肌與眼球往外推移。[^1]
- CT可見沿骨壁透鏡狀積液與周邊強化，須評估眶尖與顱內併發症。[^1]

[^1]: 原概念筆記既有引用；本輪於 2026-09-09 再核對 [眼眶骨膜下膿瘍 相關來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC4569601/)。來源支持核心示意，未追加原文以外數字。

## 視覺 QA

首版透明黑底與假CT圖示已用imagegen修正；選定版白底完整、層次順序為篩竇/骨壁/骨膜下膿液/骨膜/眶內容物，外推箭頭正確。中央為非等比例分層示意，待醫師覆核。

## 完整 imagegen prompt

```text
Create 16:9 clean white navy teal Traditional Chinese medical concept graphic. Title '眼眶骨膜下膿瘍'. Main left 60% is explicitly simplified layered diagram, not CT: from LEFT to RIGHT stacked labelled zones '篩竇', '眶內側骨壁', '骨膜', '眶內容物'. Ethmoid cells left inflamed pink, thin straight bone line next, crescent yellow abscess between bone and a bowed-away periosteal line on its RIGHT, medial rectus muscle and globe farther RIGHT. Label crescent '骨膜下積液'. Thick arrow toward RIGHT labelled '內直肌與眼球向外推移'. Top label '由內側到外側的概念位置圖'. Do not place pus within sinus or between muscle and globe. Right three cards exact '常繼發篩竇炎', '內側 extraconal 最常見', 'CT：沿骨壁透鏡狀積液，可有周邊強化'. Bottom caution '屬眶隔後感染；須評估視力、眶尖與顱內併發症'. Footer '概念示意｜待醫師覆核'. No staging table, no treatment thresholds, no slogans.

EDIT:
Edit only presentation of previous infographic. Replace every transparent black or distressed background area with a perfectly solid opaque white background, including entire title area, gutters and edges. Keep title and all text legible navy. Replace small fake CT scan icon in bottom-right CT card with simple flat teal scanner icon. Retain all medical text and the central layered illustration unchanged. Clean publication ready rectangular canvas, no transparency, no distressed texture.
```

## 醫師覆核

- [ ] 文字及醫學內容
- [ ] 解剖與影像示意
- [ ] 是否需要此概念圖
