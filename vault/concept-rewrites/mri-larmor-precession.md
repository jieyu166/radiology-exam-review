---
source_concept: mri-larmor-precession
source_sha256: 2b5d40e8a4bb2d32bc0e7eadcf1fa74a2284dc4a42f96e1be3a8a45b448720e6
publish: false
review_status: needs-physician-review
name: MRI Physics — Larmor Precession Direction
subspecialty:
  - Physics
---

# MRI Physics — Larmor Precession Direction

原始概念：[[concepts/mri-larmor-precession]]

> [!warning] 教學改寫草稿・待醫師覆核
> 本次沿用原稿引用，未逐項重新查證。下方來源文字所載的既往查證日期屬原稿記錄，不代表本次重新讀過來源。只借用先建立問題、再逐步解釋的教學方法，不將醫學內容歸於李宏毅。

## 先把進動軸與磁矩向量分開

原Larmor概念是磁矩μ在外加B₀中因扭矩繞B₀軸進動；向量尖端畫圓、向量掃出圓錐。陀螺類比用來想像進動幾何，不是說原子核真的照宏觀陀螺形狀旋轉。[^1][^2][^3]

## 方程式與單位要成對讀

原寫ω₀=γB₀，並列¹H約42.58 MHz/T、1.5T約63.9 MHz、3T約127.7 MHz。後三者表達每秒週期頻率尺度；ω的角頻率符號、MHz與γ的用法在原稿混合，需要核2π定義後才作嚴格計算，不能照抄成同一單位。[^1][^2][^3]

原同核種頻率正比B₀，不同核種γ不同，所以同場強共振頻率不同。原較高場通常較高SNR，也需相應RF頻率；SNR不是Larmor比例式本身直接給的數字。[^2]

## 判圖先追B₀軸，再看圓錐

原2017-331選A為繞B₀的圓錐進動，而不是平面往返擺動或偏離B₀的路徑。原固定張角應釐清是磁矩與場軸的幾何關係，不能寫成μ和自己維持角度；順逆時針還需圖的觀察方向。[^1]

RF在適當Larmor頻率產生共振激發／翻轉，是選頻選層基礎；原也提淨磁化沿B₀、核種磁偶極矩與自旋關係，整體向量與單核進動不應混成同一箭頭。[^2][^3]

## 待核對：角頻率與MHz混用

原把ω稱角頻率卻用MHz、把42.58 MHz/T當同一γ，缺2π說明，是必須核正的單位問題。原「與μ固定夾角」指涉不清；本篇沒有附原方向圖，不能重新認證A的視角。RF必須完全等於單點頻率、奇數質子／中子核說法等均是原簡化模型，未新增精細核物理主張。

## 回顧

幾何是μ繞B₀，數值是頻率與B₀成正比；計算前先分ω與f及相應γ單位。[^1][^2]

## 原有考點（原樣保留）

原考點保留供比對；若與上方待核對區相關，仍待醫師與原始來源覆核。

> [!note] 考點：磁矩向量的進動(precession)方向應選擇圖中何者?
> **選項 A**——呈現與 μ 向量固定夾角、環繞 B₀ 軸的圓錐狀進動路徑，符合「陀螺般錐狀擺動」之物理定義（非平面擺動、非偏離 B₀ 軸）。[^1][^2]

## 原有參考來源（原樣保留）

[^1]: 官方 2017 詳解；Ref: Magnetic Resonance Imaging: Physical Principles and Sequence Design, 1999, p.3-4（題目所引）——Larmor 方程式 ω₀=γB₀ 描述磁矩進動頻率；外加磁場使原子核產生二次自旋/搖擺，進動路徑呈圓形如陀螺般錐狀擺動環繞主磁場。
[^2]: Weerakkody Y, et al. *Larmor frequency*. Radiopaedia, rID-5855, DOI 10.53347/rID-5855（輔助來源）——Larmor/precessional frequency＝**質子磁矩繞外加磁場 B₀ 進動之速率**；**頻率正比於 B₀ 強度（ω₀=γB₀）**；奇數質子/中子核具磁偶極矩而進動。佐證磁矩繞 B₀ 圓錐進動與頻率-場強關係。
[^3]: **Tier 1** Plewes DB, Kucharczyk W. *Physics of MRI: a primer*. J Magn Reson Imaging 2012;35(5):1038-54（據 PubMed，DOI [10.1002/jmri.23642](https://doi.org/10.1002/jmri.23642)；Review；基於 ISMRM「MR Physics for Clinicians」課程；實際查證 accessed 2026-07-04）——以直觀非數學模型自核自旋物理起：**外加 B₀ 中核磁矩因扭矩而繞 B₀ 軸進動（precession），進動角頻率 ω₀=γB₀（Larmor），γ 為旋磁比（¹H ≈42.58 MHz/T）**；淨磁化向量沿 B₀；**RF 脈衝於 Larmor 頻率共振方能激發翻轉**；續述 NMR 弛豫、Fourier transform 與影像形成、磁場梯度空間編碼、基本脈衝序列與對比。佐證磁矩繞 B₀ 圓錐進動、ω₀∝B₀ 與共振條件。原「官方/Radiopaedia」弱來源已由本次 PubMed DOI Tier 1 查核升級。

## 原有題目（原樣保留）

> [!question]- Larmor equation 表示 magnetic moment vector 的 precession frequency 與外加磁場的關係如下 ω₀=γB₀，請於下圖選擇 precession 的方向為何 (2017-331)
> **選項 A**——呈現與 μ 向量固定夾角、環繞 B₀ 軸的圓錐狀進動路徑，符合陀螺般錐狀擺動之物理定義。[^1][^2]

## 考題

```dataview
list from #交換 where contains(concepts, "mri-larmor-precession")
```
