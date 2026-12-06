---
name: Gradient Echo — Superior Hemorrhage Detection
subspecialty:
  - NR
  - Physics
source_concept: "[[concepts/gre-hemorrhage-detection]]"
source_sha256: 466506d874a0b7da008e4f17c050d15c36cefe5831444fab82cae2138ced46d7
publish: false
review_status: needs-physician-review
---

# Gradient Echo — Superior Hemorrhage Detection

原始筆記：[[concepts/gre-hemorrhage-detection]]

> [!warning] 教學式改寫草稿・待醫師覆核
> 本文沿用原稿引用，未逐項重新查證。來源中的查閱日期與「已讀」紀錄屬原稿紀錄，不代表本輪查證。原稿疑義另列；題目與圖片保留原樣。



## 先問：為什麼同一小塊血，在 GRE 上更明顯？

學習路線是先比較回波怎麼形成，再理解局部磁場差異如何造成訊號流失，最後看 SWI 加入哪些資訊。這能解釋 GRE／SWI 為什麼適合偵測微出血，也能避免把每個黑點都叫血。[^1][^2]

## 第一步：回波形成方式決定哪些去相位被補償

SE／TSE 使用 **180° RF 重聚脈衝**；GRE 以梯度反轉形成回波，沒有這個180°重聚。局部靜態磁場不均引起的去相位，在 GRE 不能以相同方式補償，因此帶有 **T2*** 衰減。[^1][^3]

原引用將 T2* 描述為自旋－自旋弛豫與磁場不均造成的橫向磁化衰減共同結果。它又寫「T2*僅見於GRE」；這是序列對比的簡化措辭，不能將物理弛豫本身限定為只存在於某個序列，需核對原文語境。[^3]

## 第二步：血產物讓局部磁場不均更顯著

原稿列 deoxyhemoglobin、ferritin、hemosiderin，以及細胞內 methemoglobin 為順磁性血產物相關成分。它們造成局部 susceptibility 差異，去相位沒有被180°重聚補回，於是 GRE 出現明顯低訊號與 **blooming**。SE／TSE 對靜態不均的重聚使這種效果較弱，慢性 hemosiderin 因此較不顯。[^1][^2]

Blooming 讓小出血看起來比實際大，提升偵測，但也會高估病灶尺寸。這是對磁化率的敏感，不代表所有病程、所有血產物一定呈同一外觀。[^1][^2]

## 第三步：SWI 不只是一張更黑的 GRE

原稿定義 SWI 為 **3D高解析、velocity-corrected GRE**，結合 magnitude 與 phase 資訊，再用 high-pass filter 等後處理加強 susceptibility 對比。原稿稱其對微出血較一般 GRE 敏感、甚至「最敏感」；效能仍取決於序列與比較條件，不宜跨所有設定做無條件排名。[^2][^3]

血產物與鈣化在 GRE 都可能低訊號、blooming；SWI phase 可利用順磁與反磁性方向差別輔助區分。但相位正負／顏色方向依製造商慣例，不能背成所有機器固定「亮就是血、暗就是鈣」。[^2][^3]

## 第四步：參數與用途放在同一個物理框架

原稿以**低翻轉角、長TE、長TR**使 GRE 偏 T2* 加權。T2*對比除出血、鈣化與鐵沉積外，還用於：[^3]

- **SWI**：利用血／鐵／鈣的磁化率差異。
- **灌流MRI**：gadolinium 通過微血管造成訊號下降。
- **BOLD功能性MRI**：以BOLD效應取得功能性對比。
- **鐵過載影像**：利用含鐵相關T2*變化。

## 實際判讀：找血，也要找假象

原稿列 GRE／SWI 的情境包括 CAA、高血壓微出血、DAI、海綿狀血管瘤與出血性轉移，既看偵測也看分布。腱鞘巨細胞瘤的 hemosiderin 是同一物理考點，可對照 [[concepts/giant-cell-tumor-tendon-sheath]]。[^2][^3]

顱底與氣骨界面也會產生強 susceptibility 偽影，因此「低訊號＋blooming＝血」只是原稿開頭的簡化，不能當等號。要一起看位置、相位慣例及其他序列；SE／TSE較不敏感也不表示它們沒有其他判讀價值。[^2]

## 回顧

**GRE無180°重聚 → 靜態磁場不均的去相位保留下來 → 血產物更容易blooming。** SWI再加入相位及後處理，提高微小磁化率病灶可見度；代價是尺寸放大與界面偽影也更明顯。

## 原稿考點提醒（保留原文）

> [!note] 考點：何種MR波序對顱內出血性病灶偵測效率較佳？
> **Gradient echo（GRE，C）**——GRE 無 180° 重聚脈衝，對磁化率效應（出血代謝物之順磁性）較敏感，偵測出血病灶效率優於 SE/TSE（SWI 以 GRE 為基礎更敏感）。[^1][^2]

### 參考來源（原定義保留）

[^1]: 官方 2020 詳解；Ref: MRI in Practice, Ch.2, p.34（題目所引）——GRE 波序無 180° 重聚脈衝、對磁場不均勻（出血之順磁性代謝物）較敏感，偵測顱內出血優於 SE/TSE。此物理原理與下述一手來源一致。
[^2]: *Susceptibility weighted imaging*. Radiopaedia.org, rID-13858, DOI 10.53347/rID-13858（輔助來源）——SWI 為對「扭曲局部磁場之化合物」特別敏感之 MRI 序列，利於偵測**血產物、鈣化**；為 **3D 高解析、velocity-corrected gradient-echo** 序列，利用**相位 + 強度** + 後處理；順磁性化合物含 **deoxyhemoglobin、ferritin、hemosiderin**。
[^3]: **Tier 1（開放取用）** Chavhan GB, Babyn PS, Thomas B, Shroff MM, Haacke EM. *Principles, techniques, and applications of T2\*-based MR imaging and its special applications*. RadioGraphics 2009;29(5):1433-1449（據 PubMed，DOI [10.1148/rg.295095034](https://doi.org/10.1148/rg.295095034)，PMC2799958，實際查證 accessed 2026-07-03）——**T2\* relaxation ＝自旋-自旋弛豫＋磁場不均勻所致橫向磁化衰減，「僅見於 GRE」，因 SE 之 180° 脈衝消除磁場不均勻造成的橫向弛豫**；GRE 以低翻轉角/長 TE/長 TR 使影像偏 T2\* 加權；**T2\*-weighted GRE 用以顯示出血、鈣化、鐵沉積**；**SWI 利用相位＋T2\* 對比開發血/鐵/鈣之磁化率差異**；T2\* 基礎另用於灌注 MR、BOLD 功能性 MR、鐵過載影像。原「官方 2020 詳解（題目所引）」弱來源已由本 Tier 1 RadioGraphics 全文查核升級。

## 題目
> [!question]- 在磁振造影中，下列何種波序在針對顱內出血性病灶有較佳的偵測效率? (2020-336)
> **Gradient echo（GRE，C）**——GRE 無重聚脈衝、對磁化率效應較敏感，偵測出血病灶效率優於 SE/TSE。[^1][^2]

> [!question]- Which pulse sequence is useful to document hemosiderin content in giant cell tumor of tendon sheath? (2022-258)
> **D**——T2* gradient echo 無 180° 重聚、對 hemosiderin 順磁性造成的磁化率 blooming 最敏感，最能顯示含鐵沉積。[^3]

## 考題
```dataview
list from #交換 where contains(concepts, "gre-hemorrhage-detection")
```
