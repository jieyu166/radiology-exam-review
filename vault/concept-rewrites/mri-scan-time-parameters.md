---
source_concept: mri-scan-time-parameters
source_sha256: 92901a0b811484bf2af83cfb8776d48de521fd424f8b48a0c9882bbdde01a01f
publish: false
review_status: needs-physician-review
name: MRI Scan Time — Governing Parameters
subspecialty:
  - Physics
  - MR
---

# MRI Scan Time — Governing Parameters

原始概念：[[concepts/mri-scan-time-parameters]]

> [!warning] 教學改寫草稿・待醫師覆核
> 本次沿用原稿引用，未逐項重新查證。下方來源文字所載的既往查證日期屬原稿記錄，不代表本次重新讀過來源。只借用先建立問題、再逐步解釋的教學方法，不將醫學內容歸於李宏毅。

## 先數需要重複多少次，再乘每次時間

原基本Cartesian模型 Scan time=TR×Ny×NSA／ETL。TR是重複間隔，Ny相位步數，NSA／NEX平均次數；FSE一TR取得多列，ETL放分母。這是題目固定條件公式，不是所有2D／3D、gating與重建的完整時間估算。[^1][^2]

## 為什麼相位與頻率方向不對稱

原頻率方向Nx在一次readout中採一列的點，不需每點額外TR，所以2018-343選B「frequency-encoding step」。相位方向則需重複編碼；基本SE一TR一列，FSE同一TR多echo多列，不能把兩種句子不加條件混在一起。[^1][^2]

## 加速與SNR各有代價

原Ny增加改善相位解析度但時間線性增；partial Fourier／parallel imaging減少實採Ny。ETL大、所需TR次數少。NSA增加時間線性、SNR只√NSA成長，原稱較低效率時間換SNR；臨床參數仍需依檢查品質而非固定優先序。[^1][^2]

TE影響訊號與對比但不直接出現在這個公式，不能當與TR相同的乘數；不在公式不表示在真實硬體時序完全不可能間接改變最短TR。[^2]

## 待核對：Nx與TE「無關」只限公式條件

原Nx加密不需TR、TE不影響掃描時間，必須保持其他readout／echo spacing／TR等條件，不能推成任何協定永遠無關。原ETL為number of echoes的簡寫與Ny解析度亦需固定FOV；本文不新增3D或加速系統公式。

## 回顧

原題問的是固定TR下重複次數：Ny、NSA與ETL直接控制，Nx在單次readout內；用公式時先說清楚模型。[^1][^2]

## 原有考點（原樣保留）

原考點保留供比對；若與上方待核對區相關，仍待醫師與原始來源覆核。

> [!note] 考點：何者MRI掃描參數與掃描時間「無關」？
> **Frequency-encoding step (Nx)（B）**——頻率編碼在單一讀出內完成採樣，不影響掃描時間。TR、phase-encoding step (Ny)、NEX皆直接乘入掃描時間公式。[^1]

## 原有參考來源（原樣保留）

[^1]: R. H. Hashemi, et al. *MRI the basics*, 3rd Ed., Lippincott Williams & Wilkins, 2010, p.165（2018 交換考題詳解 p.254 引用；Tier 2 教科書）。Scan time = TR·Ny·NSA/ETL；TR、phase-encoding步數Ny、NSA(NEX)皆影響掃描時間；frequency-encoding步數Nx於單一讀出內採樣完成，不影響掃描時間。
[^2]: **Tier 1** Bitar R, Leung G, Perng R, et al. *MR pulse sequences: what every radiologist wants to know but is afraid to ask*. RadioGraphics 2006;26(2):513-37（據 PubMed，DOI [10.1148/rg.262055063](https://doi.org/10.1148/rg.262055063)；Review；實際查證 accessed 2026-07-05）——闡述臨床 MR 脈衝序列與物理基礎（T1 回復、T2/T2\* 衰減、repetition time、echo time、chemical shift、對比權重）；相位編碼決定每次 TR 填一列 k-space、頻率編碼於單次讀出內採樣、echo train 與快速序列縮短取像時間——佐證掃描時間之參數依存（Ny/NSA/TR 影響、Nx 於讀出內完成而不影響、ETL 縮時）。補足原僅 Tier 2 教科書之強來源缺口。

## 原有題目（原樣保留）

> [!question]- 下列哪個MRI掃描參數與掃描時間無關? (2018-343)
> **Frequency-encoding step (Nx)（B）**——頻率編碼在單一讀出內採樣完成，不影響掃描時間。[^1]

## 考題

```dataview
list from #交換 where contains(concepts, "mri-scan-time-parameters")
```
