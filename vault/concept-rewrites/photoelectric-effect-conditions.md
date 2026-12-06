---
source_concept: photoelectric-effect-conditions
source_sha256: b24c48e3283122da14638a9e28448d353809a8decdcf3a60ad15f82f4bce150a
publish: false
review_status: needs-physician-review
name: Photoelectric Effect — Favorable Conditions
subspecialty:
  - Physics
---

# Photoelectric Effect — Favorable Conditions

原始概念：[[concepts/photoelectric-effect-conditions]]

> [!warning] 教學改寫草稿・待醫師覆核
> 本次沿用原稿引用，未逐項重新查證。下方來源文字所載的既往查證日期屬原稿記錄，不代表本次重新讀過來源。只借用先建立問題、再逐步解釋的教學方法，不將醫學內容歸於李宏毅。

## 先看光子消失，再談哪些材料更容易吸收

光電效應中，入射光子被完全吸收，打出束縛電子成 photoelectron。本篇先理解內層電子與吸收邊，再用原稿近似比例建立數字直覺，最後接到影像對比與衰減。[^1][^2]

## 內層空缺如何形成及釋放能量

原稿以 K 層等緊密束縛電子為主要考點，光子能量需達相應束縛電子條件；接近、略高於結合能時出現 K-absorption edge 的吸收變化。電子被移出後，外層填補空缺，能量以 characteristic X-ray 或 Auger electron 釋放。原題答案為內層電子，不是原子序小或能量高。[^1][^2]

## 先用倍數，再讀近似公式

原稿在適用近似下，Z 加倍吸收相關量變 8 倍，E 加倍變 1/8；這就是 Z³/E³ 的數字意義，再乘物理密度 ρ 的寫法，表示材料與能量共同影響衰減。吸收邊附近不能把這條光滑比例無條件延伸，尤其能量低於該殼層門檻時。[^1][^2]

若先記「高 Z、較低能量有利」即可，不必把公式誤當所有能量範圍的精確定律。骨中鈣與軟組織形成對比，碘 Z=53、鋇 Z=56 在其 K-edge 上方吸收增加，是原稿的應用例子。[^1]

## 再連到曝光與散射的整體架構

乳房攝影原稿以低 kVp 提升光電對比，代價是穿透下降與劑量取捨；提高 kVp，康普頓散射相對比重增加、對比下降。光電以低能量、高 Z 情境重要，原稿 Compton 主要隨電子密度、對 Z 依赖小；光電吸收也提供病人吸收劑量，和產生散射光子的 Compton 不同。鉛高 Z 的吸收則連到診斷能量範圍的屏蔽用途。[^1][^3]

衰減同時包含吸收與散射偏離原光束。原稿單能束為 I=I₀e^(−μx)，μ 是線性衰減係數、x 是厚度；來源亦提質量衰減係數。HVL 與 homogeneity coefficient 描述穿透性，原文濾片降低束強度、增加 HVL，並連到降低病人曝露與品質改善。這是較大的衰減架構，光電只是其中一部分。[^3]

## 待核對：比例的量綱與參數條件

原文將「機率」直接寫成 Z³/E³×ρ，需分清原子截面、質量或線性衰減量與適用近似；「能量愈低愈易」不能跨吸收邊無條件使用。低 kVp「一定增加劑量」、加濾片「一定改善品質」、Compton「與 Z 無關」皆須連設備、曝光控制與量測定義。原稿 K-edge 等於／略高門檻的說法保留，但未新增精確截面或其他常數。

## 回顧

先理解光子完全被吸收與內層空缺，再用高 Z、能量及密度建立方向感。最後記住：近似公式能幫助比較，但吸收邊與曝光條件仍不能省略。

## 原有考點（原樣保留）

原考點保留供比對；若與上方待核對區相關，仍待醫師與原始來源覆核。

> [!note] 考點：光電效應容易發生在什麼狀況？
> **內層電子（C）**——光電效應為光子與**內層（K 層）電子**作用之結果。原子序小、入射能量高皆非有利條件（應為**原子序大、能量低**時機率較高；機率 ∝ Z³/E³）。[^1][^2]

## 原有參考來源（原樣保留）

[^1]: **Tier 1/2** *Photoelectric effect*. Radiopaedia.org（實際查證 accessed 2026-07-03）：光子與內層電子作用、光子被完全吸收打出 photoelectron；機率最大之條件＝入射光子能量等於或略高於電子結合能（K-absorption edge）且電子束縛緊（K 層）；**機率 ∝ Z³/E³×ρ**（Z 加倍→×8）；隨 Z 增加大幅上升造就骨與軟組織之高對比；空缺由外層電子填補釋出特徵輻射或 Auger 電子。
[^2]: 官方 2020 詳解（題目所引）；原引 *Nuclear Medicine: The Requisites* 4th ed., Ch.3, 24-36——光電效應與內層電子結合能相關、原子序愈大吸收愈高、機率與光子能量約成反比（1/E³），已由 [^1] Radiopaedia 一手物理條目查核並補強 Z³/E³ 關係與影像/防護應用。
[^3]: **Tier 1** McKetty MH. *The AAPM/RSNA physics tutorial for residents. X-ray attenuation*. RadioGraphics 1998;18(1):151-63（據 PubMed，DOI [10.1148/radiographics.18.1.9460114](https://doi.org/10.1148/radiographics.18.1.9460114)；實際查證 accessed 2026-07-04）——**衰減＝X 光束穿過物質強度衰減，由吸收（光電）或偏折（散射）造成，受束能量與吸收體原子序影響**；linear/mass attenuation coefficient；**I=I₀e^(−μx)（單能束指數關係）**；以 half-value layer（HVL）與 homogeneity coefficient 描述穿透力；**加濾片降束強度、增 HVL、降病人曝露、改善影像品質**——佐證光電吸收隨低能量/高 Z 增強及其對影像對比與衰減之整體意義。原「官方/Radiopaedia」弱來源已由本次 RadioGraphics DOI Tier 1 查核升級。

## 原有題目（原樣保留）

> [!question]- 光電效應容易發生在什麼狀況? (2020-380)
> **內層電子（C）**——光電效應為光子與內層電子碰撞之結果；有利條件為**原子序大、入射能量低**（機率 ∝ Z³/E³），非原子序小或能量高。[^1][^2]

## 考題

```dataview
list from #交換 where contains(concepts, "photoelectric-effect-conditions")
```
