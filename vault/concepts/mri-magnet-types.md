---
concepts:
  - mri-magnet-types
name: MRI magnet types
subspecialty:
  - Physics
aliases:
  - MRI primary magnet
  - permanent magnet
  - resistive magnet
  - superconducting magnet
  - hybrid magnet
  - MRI 主磁體
  - 永久磁鐵
  - 超導磁鐵
dateRev: 2026-12-12
---

# mri-magnet-types

**MRI 的主磁體（B0）有四種基本類型：permanent（永久）、resistive（電阻式電磁鐵）、hybrid（混合）與 superconducting（超導）；它們都可以當主磁體，所以「以上皆是」成立。判讀分水嶺：永久與電阻式磁體場強低（早期文獻約 0.2–0.6 T）、成本低、fringe field 小、安裝限制少；超導磁體靠液氦冷卻到近絕對零度，可達高場強（1 T 至 7 T 以上）、均勻且穩定，但需要冷卻系統與氦氣，且有 quench 風險。**

## Summary
- **四種基本磁體**：permanent、resistive（電磁鐵）、hybrid（結合永久與電阻式原理）、superconducting（類似電阻式但冷卻到近絕對零度以達超導）。[^1]
- **場強與優勢（1994 年文獻）**：前三者場強較低（0.2–0.6 T），超導磁體約 2.0 T；但前三者成本較低、fringe field 有限、安裝位置限制少；當時低場系統的訊噪比與高場系統相當，但高場仍可更快取得資料。[^1]
- **永久磁體的限制與特色**：重量隨場強上升，場強限於約 0.5 T；不需氦氣冷卻、使用壽命可達約 100 年；現今商用低場掃描器幾乎都用釹鐵硼（NdFeB）永久磁體，幾乎沒有 fringe field、不需冷卻系統、耗電低。[^2][^3]
- **超導磁體**：1980 年代起可用，提供穩定均勻的磁場，約 1 T 至 7 T 以上，場強不受重量限制；傳統磁體需要 1,000–2,000 公升液氦維持近 0 K，是高耗能的主因；新型低場超導系統只用約 0.7 L 液氦並以壓縮機冷卻器避免氦氣流失。[^2][^3]
- **區間對應**：低場（約 0.25–0.5 T）可用永久磁體，或永久磁體搭配電磁鐵；超過 0.5 T 通常使用超導體；文獻定義的低場範圍為 0.25–1 T，而 1.5 T 已是現行臨床標準。[^3]
- **勻場（shim）**：磁場要達 ppm 級均勻度；可以調整極片形狀、加可移動磁性片，或用電子勻場線圈。[^3][^1]
- **超導磁體的安全特性**：quench 會使磁體線圈失去超導並釋放氦氣，氦氣取代氧氣，需緊急撤離；fringe field 於受控區域外不得超過 5 Gauss。[^4]
- **耗能（單一研究數字）**：一台 1.5 T 超導機每年約 241,508 kWh；一台 0.4 T 永久磁體系統耗電約為超導系統的 3%（該文引用 Heye 等人的資料）。[^2]
- **永久磁體的材料與重量**：永久磁體是 60–70% 鐵與 30–32% 稀土（其中最多 30% 為釹）的合金，一台永久磁體 MRI 含超過 2000 kg 的釹，而全球約 90% 的 NdFeB 磁鐵在中國生產，因此作者認為普及需要無稀土的新磁性材料；該研究的 0.4 T 氣冷永久磁體系統重 14.8 公噸，全年系統耗電（含冷卻）7022 kWh。[^2]
- **開放式與封閉式**：STATdx 指出開放式 MR 系統使用較低場強，訊噪比低於封閉式（closed-bore）系統；封閉式影像品質較好，但病人與器械的進出空間受限。射頻造成的加熱風險隨場強增加。[^5]
- **場強與金屬假影**：STATdx 的脊椎金屬假影 topic 把「較低磁場強度」列為減少金屬易感性假影的方法之一，並以 3 T 與 1.5 T 的對照影像說明低場的假影較少。[^6]
- **市場現況的分歧**：MAGMA 2026 文章稱電阻式與永久磁體已「退出市場」，但 Marques 2019 的綜述寫幾乎所有商用低場掃描器仍使用 NdFeB 永久磁體，只有少數例外為電阻式磁體與 MgB2 高溫超導磁體；兩者年代與焦點不同，並列保留。[^2][^3]

## 放射科醫師影像判讀重點
### 磁體比較
| 類型 | 原理 | 典型場強 | 優點 | 缺點 |
| --- | --- | --- | --- | --- |
| Permanent | 永久磁性材料（現多為 NdFeB）[^3] | 低場，約 ≤0.5 T[^2][^3] | 成本低、不需冷卻、耗電低、幾乎無 fringe field、安裝限制少[^1][^3] | 重量隨場強增加；影像最佳化工具較不齊全；SNR 較低[^2][^3] |
| Resistive（電磁鐵） | 電流通過線圈產生磁場[^1] | 低場（約 0.2–0.6 T 範圍）[^1] | 成本較低、fringe field 有限[^1] | 需供電；現今較少見[^2][^3] |
| Hybrid | 結合永久與電阻式[^1] | 低場[^1] | 同上[^1] | 同上[^1] |
| Superconducting | 線圈冷卻至近絕對零度達超導[^1] | 約 1 T 至 7 T 以上[^2] | 高場、穩定均勻、場強不受重量限制、資料取得較快[^1][^2] | 需液氦與冷卻系統；耗能高；quench 風險；fringe field 大需受控區[^2][^4] |

### 場強改變的影像與安全後果（Marques 2019）
- SNR 在低場約隨 B0 的 3/2 次方縮放（簡單訊號模型為 B0 的平方）；達到相同解析度時低場需要更長掃描時間（例：1.5 T 降到 0.5 T，9 分鐘的 T1 加權掃描可能延長到約 91–243 分鐘，視假設的次方而定）。[^3]
- T1 隨場強上升；T2* 隨場強下降。[^3]
- 易感性假影隨 B0 增大，因此低場可在更靠近植入物處成像；投射物風險、SAR（約與 B0 平方成比例）與聲響也隨低場有利。[^3]

### 陷阱與報告要點
> [!warning] 「以上皆是」題型
> 若題目問「哪一種可作為 MRI 主磁體」，permanent、resistive、superconducting（與 hybrid）都是答案；不要因為現今臨床主力是超導而排除其他類型。[^1]

> [!note] 年代差異要看清楚
> Patton 1994 把低場上限寫成 0.2–0.6 T、超導 2.0 T；現今超導臨床機型以 1.5 T 與 3 T 為主並有 7 T 研究機，而且已有 0.55 T 的新型低場超導系統。數字要連同年代引用。[^1][^2][^3]

## 臨床重點（5 句）
1. 超導 MRI 需要持續冷卻，傳統 1.5 T 機每年約耗電 241,508 kWh；永久磁體系統因不需氦氣冷卻，耗電僅約其 3%，並且可延壽到約 100 年。[^2]
2. 超導磁體 quench 時，氦氣釋出會取代氧氣，因此要立即緊急撤離；磁體的 fringe field 在受控區域外不得超過 5 Gauss。[^4]
3. FDA 規範 MRI 的靜磁場強度（>4 T）、足以造成嚴重不適或疼痛刺激的時變磁場、使核心體溫上升 1 °C 的射頻功率沉積，以及超過 140 dB 的噪音。[^4]
4. 低場掃描器重量與占地較小（整體約 20–30 m²，四肢專用機可小到約 9 m²），並可低成本安裝，在資源有限的環境較可行，但胸腹、乳房與攝護腺仍建議使用傳統隧道式系統。[^3][^2]
5. 低場的易感性假影較小、投射物風險較低，對有植入物的病人較有利，代價是 SNR 下降與掃描時間延長。[^3]

### 參考來源
[^1]: **Tier 1** Patton JA. MR imaging instrumentation and image artifacts. RadioGraphics 1994;14(5):1083-1096. DOI 10.1148/radiographics.14.5.7991815（pubs.rsna.org 頁面僅摘要可讀，全文為 PDF 未讀；實際查證 accessed 2026-12-12）：四種磁體類型、場強與優缺點、勻場。
[^2]: **Tier 1** Klein HM. Net zero emission MR imaging using a permanent 0.4 T magnet. MAGMA 2026;39(5):933-940. DOI 10.1007/s10334-026-01385-0（PMID 42371332；PMC13719785 全文經 PubMed MCP 逐段讀完（Introduction、Materials and methods、Results、Discussion）；實際查證 accessed 2026-12-12）：永久與超導磁體特性（永久磁體場強約限 0.5 T、壽命可達 100 年、耗電約為超導的 3%；超導 1 T 至 7 T 以上、1000–2000 L 液氦）、0.55 T 新型超導只用 0.7 L 液氦、NdFeB 材料與重量、低場與隧道式系統的適用範圍。
[^3]: **Tier 1** Marques JP, Simonis FFJ, Webb AG. Low-field MRI: An MR physics perspective. J Magn Reson Imaging 2019;49(6):1528-1542. DOI 10.1002/jmri.26637（PMC6590434；經頁面擷取工具彙整前約 10 萬字（Introduction、Magnet Geometries／Materials、Field Dependence 等），其餘約 7.5 萬字未讀；書目欄位經 PubMed PMID 30637943 核對；實際查證 accessed 2026-12-12）：磁體幾何與材料、成本、重量、fringe field、SNR 與場強的縮放。
[^4]: **Tier 1** Core Radiology 2nd ed.「Ob, NM, Physics」冊, Physics 章「MRI physics」, 書頁標示 p.1214（本機教科書 PDF，pdftotext 已讀，實際查證 accessed 2026-12-12）：quench、fringe field 5 Gauss、FDA 規範項目。
[^5]: **Tier 1** McCarthy CJ. Magnetic Resonance Imaging. STATdx（Interventional Radiology／Imaging Modalities）, Last updated 01/13/20（app.statdx.com 頁面全文已讀，實際查證 accessed 2026-12-12；STATdx 沒有磁體種類的專題 topic，此為最接近的 topic，內容未逐一列出四種磁體）：開放式系統場強較低、SNR 較低，封閉式影像較佳但空間受限；加熱風險隨場強上升；MR safe／conditional 標示。
[^6]: **Tier 1** Ross JS. Metal Artifact. STATdx（Spine／Diagnosis／Hardware）, Last updated 02/25/25（app.statdx.com 頁面全文已讀，實際查證 accessed 2026-12-12）：較低場強可減少金屬易感性假影（3 T 與 1.5 T 對照）。

## 題目
> [!question]- 下列哪些可作為 MRI 系統的主磁體：超導、電阻式、永久磁體？
> 全部都可以（以上皆是）：MR 系統有 permanent、resistive、hybrid 與 superconducting 四種基本磁體；永久與電阻式場強較低，超導可達高場強。[^1]

> [!question]- 超導磁體與永久磁體在場強、冷卻與耗能上有何差異？
> 超導磁體可到約 1 T 至 7 T 以上且場強不受重量限制，但需液氦冷卻與持續耗能；永久磁體場強約限於 0.5 T 以下，不需氦氣，耗電低。[^2][^3]

> [!question]- 何謂 quench？
> 超導磁體線圈失去超導並釋出氦氣，氦氣取代氧氣，必須緊急撤離。[^4]

## 考題
```dataview
list from #交換 where contains(concepts, "mri-magnet-types")
```
