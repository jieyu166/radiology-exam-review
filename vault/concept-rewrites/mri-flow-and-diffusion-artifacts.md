---
source_concept: mri-flow-and-diffusion-artifacts
source_sha256: bb22ceeac77ab6d111ad8cf6ba37704ac53b22ae0dac54c0c90ae237ebaa9c82
publish: false
review_status: needs-physician-review
name: MRI Diffusion Artifacts & Flow-Related Enhancement
subspecialty:
  - Physics
---

# MRI Diffusion Artifacts & Flow-Related Enhancement

原始概念：[[concepts/mri-flow-and-diffusion-artifacts]]

> [!warning] 教學改寫草稿・待醫師覆核
> 本次沿用原稿引用，未逐項重新查證。下方來源文字所載的既往查證日期屬原稿記錄，不代表本次重新讀過來源。只借用先建立問題、再逐步解釋的教學方法，不將醫學內容歸於李宏毅。

## DWI假影與流入增強先分成兩個問題

原DWI常見eddy current、motion、ghosting；前者影響梯度與幾何，後兩者造成動作或訊號錯位。Flow-related enhancement則是血流進切面後相對背景較亮，是TOF成像原理，不應全部當同一種假影。[^1][^2]

## DWI三種假影由成因連到外觀

強擴散梯度切換在鄰近導體誘發eddy currents，可造成shear、stretch等扭曲。原長TE與強梯度使DWI對頭動敏感；ghosting則k-space不一致／錯位重建出重複影像。原把三者共同歸長掃描時間過於簡化，仍需分別追原因。[^1]

原對策列次級補償線圈／預失真梯度校正eddy current，動作可心電／呼吸導航或parallel imaging縮短擷取；這些只是原方法列表，不保證每種序列與假影都適用。[^1]

## 流入亮度來自血液與靜止背景的飽和差

新流入血液未受先前RF飽和，較已飽和背景亮，through-plane flow較明顯。原三個影響量是TR、flip angle、slice thickness，另與流速相關；所以題意不是任選一項說無影響。[^2]

原以TR≈切厚／速度表達更新時間：太短血未完全換出，太長背景不夠飽和；薄片／快流原FRE更明顯。原flip angle越大越亮但flow ghost增加、偏T1，這個單調關係需條件限制，不能當所有血流的最佳化公式。[^2]

## 待核對：最佳TR與flip angle不是通用定律

切厚／流速只保留原更新概念，尚未核流向、速度分布及飽和條件；angle與流速並非可無限增加就一定更好。DWI假影都源自強梯度／長時間的統一解釋及各對策，原未逐項配來源。本文保留原技術概念，不新增序列參數處方。

## 回顧

DWI先辨幾何扭曲、動作或重複訊號；TOF則看流入更新與背景飽和，再討論TR、角度與切厚。[^1][^2]

## 原有參考來源（原樣保留）

[^1]: *J Magn Reson Imaging*. 2006 Sep;24(3):478-88（2018 交換考題詳解 p.61 引用；Tier 1）。Diffusion MRI 常見偽影含渦電流、動作偽影、鬼影。
[^2]: *Magnetic Resonance Imaging - E-Book: Physical and Biological Principles*, p.334（2018 交換考題詳解 p.62 引用；Tier 3 教科書）。Flow-related enhancement 受 TR 長短、flip angle 大小、slice thickness 厚薄共同影響。

## 考題

```dataview
list from #交換 where contains(concepts, "mri-flow-and-diffusion-artifacts")
```
