---
concepts:
  - image-intensifier-brightness-gain
name: Image intensifier brightness gain
subspecialty:
  - Physics
aliases:
  - brightness gain
  - minification gain
  - flux gain
  - conversion factor
  - image intensifier
  - 影像增強管
  - 亮度增益
dateRev: 2026-12-12
---

# image-intensifier-brightness-gain

**影像增強管的總亮度增益（brightness gain）＝ minification gain × flux gain，兩個來源互不相干；minification gain 是「輸入面積 ÷ 輸出面積」，不是直徑比。** 解題分水嶺：看到輸入、輸出螢幕的「直徑」，先平方成面積比，再乘上 flux gain；只用直徑比（例如 6/0.5 = 12）就會算錯。現代規格則多用 conversion factor（輸出亮度 ÷ 入射曝露率）而不是 brightness gain。

## Summary
- **brightness gain 的組成**：由兩個互不相干的來源構成，總增益等於 flux gain 乘以 minification gain。[^1][^2]
- **minification gain**：輸入面積與輸出面積的比值；因為光電子數量不變、擠進較小的輸出螢幕，單位面積電子數增加，影像變亮，但不改善統計品質、也不改變對比。[^1][^2]
- **flux gain**：輸出 phosphor 產生的光子數相對於輸入 phosphor 產生的光子數；來自光電子被加速到較高能量。RadioGraphics 舉例每個輸入光子約產生 100 個輸出光子（flux gain 約 100）。[^1][^2]
- **conversion factor**：輸出亮度（cd/m²）除以入射曝露率，單位 (cd/m²)/(mR/sec)；現代增強管多用它來標示規格。典型 23 cm 增強管約 200，數值上大約是 brightness gain 的 1%。[^1]
- **老化與劑量**：phosphor 老化使 brightness gain 與 conversion factor 下降，空間與對比解析度逐漸變差，病人劑量上升。[^1]
- **電子放大（magnification mode）**：使用較小的輸入視野時，影像較暗，自動曝光控制會提高曝露補償，皮膚入射劑量隨之上升。[^1][^3]

## 公式與計算
### 核心公式
- **total brightness gain＝ minification gain × flux gain。**[^1][^2]
- **minification gain＝（輸入螢幕直徑 ÷ 輸出螢幕直徑）²＝輸入面積 ÷ 輸出面積。**RadioGraphics 以面積定義，並以 22 cm 輸入視野（約 380 cm²）與 2 cm 輸出窗（約 3.14 cm²）為例，minification gain 約 120，乘上 flux gain 約 100 得到 brightness gain 約 12,000。[^1]
- **conversion factor＝輸出亮度 ÷ 入射曝露率**；ICRU 建議以它取代以 Patterson B-2 螢幕為參考的舊式 brightness gain 定義，因為 B-2 螢幕難以重現。[^1]

### 本題型的算法（2025-386）
- 輸入 6 inch、輸出 0.5 inch：直徑比 12，面積比（minification gain）＝ 12² ＝ 144。
- flux gain 50：brightness gain ＝ 144 × 50 ＝ **7200**。
- 常見錯誤：把直徑比 12 直接當成 minification gain（12 × 50 ＝ 600），或把面積比誤算成其他值而掉進 5200／6200／8200 這類干擾選項。這是依公式推算的結果，書中的出處是 minification gain 的面積定義（見上）。[^1][^2]

### 增強管的鏈：x 光到光到電子到光
- 輸入 phosphor（現代多為 CsI:Na）把 x 光轉成光；photocathode（SbCs₃）把光轉成光電子；電極加速並聚焦光電子；輸出 phosphor（約 P20，ZnCdS:Ag）再把電子轉成光。[^1]
- RadioGraphics 給的數量級：60 keV 的 x 光子在 CsI:Na 約產生 2,600 個光子，約 1,600 個抵達 photocathode；光電子數量在管內不增加，只有速度增加；輸出 phosphor 每個 25 keV 光電子約產生 2,000 個光子。[^1]
- Radiopaedia 的概述與 RadioGraphics 一致：brightness gain 是 minification gain 與 flux gain（亦稱 electron gain）的乘積，minification 不改善影像品質或對比。[^2]

### 放大模式與劑量
- Core Radiology：視野縮小為一半（例如 10 cm 變 5 cm）時，縮小的視野投影到整個輸出 phosphor，影像暗為 4 倍，自動曝光控制會把皮膚曝露提高 4 倍；把曝光面積從 10 cm 縮到 7 cm，入射 air kerma 約增為 2 倍。[^3]
- Wang & Blackburn：放大倍率加倍時，為維持相同雜訊，劑量變為 4 倍；越小的視野、越高的放大、病人劑量越高；放大模式同時提高空間解析度（增強管約 4–6 lp/mm）。[^1]
- STATdx 的介入放射安全 topic：幾何放大與電子放大通常都會增加劑量，電子放大增加的程度較幾何放大小；降劑量要限制放大並準直。[^4]

> [!warning] 直徑比不是面積比
> minification gain 是面積比。看到「輸入 6 inch、輸出 0.5 inch」不能直接用 6/0.5 = 12；要平方成 144 再乘 flux gain。若題目直接給面積，就不必再平方。[^1][^2]

> [!note] minification 讓影像更亮，但不增加資訊
> minification gain 只是把相同數量的光電子壓縮到較小的面積，影像變亮，但統計品質與對比都沒有改善；flux gain 則來自電子加速後在輸出 phosphor 產生更多光子。[^1][^2]

### 增強管常見偽影（附帶考點）
| 偽影 | 成因 | 備註 |
| --- | --- | --- |
| lag | 輸出 phosphor 停止激發後仍有餘輝 | 舊管約 30–40 ms，現代管約 1 ms；現代系統的 lag 多來自閉路電視而非增強管。[^1] |
| vignetting | 中心與周邊收光不均，周邊亮度下降 | 中心解析度較佳、亮度較高、扭曲較少。[^1] |
| veiling glare | x 光、電子與光的散射使輸出對比下降 | 以 contrast ratio 評估。[^1] |
| pincushion distortion | x 光束投影到彎曲的輸入面造成周邊放大差異 | 以方格影像可見。[^1] |
| S distortion | 外部電磁場影響周邊電子路徑 | 大尺寸增強管更敏感，mu-metal 屏蔽可減輕。[^1] |

## 臨床重點（5 句）
- 增強管（image intensifier）讓透視影像亮到不需暗適應即可觀看，商用 x 光系統自 1950 年代中期開始使用。[^1]
- 現代增強管的視野可達 57 cm，以金屬真空外殼包覆；它對外部磁場與電場很敏感，在磁共振設備附近使用要監控影像扭曲。[^1]
- 隨使用時間 phosphor 老化，brightness gain 下降，需要靠品質管制計畫（空間解析度、低對比解析度、入射曝露率）在臨床影像受影響前偵測。[^1]
- 連續透視的皮膚劑量率約 10–30 mGy/min；聯邦規定的入射 air kerma 上限為 100 mGy/min，高劑量模式搭配警示可到 200 mGy/min，在高劑量模式最大允許速率下約 10 分鐘就可累積 2 Gy，大體型病人更容易有皮膚傷害。[^3]
- 降低劑量的做法包括拉遠光源到皮膚距離、增加濾過、小兒可移除 grid（代價是散射增加）、移動 beam 分散劑量；放大則會增加劑量。[^3]

### 參考來源
[^1]: **Tier 1** Wang J, Blackburn TJ. The AAPM/RSNA Physics Tutorial for Residents: X-ray Image Intensifiers for Fluoroscopy. RadioGraphics 2000;20(5):1471-1477. DOI 10.1148/radiographics.20.5.g00se181471（經 pubs.rsna.org 全文實際查證 accessed 2026-12-12）：brightness gain 的兩個來源與定義、minification gain 以面積比、flux gain、conversion factor 與其 1% 關係、22 cm 輸入／2 cm 輸出的計算例（約 120 × 100 ≈ 12,000）、放大模式與劑量、各種偽影、品質管制。
[^2]: **Tier 2** Radiopaedia: Image intensifier（Gain and conversion factor 一節）. Radiopaedia.org（經 Chrome 實際查證 accessed 2026-12-12；本次讀到的頁面文字未顯示 rID 與最後修訂日）：brightness gain 為 minification gain 與 flux gain（electron gain）之乘積；minification gain＝輸入與輸出 phosphor 面積比，不改善影像品質與對比；conversion factor＝輸出亮度 ÷ 入射曝露率。
[^3]: **Tier 1** Shi J, Sun EX, Mandell JC. Imaging Physics（Fluoroscopy physics）. In: Sun EX, Shi J, Mandell JC. Core Radiology: A Visual Approach to Diagnostic Imaging, 2nd ed., Ch. 15, p. 1209（本機 PDF「Core Radiology 2nd - Ob, NM, Physics」）（accessed 2026-12-12）：電子放大使影像變暗並使皮膚曝露增為 4 倍、透視技術與劑量上限（100／200 mGy/min）、降低劑量的方法。
[^4]: **Tier 1** Davis C, Wible BC. Radiation Safety. STATdx（Interventional Radiology／Procedures／General Principles）, Last updated 06/28/22（app.statdx.com 頁面全文已讀，實際查證 accessed 2026-12-12；STATdx 沒有影像增強管或 brightness gain 的 topic，此 topic 只支撐放大與劑量的關係）：幾何與電子放大增加劑量，電子放大增加較少。

## 題目
> [!question]- 輸入螢幕 6 inch、輸出螢幕 0.5 inch、flux gain 50 倍的影像增強管，brightness gain 是多少？(2025-386)
> 7200。minification gain 是面積比 (6/0.5)² ＝ 144，再乘以 flux gain 50 得 7200；若只用直徑比 12 會算錯。[^1][^2]

> [!question]- 影像增強管的 minification gain 是否會改善影像的對比或統計品質？
> 不會。它只是把相同數量的光電子壓縮進較小的輸出面積，使影像更亮，不改變對比，也不改善統計品質。[^1][^2]

> [!question]- 為什麼放大模式（較小視野）會讓病人劑量增加？
> 較小的視野投影到整個輸出 phosphor 使影像變暗，自動曝光控制須提高曝露來維持亮度；視野減半時皮膚曝露約為 4 倍。[^1][^3]

## 考題
```dataview
list from #交換 where contains(concepts, "image-intensifier-brightness-gain")
```
