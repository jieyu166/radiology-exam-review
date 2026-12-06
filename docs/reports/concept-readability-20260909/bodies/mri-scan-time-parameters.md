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
