---
source_concept: "[[concepts/cardiac-ct-artifacts]]"
source_sha256: 9e0c5d1dda5c87d8a234a7a40b6088bbebe8f11bbd0cf2d250cec72570982e6e
name: Cardiac CT Artifacts & Image Quality
subspecialty:
  - CV
  - Physics
publish: false
review_status: needs-physician-review
---

# Cardiac CT Artifacts & Image Quality

原始筆記：[[concepts/cardiac-ct-artifacts]]

> [!info] 教學式改寫草稿・待醫師覆核
> 本文沿用原稿引用與考題，未逐項重新查證；下列來源中的既有「accessed／實際查證」日期屬原稿紀錄，不代表本輪已開啟。此次僅重整與忠實改寫，不新增醫學來源。

## 先回答：暗帶、顆粒和拼接條紋，成因相同嗎？

先依位置與外觀分類，再對應修正方法。原稿三個重點是**高密度旁硬化條紋、低光子量noise、多slab接縫的強化差異**；把原因認錯，就可能調錯參數。[^1][^2]

## 第一步：高密度旁條紋看beam hardening

鈣化斑塊、支架或高濃度心腔對比旁的暗／亮紋，原稿歸beam-hardening／streak。對策列**增kVp、beam filtration、雙能量high-keV虛擬單能影像、iterative reconstruction**；原文亦將blooming改善並列，其與其他物理成因的界線需核對。[^1][^2]

原跨部位例子是後顱窩兩岩骨間dark band：低能光子被優先吸收，能譜改變；可用 **calibration correction＋iterative beam-hardening correction**。它示範同一物理可在不同位置出現。[^3]

## 第二步：整體顆粒感看quantum mottle

原稿低光子量造成noise，考題主要演算法為**iterative reconstruction**；亦可增mAs／kVp／層厚、用較不銳利kernel。原題將FBP、adaptive filtration、partial scanning列非降噪主力，其概括用語需核對具體實作。[^1]

## 第三步：規律拼接界線看slab／banding

原稿此型是多slab掃描期間對比強化隨時間改變，接縫形成橫向條帶；不是該題的beam hardening、helical模式或釓所致。它建議增加每心週期z覆蓋、減少成像心週期、維持均勻強化，而非只調tube potential。接縫異常也勿直接當狹窄或心肌病灶。[^1][^2]

## 第四步：回到「增加kVp能否處理成因」

原2018-178整理：beam hardening、metal／streak（原文含風車偽影）、quantum mottle都列高kVp可改善；**contrast變化型slab／banding不靠kVp**。這是在對照原題的成因，不代表任何規律條帶都只有一個來源。[^2]

## 回顧：位置與規律先於參數

高衰減旁條紋、整體noise、slab強化差異，各有不同對策；原岩骨暗帶例子幫助理解硬化。確認是哪一類，再選能對準原因的修正方法。[^1][^2][^3]

## 待核對區

- 原文把blooming、metal/streak、風車偽影合併討論高kVp／high-keV，需核對不同機轉；不能從高密度旁所有假影一律推成beam hardening。

- 原「adaptive filtration等非降噪主力」「規律接縫直接歸因對比變化」「與劑量無關」是題目摘要的概括，需連設備、重建與實際成因，不當作全部情境規則。

## 原稿考點（保留原文）

> [!note] 考點
> 降 beam-hardening＝**增 tube potential**;降 noise＝**iterative reconstruction**;slab/banding 成因＝**掃描期間對比變化**。[^1]

### 參考來源
[^1]: 官方 2017 詳解；RadioGraphics 2016;36:2064-2083：beam-hardening 用高 kVp/濾片/虛擬單能量;noise 用 iterative reconstruction;slab/banding 因掃描期間對比變化。
[^2]: *Artifacts at Cardiac CT: Physics and Solutions.* RadioGraphics 2016;36:page 2066（2018 交換考題詳解 p.72 引用；Tier 1）。Beam hardening、metal/streak artifact、quantum mottle 皆可由增加 tube potential 改善；slab/banding 成因為掃描期間對比劑強化變化，改善靠增加每心週期 z 覆蓋範圍/減少心週期數/維持均勻對比強化，與 tube potential 無關。
[^3]: 官方2020詳解；Ref: Bushberg JT et al., The Essential Physics of Medical Imaging, 3rd Ed., 2011, p.367-368（題目所引）；RadioGraphics 2004——後顱窩岩骨間黑色帶狀假影為beam hardening artifact，可用calibration correction + iterative beam hardening correction降低。

## 題目
> [!question]- 降低心臟 CT 的 beam-hardening artifact 用何調整? (2017-160)
> **增加 tube potential（高 kVp）**。亦可用 X 光濾片、虛擬單能量高能影像、iterative reconstruction。[^1]

> [!question]- 何種演算法可降低心臟 CT 的雜訊(noise)? (2017-161)
> **Iterative reconstruction（迭代重建）**。filtered back-projection、adaptive filtration、partial scanning 非降噪主力。[^1]

> [!question]- 心臟 CT 的 slab/banding artifact 成因? (2017-162)
> **掃描期間對比強化隨時間變化（changes in contrast enhancement over the scan duration）**。非 helical 模式、beam hardening、釓對比劑。[^1]

> [!question]- 於電腦斷層掃描影像中，造成後顱窩中岩骨(petrous bone)間的黑色帶狀假影的原因為何？(2020-414)
> **射束硬化（beam hardening，A）**。[^3]

## 考題
```dataview
list from #交換 where contains(concepts, "cardiac-ct-artifacts")
```
