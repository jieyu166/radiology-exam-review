---
concepts:
  - automatic-exposure-control
name: Automatic Exposure Control (AEC)
subspecialty:
  - Physics
aliases:
  - Automatic exposure control
  - AEC
  - Phototimer
  - Tube current modulation
  - Automatic tube current modulation
  - 自動曝光控制
dateRev: 2026-12-05
---

# automatic-exposure-control

**自動曝光控制（AEC）＝放射攝影與乳房攝影中，偵檢器收到預設輻射量就自動終止曝露，使不同體型、密度的病人都得到一致的影像訊號；CT 對應的概念是管電流調變（tube current modulation，角度／z 軸），依身體各部位厚度與衰減調整 mA 以維持接近恆定的雜訊。分水嶺：調變的好處來自「衰減不對稱、沿 z 軸變化大」的部位（肩、骨盆、胸腹交界），頭部截面較對稱，角度調變的空間較小。**

## Summary
- **功能**：AEC 在偵測到預設輻射量時自動終止曝露，不論病人體型與密度都能提供一致的光學密度／訊雜比，並減少技術員不經意過度曝露造成的 dose creep。[^1]
- **元件**：第一代 AEC 為 phototimer，現已大多被游離腔（ionization chamber）取代；偵檢器收到預定訊號即代表影像接收器已充分曝露。[^1]
- **偵檢器位置**：放射攝影的 AEC 裝在影像接收器前方；乳房攝影則裝在接收器下方，因低能量射束下若放在前方會在影像上留下 AEC 元件的影子。[^1]
- **CT 對應技術**：管電流調變依身體不同厚度調整 X 光管電流，維持接近恆定的訊雜比、避免過量劑量，概念類比於放射攝影 AEC。[^2][^3]
- **CT AEC 的設定方式**：依廠牌可用標準差、noise index、quality reference mAs 或 reference image 設定目標影像品質。[^4]

## 放射科醫師實務重點
- **胸部 X 光三個游離腔**：左、右、中央各一；擺位時左右腔應在兩側肺野後方、中央腔在脊柱後方。[^1] 胸部攝影技術見 [[chest-radiography-technique]]。
- **角度（x-y）調變**：機架旋轉時依不同角度的厚度與衰減調整管電流（如胸部 CT 的肩部）；可依正面＋側面兩張定位片預先計算，或依前 180°／360° 的衰減即時調整。[^2][^4]
- **z 軸調變**：檢查床移動時依部位衰減差異調整，例如由低衰減的胸部進入高衰減的上腹部；依定位片預先計算。[^2][^4]
- **ECG 時間調變**：回溯式心電圖閘控心臟 CT 只在關鍵心動週期給滿管電流，以降低劑量。[^2]
- **頭部 vs 軀幹**：側向投影通常比前後投影衰減更大，在肩部、骨盆等不對稱部位特別明顯（相較於頭部）。[^4] 角度調變文獻報告的 mAs 下降約 15–50%（研究涵蓋頭、肩、胸、腹、骨盆、膝），兒童平均約 22%。[^3]
- **擺位陷阱**：CT 病人未置中時，bow-tie filter 衰減不當會使影像較雜，最厚的部位應大致置於掃描視野中央；極大體型病人訊號不足時雜訊與電子雜訊疊加，可提高 kVp 改善。[^3]
- **相關觀念**：透視的對應機制為 automatic brightness control，見 [[fluoroscopy-radiation-safety]]；乳房攝影見 [[mammography-physics]]。[^1]

## 臨床重點（5 句）
- 多偵檢器 CT 時代病人輻射曝露成為放射科醫師的關切重點，AEC 是降低病人劑量的主要技術之一。[^4]
- 管電流調變的目的是不論病人衰減特性都維持一致影像品質，並藉此降低劑量。[^3]
- AEC 也能避免技術員手動設定造成的過度曝露（dose creep），讓不同病人的曝露條件較客觀一致。[^1]
- 判讀醫師需會看 CT 主機上的劑量參數（如 CTDIvol、DLP、實際 mAs）以了解 AEC 實際作用，劑量參考值見 [[radiation-dose-reference]]。[^4]
- 臨床上要配合正確置中與定位片，否則 AEC 的調變計算會偏差，影響雜訊與劑量。[^3]

### 參考來源
[^1]: Radiopaedia: *Automatic exposure control*, last revised 7 Jun 2024（實際查證 accessed 2026-12-05）：AEC 用於放射攝影與乳房攝影，達預設輻射量自動終止曝露；一致 OD/SNR；減少 dose creep；phototimer 已大多由游離腔取代；放射攝影裝於接收器前、乳房攝影裝於下方；胸部三游離腔與擺位；相關原理為透視 ABC 與 CT 管電流調變。
[^2]: Radiopaedia: *Tube current modulation*, last revised 12 Apr 2025（實際查證 accessed 2026-12-05）：管電流調變維持近恆定 SNR、避免過量劑量，類比放射攝影 AEC；角度調變（兩張定位片預算或依前 180°／360° 即時調整）、z 軸調變（胸部到上腹部）、ECG 時間調變。
[^3]: Kalra MK, Maher MM, Toth TL, et al. Techniques and Applications of Automatic Tube Current Modulation for CT. Radiology 2004;233(3):649-657. doi:10.1148/radiol.2333031150（全文已讀，accessed 2026-12-05）：目的為不論衰減特性維持一致影像品質以降劑量；角度調變研究 mAs 下降 15–50%（含頭部等六部位）、兒童平均 22.3%；未置中致 bow-tie filter 衰減不當而雜訊增加；極大體型可提高 kVp。
[^4]: Lee CH, Goo JM, Ye HJ, et al. Radiation Dose Modulation Techniques in the Multidetector CT Era: From Basics to Practice. RadioGraphics 2008;28(5):1451-1459. doi:10.1148/rg.285075075（全文已讀，accessed 2026-12-05）：AEC 為 MDCT 降劑量方法；以標準差、noise index、reference mAs、reference image 運作；z 軸 AEC 依定位片；側向較前後衰減大，於肩、骨盆等不對稱部位較頭部明顯；主機劑量參數判讀。

## 題目
> [!question]- 關於自動曝光控制（AEC），哪一項錯誤？(2024-189)
> 「一般常用於頭部電腦斷層」錯誤，此為依出題來源（The Essential Physics for Medical Imaging, p.312）的答案；本卡讀到的來源未明說頭部 CT 不用 AEC，僅指出頭部截面較對稱、側向與前後衰減差異小於肩部與骨盆，調變效益較小。[^4] AEC 提供客觀一致的曝露條件、主要元件為游離腔正確[^1]；CT 管電流調變依厚度變化調整，常用於腹部等軀幹檢查正確。[^2][^4]

## 考題
```dataview
list from #交換 where contains(concepts, "automatic-exposure-control")
```
