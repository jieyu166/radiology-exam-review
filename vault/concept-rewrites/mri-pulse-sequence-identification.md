---
source_concept: mri-pulse-sequence-identification
source_sha256: ae22d32142fbf29a6f35f42d1e75912cb607e02759eb33e8d3ad18fc3ff9b12b
publish: false
review_status: needs-physician-review
name: MRI Pulse Sequence Identification — RF Pulse Diagrams
subspecialty:
  - Physics
---

# MRI Pulse Sequence Identification — RF Pulse Diagrams

原始概念：[[concepts/mri-pulse-sequence-identification]]

> [!warning] 教學改寫草稿・待醫師覆核
> 本次沿用原稿引用，未逐項重新查證。下方來源文字所載的既往查證日期屬原稿記錄，不代表本次重新讀過來源。只借用先建立問題、再逐步解釋的教學方法，不將醫學內容歸於李宏毅。

## 先找RF重聚脈衝，再看echo如何形成

原基本RF圖辨識：重複α、無180°重聚，配梯度反轉形成echo，為GRE；90°後一個180°為SE，多個重聚形成echo train為FSE／TSE。這是原理圖判讀，不必由小翻轉角一項就推所有現代序列。[^1][^2]

## 三種圖像對照

| 原圖 | Echo來源與用途 |
|---|---|
| GRE，α常10–80°、<90° | 梯度反轉，常短TR快速；T2*／磁化率敏感，原用dynamic、血管、SWI |
| SE，90°＋180° | RF重聚靜態不均勻造成的去相位，原與T2而非T2*比較 |
| FSE，90°＋多個180° | 一TR取得多echo填不同phase rows；ETL增可加速但T2 blur增加，常用高解析T2 |

2017-089原B為GRE；2017-090原A為spin echo、具FSE型態。[^1]

## T2*敏感帶來線索也帶來假影

GRE無該180°RF補償，原對血／鈣敏感、氣骨界面假影較多，相關 [[concepts/gre-hemorrhage-detection]]。原GRE大α偏T1、小α偏PD／T2*；仍須合TR、TE及具體序列，不能只看α定權重。[^2][^3]

## 待核對：梯度不等同激發、SE不一定是T2加權

原[^2]「用梯度場產生橫向磁化」與正文RF激發／梯度重聚概念混淆，需核原句。SE抵消靜態去相位不表示所有SE影像都T2-weighted；GRE也不必然低SNR或永遠α<90，現代FSE重聚角可否變動需完整來源。本文只保留基本圖模型，未將其升級為所有序列的硬規則。

## 回顧

先辨echo來自RF或梯度，再數一TR內echo train，最後用TR／TE／α讀權重；不要把序列家族名直接當影像對比名。[^1][^3]

## 原有考點（原樣保留）

原考點保留供比對；若與上方待核對區相關，仍待醫師與原始來源覆核。

> [!note] 考點：依RF脈衝圖形判讀MRI序列
> - 僅見重複 **α° 小翻轉角**脈衝、無 180° 重聚 → **Gradient echo**。[^1][^2]
> - 見 **90° + 多個 180°** 重聚脈衝序列 → **Spin echo（Fast Spin Echo 型態）**。[^1]

## 原有參考來源（原樣保留）

[^1]: 官方 2017 詳解；Ref: IMAIOS e-MRI, MRI Sequences: Gradient Echo / Fast Spin Echo（題目所引；accessed 2026-07-03）——GRE 以重複可變小翻轉角(α°)激發、無 RF 重聚、靠梯度反轉產生回訊；SE 以 90°+180° 重聚產生回訊，FSE 於同一 TR 接續多個 180° 產多回訊加速。
[^2]: Gaillard F, et al. *Gradient echo sequences*. Radiopaedia, rID-18339, DOI 10.53347/rID-18339（輔助來源）——GRE 與 spin-echo 之兩大差異：**用梯度場產生橫向磁化**、**翻轉角 <90°**（SE 約 90°，GRE 常 10-80°，以 α 表示）；佐證以「翻轉角 + 有無 180° 重聚」辨識序列。
[^3]: **Tier 1** Plewes DB, Kucharczyk W. *Physics of MRI: a primer*. J Magn Reson Imaging 2012;35(5):1038-54（據 PubMed，DOI [10.1002/jmri.23642](https://doi.org/10.1002/jmri.23642)；Review；基於 ISMRM「MR Physics for Clinicians」課程；實際查證 accessed 2026-07-04）——闡述基本脈衝序列與影像對比之形成：**spin echo 以 90° 激發 + 180° 重聚脈衝重新聚相、抵消靜磁場不均勻之去相位而得真 T2（非 T2\*）；gradient echo 以梯度反轉重聚、可用 <90° 翻轉角縮短 TR 但保留 T2\* 敏感度**；並涵蓋 NMR 弛豫、Fourier transform、梯度空間編碼與 TR/TE/翻轉角對對比之影響。佐證以「有無 180° RF 重聚 + 翻轉角」辨識序列與 T2 vs T2\* 之差異。原「官方/Radiopaedia」弱來源已由本次 PubMed DOI Tier 1 查核升級。

## 原有題目（原樣保留）

> [!question]- 請問下圖RF pulse給予方式屬於何種MRI sequence? (α°重複脈衝、無180度重聚) (2017-089)
> **Gradient echo（B）**——僅見重複可變小翻轉角(α°)脈衝、無 180° 重聚脈衝，回訊靠梯度反轉產生。[^1][^2]

> [!question]- 請問下圖RF pulse給予方式屬於何種MRI sequence? (90°+多個180°脈衝序列) (2017-090)
> **Spin echo（A，Fast Spin Echo 型態）**——90° 激發後接續多個 180° 重聚脈衝，各自產生回訊填入 k-space 不同列。[^1]

## 考題

```dataview
list from #交換 where contains(concepts, "mri-pulse-sequence-identification")
```
