---
publish: false
source_concept: diastematomyelia
source_sha256: 1671c19bd5ba637a84abfaab9dda42647c39f38cc6e2d841e6f34f752f0dbe84
status: image-generated-needs-physician-review
---

# Split cord malformation：看硬膜囊分型

![[summary-graphics/images/remaining-bph-diastematomyelia-v1.png]]

> [!warning] 待醫師覆核
> AI 概念示意，非真實病例影像。本輪僅建立本機審核稿。

來源概念：[[concepts/diastematomyelia]]

相關題目：[[2022-450]]

## 圖中文字與來源

- Type I：兩個獨立硬膜囊，各含半脊髓，伴骨性／軟骨性中隔。[^1]
- Type II：單一硬膜囊內兩個半脊髓，纖維性中隔。[^1]
- MRI辨識半脊髓、硬膜囊及合併繫留；CT補充骨性中隔。[^1]

[^1]: 原概念筆記既有引用；本輪於 2026-09-09 再核對 [Split cord malformation：看硬膜囊分型 相關來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC11891551/)。來源支持核心示意，未追加原文以外數字。

## 視覺 QA

已視覺檢查：左兩個獨立囊、右單囊，兩側皆為兩個粉紅半脊髓符號。粉紅形狀為抽象符號不代表完整灰白質解剖，待醫師覆核。

## 完整 imagegen prompt

```text
Create 16:9 white opaque Traditional Chinese medical concept comparison navy teal. Title 'Split cord malformation：看硬膜囊分型'. Two large axial schematic diagrams minimal circles no vertebra required. LEFT 'Type I' shows TWO separate teal dural-sac outlines each containing ONE pink hemicord; thick tan rigid vertical bone spur separates sacs. Label '兩個獨立硬膜囊' and '骨性／軟骨性中隔'. RIGHT 'Type II' shows ONE large teal dural-sac outline containing TWO pink hemicords, small thin flexible gray fibrous band between them, NO extra separate rings around each cord. Label '單一硬膜囊' and '纖維性中隔'. Legend teal '硬膜囊' pink '半脊髓'. Bottom 'MRI：辨識半脊髓、硬膜囊及合併繫留' and 'CT：補充骨性中隔'. Footer '概念示意｜待醫師覆核'. Exactly two hemicords each panel, no added symptoms or numerical statements.
```

## 醫師覆核

- [ ] 文字及醫學內容
- [ ] 解剖與影像示意
- [ ] 是否需要此概念圖
