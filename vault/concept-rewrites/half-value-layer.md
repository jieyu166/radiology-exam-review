---
source_concept: half-value-layer
source_sha256: 3770944e21aa5be21de8550e074c162590426178b3c837999f1f352e8018a82a
publish: false
review_status: needs-physician-review
name: Half-Value Layer (HVL)
subspecialty:
  - Physics
---

# Half-Value Layer (HVL)

原始概念：[[concepts/half-value-layer]]

> [!warning] 教學改寫草稿・待醫師覆核
> 本次沿用原稿引用，未逐項重新查證。下方來源文字所載的既往查證日期屬原稿記錄，不代表本次重新讀過來源。只借用先建立問題、再逐步解釋的教學方法，不將醫學內容歸於李宏毅。

## 先分清厚度與時間

Half-value layer（HVL）是讓射束 air kerma 降到一半的吸收物厚度，用來描述束質／穿透力；半衰期則是時間。原稿診斷 X 光與乳攝多以 mm Al 表示 HVL，讀數字前要保留吸收材料，而不是只記「毫米」。[^1][^2][^3]

## 單能例題：每層再乘二分之一

原單能窄束關係 I＝I₀e^(−μx)，令 I／I₀＝1/2，即 HVL＝0.693／μ。通過 n 個固定 HVL，穿透分率為 2^(−n)：1 層 50%、2 層 25%、3 層 12.5%、4 層 6.25%、5 層 3.125%（約 3.1／3%）、6 層約 1.6%、7 層約 0.8%。[^1][^2][^3]

所以原 2017-213 的五層不是 50%；原答案鍵曾 B 後改 D??，本稿保留警示並依原公式算得 D 約 3%。計算相符不等於已重新核准官方答案。[^1]

## 為何量測要避開散射？

窄束幾何較能量到直接射束衰減；寬束散射進入偵測器，會高估穿透、低估衰減。原稿因此以準直與拉開偵測器距離說明品保量測幾何。吸收與散射共同影響衰減，也與束能量及吸收體原子序相關。[^2][^3]

## 多能 X 光：下一個半值厚度可能不同

多能束低能光子先被濾掉，產生 beam hardening，後續 HVL 可逐次增大。加鋁／銅濾片降低強度、增加 HVL，原稿連到降低皮膚曝露及 homogeneity coefficient 所描述的單能程度；它不是把單能固定厚度公式不加條件套到所有臨床射束。[^2][^3]

## 待核對：單位、法規與濾片效果的條件

原稿「HVL 以 mm Al 量測」是診斷領域常用材料，不是所有 X／γ 射束只能使用鋁。原文「改善影像品質」須依影像任務及設備條件核對，不能由 HVL 增加單獨保證。乳攝／診斷機法定最低 HVL 屬地區與設備規範，本次未查法規或新增門檻；單能計算與多能連續 HVL 的差異已保留。

## 回顧

HVL 是厚度、描述束質。單能五層算 2⁻⁵＝3.125%；真實多能射束則須再考慮濾片、束硬化與量測幾何。[^1][^2][^3]

## 原有考點（原樣保留）

原考點保留供比對；若與上方待核對區相關，仍待醫師與原始來源覆核。

> [!warning] 答案鍵存疑
> 官方原標 **B（50%）後改註「D??」**;依物理 **5 HVL 穿透＝(1/2)⁵≈3.1%≈3%（D）** 才正確,圖示亦為 5 層→3.1%。本卡採 **D**,B 應為筆誤。

> [!note] 考點：單能光子束經 5 個 HVL 後穿透比例?
> **約 3%（D）**——(1/2)⁵＝3.125%。1 HVL=50%、5 HVL≈3.1%。[^1]

## 原有參考來源（原樣保留）

[^1]: 官方 2017 詳解；Bushberg JT et al. The Essential Physics of Medical Imaging, 3rd ed., p.49：HVL＝使 air kerma 減半之厚度（mm Al）;n 個 HVL 後穿透＝(1/2)ⁿ;5 HVL≈3.1%。
[^2]: Murphy A, et al. *Half-value layer*. Radiopaedia, rID-22271, DOI 10.53347/rID-22271（輔助來源）——**HVL＝使 X/γ 射束 air kerma 減半之物質厚度**；單能束 **HVL ＝ 0.693 / μ**（由 Beer-Lambert 導出），最準確於 narrow-beam 幾何量測；**多能束因 beam hardening 使每層 HVL 依序增大**——佐證定義與單能束 (1/2)ⁿ 衰減。
[^3]: **Tier 1** McKetty MH. *The AAPM/RSNA physics tutorial for residents. X-ray attenuation*. RadioGraphics 1998;18(1):151-63（據 PubMed，DOI [10.1148/radiographics.18.1.9460114](https://doi.org/10.1148/radiographics.18.1.9460114)；實際查證 accessed 2026-07-04）——衰減＝X 光束穿過物質強度衰減（吸收/散射），受束能量與吸收體原子序影響；**I=I₀e^(−μx)（單能束指數關係）**；**以 half-value layer（HVL）與 homogeneity coefficient 描述束之穿透力/品質**；**加濾片降束強度、增 HVL、降病人曝露、改善影像品質**——直接佐證 HVL 定義、束質意義與單能束 (1/2)ⁿ 衰減。原「官方/Radiopaedia」弱來源已由本次 RadioGraphics DOI Tier 1 查核升級。

## 原有題目（原樣保留）

> [!question]- 單能光子束在經過五個半值層 (HVL) 厚之物質後，可穿透之光子比例約為? (2017-213)
> **約 3%（D）**——(1/2)⁵≈3.1%。⚠️ 官方原標 B(50%) 後改「D??」,依物理與圖示應為 D。1 HVL=50%、5 HVL≈3.1%。[^1]

## 考題

```dataview
list from #交換 where contains(concepts, "half-value-layer")
```
