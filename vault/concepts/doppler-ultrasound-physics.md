---
concepts:
  - doppler-ultrasound-physics
name: Doppler Ultrasound — Sensitivity to Doppler Shift
subspecialty:
  - US
  - Physics
aliases:
  - Doppler shift sensitivity
  - Doppler angle
  - operating frequency Doppler
  - 都卜勒頻移敏感度
dateRev: 2026-07-03
---

# doppler-ultrasound-physics

> [!info] Summary 圖・待醫師覆核
> ![[summary-graphics/images/remaining-other-doppler-ultrasound-physics-v1.png]]
> [[summary-graphics/images/remaining-other-doppler-ultrasound-physics-v1.png|開啟原尺寸圖片]] · [[summary-graphics/briefs/remaining-other-doppler-ultrasound-physics|圖稿與覆核紀錄]]
> 教學示意，待醫師覆核。

**都卜勒頻移（Doppler shift）與操作頻率（operating/transmitted frequency f₀）成正比——依都卜勒方程式 Δf = 2f₀(v/c)cosθ，提高 f₀ 直接增加偵測到的頻移量，是增加系統對頻移敏感度最直接有效的方法。** 判讀分水嶺：**Δf ∝ f₀（操作頻率）→ 提高 f₀ 增 Δf；都卜勒角 θ 越接近 90°、cosθ→0 頻移越小（理想 θ<60°）；重新定位 sample volume、改變 sample gate 大小屬影像/訊號優化，非直接增加頻移物理量。**

## Summary
- **都卜勒方程式**：**Δf = 2f₀(v/c)·cosθ**（f₀＝操作/發射頻率、v＝血流速度、c＝聲速、θ＝聲束與血流夾角）。[^1][^2]
- **提高操作頻率（f₀）**：**Δf 與 f₀ 成正比** → 直接增加頻移，是增加系統對都卜勒頻移敏感度**最直接**的方法。[^1][^2]
- **都卜勒角 θ**：cosθ 隨角度增加而變小（**θ→90°、cosθ→0，頻移消失**）；理想都卜勒角應**盡量小（<60°）**。[^1][^2]
- **其他選項**：重新定位 sample volume（影響取樣位置）、改變 sample gate 大小（影響空間解析/訊號強度）——**非直接增加頻移量**。[^1]

## 放射科醫師影像判讀重點
- **角度校正**：keep θ<60°；θ=90° 時無頻移（血管垂直聲束會「消失」），需調整探頭/轉向。[^2]
- **頻率取捨**：f₀↑ → 頻移↑ + 空間解析↑，但**穿透↓、易 aliasing**（需提高 PRF/scale）。[^2]
- **正/負頻移**：反射體朝探頭＝正頻移（received>emitted）、遠離＝負頻移——判血流方向。[^2]
- **敏感度優化**：欲增頻移敏感度優先調 f₀ 與角度，而非 gate/位置。[^1]
- **技術參數（慢流判讀）**：**frequency、gain、wall filter、scale/PRF** 之調校對正確判斷血管通暢或血栓（尤其慢流血管）至關重要；濾波過高會濾掉慢流訊號。[^3]
- **假影查證**：Doppler 訊號源可為血流/運動/假影；**假影可由不典型頻譜波形辨識**；**aliasing（超過 Nyquist 極限＝PRF/2 時發生）可快速標示狹窄/AVF 之高速噴流**——提高 PRF/scale、降 f₀、移基線可緩解。[^3]
- **陷阱**：增大都卜勒角反而降頻移（cosθ 變小），勿誤以為「增角＝增敏」。[^1]

## 臨床重點（5 句）
1. **方程式**：Δf = 2f₀(v/c)cosθ。[^1][^2]
2. **f₀↑ → Δf↑**：最直接增敏感度。[^1][^2]
3. **角度**：θ<60° 佳，θ=90° 無頻移。[^1][^2]
4. **取捨**：f₀↑ 穿透↓、易 aliasing。[^2]
5. **方向**：正/負頻移判血流方向。[^2]

> [!note] 考點：何者最可能增加系統對都卜勒頻移的敏感度?
> **Increasing the operating frequency（C）**——依都卜勒方程式，頻移與操作頻率成正比。增加都卜勒角度反使 cosθ 變小、降低頻移；重新定位 sample volume、改變 sample gate 大小非直接增加頻移的方法。[^1][^2]

### 參考來源
[^1]: 官方 2017 詳解；Ref: Sonography Exam Review: Physics, Abdomen, OB/GYN, 2nd ed., p.76（題目所引）——都卜勒方程式 Δf=2f₀v·cosθ/c；提高操作頻率直接增加頻移敏感度；增加角度使 cosθ 變小反而降低頻移。
[^2]: *Doppler shift*. Radiopaedia.org, rID-25283, DOI 10.53347/rID-25283（輔助來源）——Doppler shift＝反射體相對探頭運動致頻率改變（朝向＝正頻移、遠離＝負頻移）；**方程式 ΔF = 2f₀(v/c)cos(θ)**（f₀ 發射頻率、v 速度、c 聲速、θ 聲束與血流夾角）；頻移大小受角度影響。
[^3]: **Tier 1** Rubens DJ, Bhatt S, Nedelka S, Cullinan J. *Doppler artifacts and pitfalls*. Radiol Clin North Am 2006;44(6):805-835（據 PubMed，DOI [10.1016/j.rcl.2006.10.014](https://doi.org/10.1016/j.rcl.2006.10.014)，實際查證 accessed 2026-07-03）——須理解產生 Doppler 訊號之因素（血流/運動/假影）；假影可由不典型頻譜波形查證；**aliasing（快速偵測狹窄/AVF）、twinkle artifact（辨識結石）為有用診斷假影**；須注意 **frequency、gain、filter、scale** 等技術參數方能正確判斷血管通暢或血栓（尤其慢流血管）。原「官方/Radiopaedia」弱來源已由本次 Tier 1 綜述查核升級。

## 題目
> [!question]- Which of the following will most likely increase the system's sensitivity of the Doppler shifts? (2017-269)
> **Increasing the operating frequency（C）**——依都卜勒方程式 Δf=2f₀v·cosθ/c，頻移與操作頻率成正比。增加都卜勒角度反使頻移降低（cosθ 變小）；重新定位 sample volume、改變 sample gate 大小非直接增加頻移的方法。[^1][^2]

## 考題
```dataview
list from #交換 where contains(concepts, "doppler-ultrasound-physics")
```
