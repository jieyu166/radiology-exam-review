---
publish: false
source_concept: aortic-coarctation
source_sha256: 77436044445b92f828680a2b989a1dd48e4247dca51a30925caeb08633fbb46f
status: image-generated-needs-physician-review
---

# 主動脈縮窄：峽部定位

![[summary-graphics/images/remaining-bph-aortic-coarctation-v1.png]]

> [!warning] 待醫師覆核
> AI 概念示意，非真實病例影像。本輪僅建立本機審核稿。

來源概念：[[concepts/aortic-coarctation]]

相關題目：[[2021-153]]、[[2022-390]]

## 圖中文字與來源

- 常位於左鎖骨下動脈遠端峽部。[^1]
- 評估縮窄長度、側支及弓部／心內異常。[^1]

[^1]: 原概念筆記既有引用；本輪於 2026-09-09 再核對 [主動脈縮窄：峽部定位 相關來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC3473913/)。來源支持核心示意，未追加原文以外數字。

## 視覺 QA

已視覺檢查三條弓部分支與左鎖骨下動脈遠端短段縮窄，未把分支畫窄。文字完整，待醫師覆核。

## 完整 imagegen prompt

```text
Create clean white opaque 16:9 Traditional Chinese radiology infographic navy/teal. Title '主動脈縮窄：峽部定位'. Main simple aortic arch schematic with ascending aorta at LEFT rising, arch, descending aorta at RIGHT downward. Exactly three arch branches: first brachiocephalic at left, second left common carotid center, third left subclavian at right. Label only third '左鎖骨下動脈'. Clear SHORT narrowing in aorta JUST DISTAL to third branch, right downward proximal descending segment labelled '峽部縮窄'. Do not narrow any branch or ascending aorta. Right three cards '常在左鎖骨下動脈遠端', '評估縮窄長度與側支', '合併弓部及心內異常需一併檢查'. Bottom '超音波／CTA／MRI：依年齡與臨床問題選擇'. Footer '概念示意｜待醫師覆核'. No infant/adult type rigid dichotomy, no pressure thresholds, no real scans, no treatment.
```

## 醫師覆核

- [ ] 文字及醫學內容
- [ ] 解剖與影像示意
- [ ] 是否需要此概念圖
