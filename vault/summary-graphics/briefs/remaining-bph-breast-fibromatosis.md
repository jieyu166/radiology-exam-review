---
publish: false
source_concept: breast-fibromatosis
source_sha256: 7ea63ec043a573061cb81c2b806d0ee57cf5dbe4bbfb62b4ea82a982e1275f80
status: image-generated-needs-physician-review
---

# 乳房纖維瘤病

![[summary-graphics/images/remaining-bph-breast-fibromatosis-v1.png]]

> [!warning] 待醫師覆核
> AI 概念示意，非真實病例影像。本輪僅建立本機審核稿。

來源概念：[[concepts/breast-fibromatosis]]

相關題目：[[2017-270]]

## 圖中文字與來源

- 可為深部不規則毛刺狀腫塊，須評估胸壁筋膜關係。[^1]
- US可呈不規則低回音，可能有後方聲影。[^1]
- 局部侵犯、可能復發而無遠端轉移能力；影像酷似乳癌，需病理對照。[^1]

[^1]: 原概念筆記既有引用；本輪於 2026-09-09 再核對 [乳房纖維瘤病 相關來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC10030809/)。來源支持核心示意，未追加原文以外數字。

## 視覺 QA

已視覺檢查：深部位置與毛刺形態清楚，影像符號非假掃描；附加非醫學裝飾標語。待醫師覆核。

## 完整 imagegen prompt

```text
Create a clean white opaque 16:9 Traditional Chinese radiology concept infographic navy/teal. Title '乳房纖維瘤病 Fibromatosis'. Main simplified sagittal breast schematic shows irregular stellate fibrous mass at deep breast adjacent to pectoral fascia, label '深部腫塊與胸壁筋膜關係'. Two visual cards of flat lesion outlines: '乳攝：不規則毛刺狀腫塊' and 'US：不規則低回音，可伴後方聲影'. Bottom band exact '局部侵犯、可能復發；無遠端轉移能力'. Important caution '影像可酷似乳癌，須病理與影像對照'. Footer '概念示意｜待醫師覆核'. No real/fake scans, no extra clinical claims, no percentages, no treatment.
```

## 醫師覆核

- [ ] 文字及醫學內容
- [ ] 解剖與影像示意
- [ ] 是否需要此概念圖
