---
publish: false
source_concept: spinal-meningocele
source_sha256: a7fdc9521d2fc460030250ee0f9ec94864aedf80a5cd23032a1cf60cbbfb83dd
status: image-generated-needs-physician-review
---

# 脊膜膨出 Spinal meningocele

![[summary-graphics/images/remaining-bph-spinal-meningocele-v1.png]]

> [!warning] 待醫師覆核
> AI 概念示意，非真實病例影像。本輪僅建立本機審核稿。

來源概念：[[concepts/spinal-meningocele]]

相關題目：[[2022-449]]

## 圖中文字與來源

- 單純後方型為皮膚覆蓋的脊膜與 CSF 囊經後方骨性缺損疝出。[^1]
- 單純型囊內無 neural placode；MRI 仍須檢查內容物與 tethered cord 等合併異常。[^1]

[^1]: 原概念筆記既有引用；本輪於 2026-09-09 再核對 [脊膜膨出 Spinal meningocele 相關來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC7218201/)。來源支持核心示意，未追加原文以外數字。

## 視覺 QA

已視覺核對：神經組織留在椎管內、藍色囊與 CSF 相通且由皮膚覆蓋，前後標示正確。後方骨性缺損引線落在缺口骨緣，屬抽象層次示意，非完整椎骨剖面。

## 完整 imagegen prompt

```text
Create a clean Traditional Chinese radiology education infographic, landscape 16:9, white background navy title teal panels, large readable exact text. Title「脊膜膨出 Spinal meningocele」. Focus simple posterior meningocele. Left 60% a clearly abstract sagittal layered schematic (not MRI): anterior on LEFT, posterior RIGHT. Vertical spinal canal blue CSF with narrow yellow spinal cord staying inside canal. A blue CSF-filled sac continuous with canal extends rightward through a small gap in posterior bony boundary into subcutaneous tissue, outer skin covers sac completely. Neural cord must NEVER enter sac. Label 「腦脊髓液 CSF」「脊膜囊」「皮膚覆蓋」「後方骨性缺損」 with clear short noncrossing lines. Right three cards exact text: 「核心：脊膜＋CSF 疝出」「單純型囊內無 neural placode」「MRI：確認囊內容物與合併 tethered cord」. Bottom note 「示意聚焦單純後方型；實際仍須檢查神經組織與合併異常」. Footer 「概念示意｜待醫師覆核」. No fake clinical MRI, no patient, no extra anatomy, no additional claims.
```

## 醫師覆核

- [ ] 文字及醫學內容
- [ ] 解剖與影像示意
- [ ] 是否需要此概念圖
