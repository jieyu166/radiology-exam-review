---
source_concept: mammography-physics
source_sha256: 3b341649bef7b442492dc74a6d9071488f41f6950b918124984d57ed9bda3bab
publish: false
review_status: needs-physician-review
name: Mammography Physics (Dose, kVp, Anode/Filter, Magnification)
subspecialty:
  - Breast
  - Physics
---

# Mammography Physics (Dose, kVp, Anode/Filter, Magnification)

原始概念：[[concepts/mammography-physics]]

> [!warning] 教學改寫草稿・待醫師覆核
> 本次沿用原稿引用，未逐項重新查證。下方來源文字所載的既往查證日期屬原稿記錄，不代表本次重新讀過來源。只借用先建立問題、再逐步解釋的教學方法，不將醫學內容歸於李宏毅。

## 先分能譜、幾何與偵測器三個問題

乳攝軟組織對比、幾何放大與像素解析度是不同層次。原低 kVp 約 25–35 提升軟組織對比，Mo 約 25–28、Rh 約 30–35；「Rh 80–100 kVp」不符合原乳攝題目範圍。數位 window／level 可調顯示對比，卻不能取消取得時的能譜與品質要求。[^1][^3]

## Target/filter 需讓有用能量留下

原有效組合列 Mo/Mo、Mo/Rh、Rh/Rh、W/Rh、W/Ag；厚或緻密乳房以較穿透的組合考量。Rh/Mo 不適當，原解釋 Mo K-edge 約 20 keV 以上會衰減 Rh 特徵線 20.3、22.7 keV，濾掉需要的射束。原「Mo/Mo 最常用」、傳統 screen-film 幾乎皆 Mo，要保留歷史設備範圍。[^1][^2][^3]

## 放大率先算距離，不靠猜圖

Magnification=SID/SOD；物件剛好在焦點與接收器中間，SOD=SID/2，所以倍率 2，不是 1.4。原臨床放大 1.5–2.0，用 0.1 mm 小焦點降低幾何模糊，仍需壓迫板但不用 grid。2018-016 說和 contact 模式一樣用大焦點，原選 D 為錯。[^1][^4]

原數位系統受像素限制，limiting resolution 約 5–10 lp/mm；0.1 mm pixel 對應約 5 lp/mm。這是取樣尺度的原說明，不能僅靠幾何放大就假定所有細節都能恢復。MLO 原幾何約 45°，源在內上、接收器外下。[^1]

## 劑量與數位優勢要連同條件讀

原數位 MGD 約 2 mGy／曝光，薄乳一般低於厚乳；數位相較 screen-film 多相近或更低，不支持「數位必較高」。原數位後處理讓靶材／追求最低束能的重要性相對下降，不是變成不重要。[^1][^3]

## 待核對：歷史設備與概略數值

Mo/Mo 最常用、數位不高於 screen-film、MGD 約 2 mGy、固定 45° 皆需器材／厚度／協定語境，不可當今日全設備規格。像素推估的限制解析度不等同完整系統 MTF；來源只核標題／摘要而稱數值為標準，本次未把未讀全文升級為已驗證。

## 回顧

能譜問對比與穿透，SID/SOD 問放大，小焦點與像素問模糊及取樣；最後才在可接受品質下比較劑量。[^1][^2][^4]

## 原有考點（原樣保留）

原考點保留供比對；若與上方待核對區相關，仍待醫師與原始來源覆核。

> [!note] 考點：何者「非」關於乳房攝影的敘述?
> **「數位乳房攝影劑量高於 film-screen」錯誤**——數位劑量與傳統相近或更低。低 kVp 對比較高、傳統film-screen幾乎皆用鉬陽極、數位可用window/level調整對比皆正確。[^3]

> [!note] 考點
> 乳攝用**低 kVp(25–35)**——「銠 80–100 kVp」**錯誤**;物件置正中間放大率＝**2**(非 1.4)。Mo/Mo 最常用、MGD ~2 mGy、薄乳劑量低、放大用小焦點皆正確。[^1]

> [!note] 考點：何者「非」數位乳攝的 target/filter 組合?
> **Rh/Mo（銠陽極＋鉬濾片）非有效組合**——Mo 濾片 K-edge 以上會衰減 Rh 陽極特徵 X 光（20.3、22.7 keV）。Mo/Mo、W/Ag、W/Rh 皆為常用組合。[^2]

## 原有參考來源（原樣保留）

[^2]: 官方 2017 詳解；Bushberg JT et al. The Essential Physics of Medical Imaging, 3rd ed., pp.244-246：數位乳攝 target/filter 組合（Mo/Mo、Mo/Rh、Rh/Rh、W/Rh、W/Ag）;Rh/Mo 無效（Mo 濾片 K-edge ~20 keV 以上衰減 Rh 特徵 X 光 20.3/22.7 keV）。
[^1]: AAPM/RSNA 乳房攝影物理 tutorials（標題/範圍實際查證 accessed 2026-06-20;全文需訂閱,下列為標準乳攝物理數值,主題涵蓋於這兩篇權威 tutorial）：Mahesh M. *AAPM/RSNA Physics Tutorial for Residents: Digital Mammography — An Overview*. RadioGraphics. 2004;24(6). doi:10.1148/rg.246045102（數位乳攝物理、平均腺體劑量、偵測器/解析度）;Villafana T. *Generators, X-ray Tubes, and Exposure Geometry in Mammography*. RadioGraphics. 1990;10(3). doi:10.1148/radiographics.10.3.2343172（摘要明列 target/filter 組合、focal spot、曝光幾何/放大率）。要點：低 kVp（Mo ~25–28、Rh ~30–35,非 80–100）、Mo/Mo 最常用而緻密乳改 Mo/Rh、Rh/Rh、數位 MGD ~2 mGy、放大率＝SID/SOD（正中間＝2）、放大用 0.1 mm 小焦點、數位 limiting resolution ~5–10 lp/mm。
[^3]: 官方2016詳解；*Making the Diagnosis: A Practical Guide to Breast Imaging*, p.21（題目所引）——低kVp提升對比；傳統film-screen攝影幾乎全用鉬陽極（較低能量光譜）；數位乳攝可用window/level調整對比使靶材/最低能量目標重要性降低；數位乳攝劑量並未高於film-screen攝影。
[^4]: Bushberg JT et al. *The Essential Physics of Medical Imaging*, 3rd Ed., Lippincott Williams & Wilkins, 2011, p.257-258（2018 交換考題詳解 p.255 引用；Tier 2 教科書）。乳房放大攝影：臨床放大倍率1.5-2.0、需使用壓迫板、不使用鉛柵(grid)、使用小焦斑(small focal spot, 0.1mm)以減幾何模糊（非大焦斑）。

## 原有題目（原樣保留）

> [!question]- 下列關於乳房攝影之放大攝影技術(magnification)敘述何者錯誤? (2018-016)
> **與一般攝影模式(contact mammography)相同，使用大焦斑(large focal spot)（D）**——放大攝影應使用**小焦斑(small focal spot, 0.1 mm)**以減少幾何模糊。臨床放大倍率1.5-2.0(A對)、需使用壓迫板(B對)、不使用鉛柵grid(C對)皆為正確描述。[^4]

## 考題

```dataview
list from #交換 where contains(concepts, "mammography-physics")
```
