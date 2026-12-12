---
concepts:
  - diagnostic-reference-level
name: Diagnostic reference level (DRL)
subspecialty:
  - Physics
aliases:
  - DRL
  - diagnostic reference levels
  - 診斷參考水平
  - 診斷參考劑量
  - achievable dose
  - local DRL
  - national DRL
dateRev: 2026-12-12
---

# diagnostic-reference-level

**DRL 是「最佳化的調查門檻」，不是劑量限值，也不是用來判單一病人好壞的標準。** 定義上取多院「中位數」分布的第 75 百分位當 DRL；本院典型劑量（中位數）若長期高於 DRL，就要檢視設備、協定與操作；兒童要以體重／體型（如 WED）分組為主、年齡為輔，而多院資料一定會看到院內與院際的明顯變異，不可能「無顯著差異」。

## Summary
- **定義與性質**：ICRP 把 DRL 描述為協助最佳化診斷與介入檢查醫療曝露的「調查水平」，屬輔助工具，不是限值，也不可套用在單一病人或當成個別檢查的警示門檻。[^1][^2]
- **怎麼訂**：DRL 值取各院（或登錄資料）中位數分布的第 75 百分位；區域 DRL 用各國國家值的中位數；比較時用中位數而非平均，因為中位數較不受離群值影響。[^1][^2]
- **常用劑量量**：CT 用 CT dose index（CTDIvol）與 dose length product（DLP）；平片與透視用入射皮膚劑量（ESD）與 dose area product（DAP）。[^2][^3]STATdx 列出的 CT 劑量指標還包括 CTDIw、size-specific dose estimate（SSDE）與有效劑量（E）。[^7]
- **介入放射的參考水平**：STATdx 引用 Miller 等人（Radiology 2009）提出的美國介入處置初始參考水平，以各處置 air kerma 與 kerma-area product 的第 75 百分位表示，並說明個別處置劑量可因多種因素差很多，參考水平是劑量比較與品質改善的基準。[^6]
- **層級**：國家 DRL 來自多院資料可跨院比較；local DRL 來自單一院，可比較同院不同機台或房間。[^2]
- **何時檢討**：國家與區域 DRL 建議每 3–5 年修訂，或在技術、協定、影像後處理有重大改變時更早；本院調查在 CT 與介入檢查建議約每年重複，平片約每 3 年。[^1]
- **超標怎麼做**：若本院中位數多數情況都超過 DRL，應盡快調查並視需要採取矯正；同時要檢查影像品質，不是只降劑量；若遠低於國家中位數，應先確認影像品質。[^1][^2]
- **兒童**：兒童影像的輻射風險較高，因為輻射敏感性較高且預期壽命較長；DRL 應以體重與體型（如 water-equivalent diameter，WED）為主要分組依據，年齡只在過渡期作輔助。[^4]
- **多院實證**：韓國 9 所大學醫院的兒童頸部 CT 研究（1159 例）以 ICRP 方法取第 75 百分位為 local DRL，劑量指標隨年齡、體重與 WED 上升，但院內與院際都有明顯變異（例：1–4 歲組某院 CTDIvol 最大／最小比 10.7；院際 <10 kg 組 CTDIvol 最大／最小比 5.8）。[^4]
- **降低劑量的手段**：較低 kVp、自動管電壓選擇、迭代重建與新興深度學習重建；該研究中自動管電壓選擇與較低 CTDIvol 與 DLP 顯著相關（P < 0.001），而 AEC 的降低則未達顯著。[^4]

## 放射科醫師影像判讀重點
### 量測與公式
| 項目 | 內容 |
| --- | --- |
| CTDI（phantom） | 以 16 cm 與 32 cm 兩種 phantom 量測；16 cm 者劑量必較高。[^5] |
| CTDIvol | CTDIw / pitch；與掃描長度無關。[^5] |
| DLP | CTDIvol × 掃描長度（mGy·cm），是估計 CT 輻射風險的較佳指標；乘上部位別轉換係數可估有效劑量。[^5] |
| 兒童研究的換算 | 該研究的 CTDIvol 與 DLP 皆以 16 cm PMMA phantom 為基準，32 cm 的值乘以 2 換算。[^4] |
| WED | 依 AAPM TG 220 計算，以體素衰減加權反映體型，比幾何直徑更適合分組。[^4] |
| Achievable dose（AD） | 該研究定義為各院典型值的第 50 百分位；local DRL 為第 75 百分位。[^4] |

### 報告與品管要點
> [!warning] DRL 的三個常見誤用
> （1）把 DRL 當劑量限值；（2）把單一病人的劑量與 DRL 比較就判定有問題；（3）只追求低於 DRL 而不看影像品質。ICRP 與 Radiopaedia 都明確寫 DRL 不是限值、不用於個別曝露。[^1][^2]

> [!note] DRL 不等於介入後的病人追蹤門檻
> STATdx 列出的是另一組數字：介入處置若峰值皮膚劑量 > 3 Gy、reference point air kerma > 5 Gy、kerma-area product > 500 Gy·cm² 或透視時間 > 60 分鐘，應告知病人可能的皮膚副作用並安排追蹤（依當地法規與慣例）。這是針對單一病人的臨床追蹤門檻，和以多院第 75 百分位訂出、用於族群比較的 DRL 用途不同。[^6][^1]

> [!note] 另一種「參考值」寫法：教科書列出的 CTDIvol 數值
> Core Radiology 2nd ed. 的物理章節把 CTDIvol「應低於參考值」列為成人頭部 75 mGy（16 cm phantom）、成人腹部 25 mGy（32 cm phantom）、兒童腹部 20 mGy（16 cm phantom）；這是考試記憶用的數字，語氣與 ICRP「DRL 非限值」不同，且各國與各時期的實際 DRL 數值不一，引用時要註明來源與年代。[^5][^1]

### 與年齡／體重分組的差異（Hwang 2025 之 local DRL 例）
| 分組 | CTDIvol local DRL（mGy） | DLP local DRL（mGy·cm） |
| --- | --- | --- |
| 年齡 <1 歲 | 5.3 | 108.8 |
| 年齡 5–9 歲 | 7.6 | 183.7 |
| 年齡 ≥15 歲 | 15.6 | 517.1 |
| 體重 <10 kg | 5.2 | 91.4 |
| 體重 ≥60 kg | 16.2 | 598.0 |

（皆為兒童頸部增強 CT、16 cm PMMA phantom 基準；與美國 Kanal 2022 比較，該研究數值一致較高，作者指出為「出乎意料」。）[^4]

## 臨床重點（5 句）
1. 兒童對輻射較敏感且預期壽命較長，因此同樣的檢查在兒童身上的長期隨機效應風險較高，最佳化要求更嚴格。[^4]
2. 韓國 2022 年人均有效劑量為 2.75 mSv，約為 2007 年 0.93 mSv 的 3 倍，並為 UNSCEAR 2020/2021 報告值的 4.8 倍；2017 年每千名兒童 9.8 次 CT，高於 2012 年的 9.0 次。[^4]
3. 一般兒童 CT 研究顯示，使用較低 kVp 的比例很高（該研究 81.2% 的掃描 ≤100 kVp），且 AEC 用於 92.7% 的檢查。[^4]
4. 院內同體型病人之間的劑量變異，可能反映協定缺乏標準化或未被遵守，也可能來自人為與技術錯誤，這正是 DRL 稽核要抓出來的目標。[^4]
5. 即使成人也不應以單一病人是否超過 DRL 判定違規；超標只是啟動調查的理由，需同時評估影像品質與病人族群特性（如 BMI）。[^1][^2]

### 參考來源
[^1]: **Tier 1** Vañó E, Miller DL, Martin CJ, et al. ICRP Publication 135: Diagnostic reference levels in medical imaging. Ann ICRP 2017;46(1). DOI 10.1177/0146645317717209（經 ICRP 官網該出版品頁面（icrp.org/publication.asp?id=ICRP+Publication+135）取得的內容整理，由頁面擷取工具彙整，非逐頁閱讀 PDF，故定義、第 75 百分位、3–5 年檢討、非限值等為經頁面彙整的要點；實際查證 accessed 2026-12-12）：DRL 定義、設定方法、使用與檢討。
[^2]: **Tier 2** Vajuhudeen Z. Diagnostic reference level. Radiopaedia, rID-80057, DOI 10.53347/rID-80057（頁面全文已讀，實際查證 accessed 2026-12-12；最後修訂日期頁面未取得）：DRL 量、國家與 local DRL、使用中位數、超標調查。
[^3]: **Tier 2** 同 [^2]（劑量量部分：ESD、DAP、CTDI、DLP）。
[^4]: **Tier 1** Hwang J, Yoon HM, Hwang JY, et al. Establishment of Local Diagnostic Reference Levels for Pediatric Neck CT at Nine University Hospitals in South Korea. Korean J Radiol 2025;26(1):65-74. DOI 10.3348/kjr.2024.0689（PMC11717862 全文已讀；實際查證 accessed 2026-12-12）：兒童 local DRL、分組、院內外變異、降劑量技術、流病數字。
[^5]: **Tier 1** Core Radiology 2nd ed.「Ob, NM, Physics」冊, Physics 章「CT physics／Radiation dosimetry」, 書頁標示 p.1209–1210（本機教科書 PDF，以 pdftotext 已讀，實際查證 accessed 2026-12-12；版權年與出版社資訊 PDF 抽取文字中未取得）：CTDI、CTDIvol、DLP 公式與參考值。
[^6]: **Tier 1** Davis C, Wible BC. Radiation Safety. STATdx（Interventional Radiology／Procedures／General Principles）, Last updated 06/28/22（app.statdx.com 頁面全文已讀，實際查證 accessed 2026-12-12；STATdx 無 DRL 專題 topic，此為最接近的 topic）：介入處置 air kerma 與 KAP 第 75 百分位參考水平（引用 Miller 2009）、介入後病人追蹤門檻。
[^7]: **Tier 1** McCarthy CJ, Shah LM. Computed Tomography. STATdx（Interventional Radiology／Imaging Modalities）, Last updated 01/08/20（app.statdx.com 頁面全文已讀，實際查證 accessed 2026-12-12）：CT 劑量指標（CTDIw、DLP、CTDIvol、SSDE、E）。

## 題目
> [!question]- 多院的兒童 CT DRL 研究，其劑量指標隨年齡與體重增加，但在院內與院際是否「沒有顯著變異」？
> 不是；劑量指標隨年齡、體重與 WED 增加，但院內與院際都有顯著變異，所以「無顯著變異」的敘述是錯的。DRL 的存在就是為了找出這種變異並調查原因。[^4][^2]

> [!question]- 兒童 DRL 以年齡或體重分組哪一個較精確？
> 體重（及 WED）較精確，因為同一年齡組內體型差異很大；國際指引主張以體重與體型為主要分組依據，年齡只是過渡期的輔助。[^4]

> [!question]- 介入處置後「峰值皮膚劑量 > 3 Gy 要追蹤病人」是 DRL 嗎？
> 不是；那是針對單一病人的追蹤門檻（另有 reference point air kerma > 5 Gy、KAP > 500 Gy·cm²、透視 > 60 分鐘）。介入的參考水平是以各處置 air kerma 與 KAP 的第 75 百分位訂出，用於比較與品質改善。[^6]

> [!question]- DRL 是劑量限值嗎？如何使用？
> 不是限值；取各院中位數分布的第 75 百分位，用於比較本院中位數、超標時調查設備與協定並兼顧影像品質，不可套用在單一病人。[^1][^2]

## 考題
```dataview
list from #交換 where contains(concepts, "diagnostic-reference-level")
```
