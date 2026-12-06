---
publish: false
source_concept: vascular-calcification-breast
source_sha256: 8cd66d970b4ad171e501e860cacdf7d7f9886e8f6b9ac5162bdae699450fa330
status: image-generated-needs-physician-review
---

# 乳房血管鈣化：Tram-track

![[summary-graphics/images/remaining-bph-vascular-calcification-breast-v1.png]]

> [!warning] 待醫師覆核
> AI 概念示意，非真實病例影像。本輪僅建立本機審核稿。

來源概念：[[concepts/vascular-calcification-breast]]

相關題目：原筆記未列固定題號，請由來源概念的考題區檢視。

## 圖中文字與來源

- 典型為沿血管走行的雙軌狀平行鈣化。[^1]
- 觀察兩側管壁與連續走行，不完整壁鈣化可能難辨。[^1]
- 形態不典型須完整評估，不以單一線段判定。[^1]

[^1]: 原概念筆記既有引用；本輪於 2026-09-09 再核對 [乳房血管鈣化：Tram-track 相關來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC4162401/)。來源支持核心示意，未追加原文以外數字。

## 視覺 QA

視覺檢查雙側鈣化軌道及分支走行，對照不完整壁鈣化，圖為動脈概念示意非乳攝。未含心血管處置建議，待醫師覆核。

## 完整 imagegen prompt

```text
Create clean 16:9 opaque white Traditional Chinese radiology teaching infographic navy/teal. Title '乳房血管鈣化：Tram-track'. Main left large stylized branching arterial tube with calcium represented by TWO white parallel lines on opposite walls, visible dark gray background inset; continue both parallel tracks down branch. Clearly educational diagram not actual mammogram. Caption '沿血管走行的雙軌狀平行鈣化'. Right top small enlargement '看兩側管壁與連續走行' shows two smooth parallel white tracks. Right bottom '陷阱：不完整壁鈣化可能難辨' shows incomplete broken segments along same tube, no cancer label. Bottom caution '形態不典型時須完整評估，不能只憑單一線段判定'. Footer '概念示意｜待醫師覆核'. No cardiovascular treatment or screening recommendations, no percentages, no slogans.
```

## 醫師覆核

- [ ] 文字及醫學內容
- [ ] 解剖與影像示意
- [ ] 是否需要此概念圖
