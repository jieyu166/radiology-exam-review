---
source_concept: doppler-ultrasound-physics
source_sha256: 78eb7d681040a4e471dfa678264bbf4e1300df722ff9737980aef5ec2fbdbbf5
publish: false
review_status: needs-physician-review
name: Doppler Ultrasound — Sensitivity to Doppler Shift
subspecialty:
  - US
  - Physics
---

# Doppler Ultrasound — Sensitivity to Doppler Shift

原始概念：[[concepts/doppler-ultrasound-physics]]

> [!warning] 教學改寫草稿・待醫師覆核
> 本次沿用原稿引用，未逐項重新查證。下方來源文字所載的既往查證日期屬原稿記錄，不代表本次重新讀過來源。只借用先建立問題、再逐步解釋的教學方法，不將醫學內容歸於李宏毅。

## 操作頻率變高，為何同一血流的頻移也變大？

Δf = 2f₀(v/c)cosθ。其他條件固定時，f₀ 越高，Δf 越大；因此原題選增加 operating frequency。先把「增加頻移物理量」與「改善取樣品質」分開，便能理解為何改 sample gate 或位置不是同樣的答案。[^1][^2]

## 第一步：公式同時告訴你方向與角度限制

朝探頭移動時接收頻率高於發射、為正頻移；遠離則為負。θ 接近 90° 時 cosθ 接近零，理想式沒有頻移，需改探頭或轉向；原稿以盡量小、<60° 作為角度校正方向。[^2]

## 第二步：提高頻率不是毫無代價

原稿列 f₀ 提高可增加頻移並改善細節，但穿透較差，固定 PRF 下也較容易 aliasing。Sample volume 位置影響量哪裡，gate 大小影響取樣範圍、空間解析及訊號強度；它們重要，卻不直接改同一速度／角度的頻移公式。[^1][^2]

## 第三步：真血流、運動與假影需一起考慮

Frequency、gain、wall filter 與 PRF／scale 是慢流通暢或血栓評估的重要設定，filter 太高可把慢流濾掉。原稿用不典型 spectral waveform 協助查證假影；aliasing 在頻移超過 Nyquist＝PRF/2 時發生，可提示狹窄／AVF 的高速噴流，twinkle 則可幫助找結石。[^3]

## 待核對與回顧：顯示改善不一定改變 Nyquist 限制

原稿列提高 PRF、降低 f₀、移 baseline 緩解 aliasing；移 baseline 與改變實際取樣頻率不同，需核對雙向顯示範圍，不能聲稱它提高真實 Nyquist 上限。提高 f₀ 增頻移也不等於在所有深度都提高可偵測性，仍有穿透與雜訊取捨。[^1][^2][^3]

## 原有考點（原樣保留）

原考點保留供比對；若與上方待核對區相關，仍待醫師與原始來源覆核。

> [!note] 考點：何者最可能增加系統對都卜勒頻移的敏感度?
> **Increasing the operating frequency（C）**——依都卜勒方程式，頻移與操作頻率成正比。增加都卜勒角度反使 cosθ 變小、降低頻移；重新定位 sample volume、改變 sample gate 大小非直接增加頻移的方法。[^1][^2]

## 原有參考來源（原樣保留）

[^1]: 官方 2017 詳解；Ref: Sonography Exam Review: Physics, Abdomen, OB/GYN, 2nd ed., p.76（題目所引）——都卜勒方程式 Δf=2f₀v·cosθ/c；提高操作頻率直接增加頻移敏感度；增加角度使 cosθ 變小反而降低頻移。
[^2]: *Doppler shift*. Radiopaedia.org, rID-25283, DOI 10.53347/rID-25283（輔助來源）——Doppler shift＝反射體相對探頭運動致頻率改變（朝向＝正頻移、遠離＝負頻移）；**方程式 ΔF = 2f₀(v/c)cos(θ)**（f₀ 發射頻率、v 速度、c 聲速、θ 聲束與血流夾角）；頻移大小受角度影響。
[^3]: **Tier 1** Rubens DJ, Bhatt S, Nedelka S, Cullinan J. *Doppler artifacts and pitfalls*. Radiol Clin North Am 2006;44(6):805-835（據 PubMed，DOI [10.1016/j.rcl.2006.10.014](https://doi.org/10.1016/j.rcl.2006.10.014)，實際查證 accessed 2026-07-03）——須理解產生 Doppler 訊號之因素（血流/運動/假影）；假影可由不典型頻譜波形查證；**aliasing（快速偵測狹窄/AVF）、twinkle artifact（辨識結石）為有用診斷假影**；須注意 **frequency、gain、filter、scale** 等技術參數方能正確判斷血管通暢或血栓（尤其慢流血管）。原「官方/Radiopaedia」弱來源已由本次 Tier 1 綜述查核升級。

## 原有題目（原樣保留）

> [!question]- Which of the following will most likely increase the system's sensitivity of the Doppler shifts? (2017-269)
> **Increasing the operating frequency（C）**——依都卜勒方程式 Δf=2f₀v·cosθ/c，頻移與操作頻率成正比。增加都卜勒角度反使頻移降低（cosθ 變小）；重新定位 sample volume、改變 sample gate 大小非直接增加頻移的方法。[^1][^2]

## 考題

```dataview
list from #交換 where contains(concepts, "doppler-ultrasound-physics")
```
