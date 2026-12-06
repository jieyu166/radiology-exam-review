---
publish: false
source_concept: neonatal-chylothorax
source_sha256: c71b9cf3fd614ce0b370dd504fcb5eaad1281bdd1ede3862bfc1847f3f22e51b
status: image-generated-needs-physician-review
---

# 新生兒乳糜胸

![[summary-graphics/images/remaining-bph-neonatal-chylothorax-v1.png]]

> [!warning] 待醫師覆核
> AI 概念示意，非真實病例影像。本輪僅建立本機審核稿。

來源概念：[[concepts/neonatal-chylothorax]]

相關題目：[[2016-129]]

## 圖中文字與來源

- 胸水可單側或雙側；大量時可伴肺受壓與縱隔移位。[^1]
- 診斷依胸水乳糜微粒、三酸甘油酯及細胞分析。[^1]
- 未餵奶時外觀與三酸甘油酯可能不典型，影像不能單独確診乳糜胸。[^1]

[^1]: 原概念筆記既有引用；本輪於 2026-09-09 再核對 [新生兒乳糜胸 相關來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC8483043/)。來源支持核心示意，未追加原文以外數字。

## 視覺 QA

視覺檢查積液位於肺外胸腔、受壓肺仍可辨識，文字完整；生成器附加非醫學裝飾標語，未新增醫療主張。未照原文錯誤記憶鉤畫胸管逆向流。待醫師覆核。

## 完整 imagegen prompt

```text
Create 16:9 Traditional Chinese medical infographic, white navy teal, title '新生兒乳糜胸'. Large simplified anterior chest schematic on left: intact thoracic outline, two lungs, translucent pale blue fluid filling one pleural space AROUND rather than within a small compressed ipsilateral lung, unaffected other lung pink. Label fluid '胸腔積液' and small lung '肺受壓'. Do not draw thoracic duct, catheters, real Xray. Three right cards with exact text: '影像：可單側或雙側胸水；大量時可有縱隔移位', '診斷：胸水乳糜微粒、三酸甘油酯與細胞分析', '陷阱：未餵奶時可能不乳白，三酸甘油酯也可偏低'. Bottom fullwidth caution '影像可辨胸水，不能單獨確定為乳糜胸'. Footer '概念示意｜待醫師覆核'. Small simple vial icon, no numeric cutoffs, no treatment recommendations, no claims of every case.
```

## 醫師覆核

- [ ] 文字及醫學內容
- [ ] 解剖與影像示意
- [ ] 是否需要此概念圖
