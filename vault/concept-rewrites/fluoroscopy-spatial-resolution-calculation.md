---
source_concept: fluoroscopy-spatial-resolution-calculation
source_sha256: 5a888ef210c08e7e91a52a95c720a7eb0e8a781d4eefcc07208e755782266140
publish: false
review_status: needs-physician-review
name: Digital Imaging Spatial Resolution Calculation (FOV/Matrix)
subspecialty:
  - Physics
---

# Digital Imaging Spatial Resolution Calculation (FOV/Matrix)

原始概念：[[concepts/fluoroscopy-spatial-resolution-calculation]]

> [!warning] 教學改寫草稿・待醫師覆核
> 本次沿用原稿引用，未逐項重新查證。下方來源文字所載的既往查證日期屬原稿記錄，不代表本次重新讀過來源。只借用先建立問題、再逐步解釋的教學方法，不將醫學內容歸於李宏毅。

## 先算一個 pixel 多寬，再算一組線對要多寬

這題需要的量不是單條線，而是 line pair：一亮一暗。先把 FOV 分給矩陣中的像素，再以 Nyquist 的每線對至少兩個像素，換成 lp/mm。這也是公式中「2」的來源。[^1]

## 用原題完整走一次

FOV 30 cm 要先換成 300 mm；1024×1024 是二維矩陣，但沿其中一條邊計算時使用 1024：

- Pixel size＝FOV／matrix＝300／1024 ≈ 0.293 mm。
- Nyquist limiting resolution＝1／(2×pixel size)＝1／(2×0.293) ≈ 1.71 lp/mm。

原選項約 1.72 lp/mm（D）對應此結果，差異為題目近似。若誤用 1／pixel size，就漏掉線對中的另一半，會高估一倍；若未把 cm 轉成 mm，則連單位都錯位。[^1]

## 這個數字回答的是取樣上限

Nyquist 的原稿表述是取樣頻率至少為最高空間頻率兩倍，以避免 aliasing。影像上的兩 pixel／line pair 是取樣框架，不等同現場真正量到的解析度。焦點大小、幾何放大、散射及偵測器 MTF，仍可能讓實際可辨認的細節低於此上限。[^1]

在 DR、CR、flat-panel 系統，偵測器元素 del／pixel 的取樣間距也提供這個限制。原來源把數位系統較大 dynamic range、劑量效率與 PACS 整合作為整體優勢，但這些優勢不會取消取樣限制；原摘要也提 MTF／DQE 的實務影響。[^2]

## 改設定時，分清理論像素與硬體限制

公式上，縮小 FOV 或增加 matrix 使 pixel 變小、Nyquist 上限提高；原稿提醒雜訊、劑量與計算負擔也會改變。這是以實際取樣尺度改變為前提的說明，不能把顯示矩陣增大直接等同偵測器真正解析度改善。[^1][^2]

## 待核對：保持物理量的界限

原文把「空間解析度由 pixel 間距決定」及「MTF／DQE 限制」合併概括，應分開取樣極限、MTF 表現與 DQE 的角色；本次保留原概念但不把 DQE 當成另一個 lp/mm 公式。兩點 Nyquist 條件也不等同所有相位與雜訊下都能清楚看見線對。公式與原例已算得一致，來源尚未重讀。

## 回顧

FOV 先換 mm，除矩陣得 pixel，再以 1／(2×pixel) 得 lp/mm。最後加上一句「這是取樣上限」，才能把算對的數字放回正確意義。[^1][^2]

## 原有考點（原樣保留）

原考點保留供比對；若與上方待核對區相關，仍待醫師與原始來源覆核。

> [!note] 考點：FOV 30cm、matrix 1024x1024，系統理論上解析度不超過多少lp/mm？
> **約 1.72 lp/mm（D）**——pixel size = 300 mm/1024 ≈ 0.293 mm；極限解析度 = 1/(2×0.293 mm) ≈ 1.71 lp/mm（Nyquist：1 line pair 需 2 pixel）。[^1]

## 原有參考來源（原樣保留）

[^1]: 官方 2020 詳解；Ref: Bushberg JT, et al. *The Essential Physics of Medical Imaging*, 3rd ed., 2011, p.299（題目所引；accessed 2026-07-03）——**pixel size = FOV/matrix**；**極限空間解析度(lp/mm) = 1/(2×pixel size)**（Nyquist 抽樣定理：分辨一組 line pair 需 2 個 pixel 寬度）。範例 FOV 30 cm、matrix 1024 → 0.293 mm → ~1.71 lp/mm，計算經逐步覆核無誤。
[^2]: **Tier 1** Körner M, Weber CH, Wirth S, et al. *Advances in digital radiography: physical principles and system overview*. RadioGraphics 2007;27(3):675-86（據 PubMed，DOI [10.1148/rg.273065075](https://doi.org/10.1148/rg.273065075)；Review；實際查證 accessed 2026-07-04）——數位放射攝影已取代 screen-film；概述各偵測器/讀出技術、**影像品質準則（空間解析度由偵測器元素/pixel 間距決定）**、劑量議題與 PACS 整合；數位系統之更大 dynamic range 與劑量效率；**取樣 pixel 間距設定 Nyquist 極限解析度上限（實際尚受 MTF/DQE 限制）**。佐證 FOV/matrix→pixel→Nyquist(1/(2×pixel)) 之解析度框架與其實務限制。原「官方/教科書」弱來源已由本次 RadioGraphics DOI Tier 1 查核升級。

## 原有題目（原樣保留）

> [!question]- 若一透視攝影設備設定的可視照野大小(FOV)為30cm，且影像成像矩陣(imaging matrix)為1024x1024，則該系統理論上解析度不超過多少lp/mm？ (2020-415)
> **約 1.72 lp/mm（D）**——pixel size ≈ 0.293 mm，極限解析度 = 1/(2×0.293 mm) ≈ 1.71 lp/mm。[^1]

## 考題

```dataview
list from #交換 where contains(concepts, "fluoroscopy-spatial-resolution-calculation")
```
