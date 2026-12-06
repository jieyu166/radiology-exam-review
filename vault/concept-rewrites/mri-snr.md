---
source_concept: mri-snr
source_sha256: fc031e65b5ec758b502ccef02e6f070b758a900e0bae506184e7458e3d11e2d9
publish: false
review_status: needs-physician-review
name: MRI Signal-to-Noise Ratio (Bandwidth & Parameters)
subspecialty:
  - Physics
---

# MRI Signal-to-Noise Ratio (Bandwidth & Parameters)

原始概念：[[concepts/mri-snr]]

> [!warning] 教學改寫草稿・待醫師覆核
> 本次沿用原稿引用，未逐項重新查證。下方來源文字所載的既往查證日期屬原稿記錄，不代表本次重新讀過來源。只借用先建立問題、再逐步解釋的教學方法，不將醫學內容歸於李宏毅。

## 先問固定哪些條件，再比較SNR

SNR源自RF激發後橫向磁化進動由線圈接收，取決於voxel自旋數／質子密度、B₀、線圈、取樣與序列。原bandwidth題在其他條件不變下，SNR∝1/√BW，所以頻寬減半提高√2約1.41倍，不是2倍。[^1][^4]

## 每個旋鈕都有影像代價

| 原參數變化 | 原SNR關係與取捨 |
|---|---|
| Receiver BW變窄 | SNR增加，但最短TE可拉長、chemical shift artifact加重 |
| NEX增加 | SNR∝√NEX；時間線性增加，平均加倍只√2 |
| Phase steps增加、固定voxel | 原SNR∝√steps，不能同時忽略voxel改變 |
| Voxel變大 | 原SNR線性隨volume增；增切厚／FOV或降matrix可增訊號，但犧牲解析度 |
| 場強、線圈／載入 | 改變接收訊號與噪訊條件，不只是一個固定倍率 |

原3D volume相較2D可有SNR優勢，需保留取像條件；TR／TE／flip angle也同時改對比與訊號。低SNR顆粒可能淹沒低對比病灶，不能只追數值而不看診斷任務。[^1][^3][^4]

## 3T對1.5T是原理想模型題

原模型signal∝B₀²、noise∝B₀，所以SNR∝B₀；2020-417選B，3T為1.5T的2倍。原另說線圈與載入使實務低於理論，這是原概論而非所有系統固定測值。[^2]

## 待核對：固定voxel與理想場強不能省略

增加Ny同時縮小voxel時，不能只取√Ny就宣稱SNR一定升；原[^3]有固定voxel條件，需保留。場強signal/noise冪次、3D必較高與實務必低於兩倍都需設備／序列／噪訊來源範圍。本文不將這些簡式當實際protocol精準預測。

## 回顧

BW減半是√2、NEX加倍也是√2；先固定voxel與其他參數，才知道改善SNR付出的是時間、解析度或假影。[^1][^3]

## 原有考點（原樣保留）

原考點保留供比對；若與上方待核對區相關，仍待醫師與原始來源覆核。

> [!note] 考點：bandwidth 減半,SNR 如何變化?
> **變為原來的 √2 倍**（SNR ∝ 1/√BW）。非 2 倍、非 1/2、非不變。[^1]

> [!note] 考點：3T MRI的SNR是1.5T的幾倍？
> **2倍（B）**——SNR理論上與場強(B0)成正比。[^2]

## 原有參考來源（原樣保留）

[^1]: MRI SNR 與 bandwidth（官方 2016 詳解；Hashemi, MRI: The Basics 2nd ed. p.168）：**SNR ∝ 1/√(bandwidth)**;頻寬減半 SNR 增 √2 倍;窄頻寬延長 TE、加重化學位移偽影。
[^2]: 官方2020詳解；Ref: Walter Huda, Review of radiologic physics. 4th Ed., 2016. P.206, 231（題目所引）——訊號強度與B0平方成正比、雜訊與B0線性成正比，故SNR理論上與B0成正比，3T之SNR為1.5T之2倍。
[^3]: Gaillard F, et al. *Signal-to-noise ratio (MRI)*. Radiopaedia, rID-14045, DOI 10.53347/rID-14045（輔助來源）——**MRI SNR ∝ voxel 體積、√(averages) 與 √(phase steps)**（固定 voxel），故與取像時間密切相關；3D volume 取像較 2D 增 SNR——佐證 SNR 之參數依存（頻寬亦為其中一旋鈕）。
[^4]: **Tier 1** Plewes DB, Kucharczyk W. *Physics of MRI: a primer*. J Magn Reson Imaging 2012;35(5):1038-54（據 PubMed，DOI [10.1002/jmri.23642](https://doi.org/10.1002/jmri.23642)；Review；基於 ISMRM「MR Physics for Clinicians」課程；實際查證 accessed 2026-07-04）——闡述 MR 訊號如何在掃描儀中產生與偵測、NMR 弛豫、Fourier transform 與影像形成、梯度空間編碼、脈衝序列與對比之因素；**SNR 取決於體素內自旋數（voxel 大小/質子密度）、B₀、線圈與取樣（頻寬/平均），對比與 SNR 之取捨受 TR/TE/翻轉角與序列設計影響**——佐證 SNR 之物理參數依存。原「官方/Radiopaedia」弱來源已由本次 JMRI DOI Tier 1 查核升級。

## 原有題目（原樣保留）

> [!question]- 3T MRI 的訊雜比(SNR)是1.5T MRI的幾倍？ (2020-417)
> **2倍（B）**——SNR理論上與靜磁場強度(B0)成正比。[^2]

## 考題

```dataview
list from #交換 where contains(concepts, "mri-snr")
```
