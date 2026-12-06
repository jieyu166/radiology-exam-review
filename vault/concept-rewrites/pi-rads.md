---
source_concept: pi-rads
source_sha256: 42fa019832711108693e2d8a599c73c25f48554cb6682315ac05aa9b6ed1cca4
publish: false
review_status: needs-physician-review
name: PI-RADS v2 (Prostate MRI)
subspecialty:
  - ABD
---

# PI-RADS v2 (Prostate MRI)

原始概念：[[concepts/pi-rads]]

> [!warning] 教學改寫草稿・待醫師覆核
> 本次沿用原稿引用，未逐項重新查證。下方來源文字所載的既往查證日期屬原稿記錄，不代表本次重新讀過來源。只借用先建立問題、再逐步解釋的教學方法，不將醫學內容歸於李宏毅。

## 先分 PZ 與 TZ，再找真正會改分數的序列

這篇先建立分區主導序列，再列原稿 v2.1 細項與例外。PZ 以 DWI/ADC，TZ 以 T2WI；DCE 只在特定評分路徑修飾，MRS 不納入 v2 評分。標題 v2、正文 v2.1 的更新內容需要分開讀。[^1][^2][^3]

## 分數代表可能性，不是病理答案

PI-RADS 1–5 依序為臨床顯著癌可能性極低、低、模稜兩可、高、極高。原稿 csPCa 定義列 Gleason ≥7／pattern 4 以上、體積 >0.5 cc 或包膜外擴張。PI-RADS 3 特別需要臨床整合，原文用 PSA density ≥0.15 ng/mL/cc 作切片考量例子，不是 PI-RADS 自身的加分項。[^2][^3][^4]

## 先記三條修飾路徑

| 起始分類 | 原稿修飾 |
|---|---|
| PZ DWI 3 | DCE 陽性→4；陰性留3 |
| TZ T2 3 | DWI 5→4 |
| TZ T2 2 | v2.1 DWI ≥4→3 |

DCE 陽性須早於或與鄰近組織同時局灶增強，且對應 T2/DWI 可疑病灶；沒有早期增強、瀰漫多灶而不對應者為陰性。原稿在一般評分路徑中不拿 DCE 改 TZ 分數。[^2][^3][^5]

## TZ T2：把包膜、訊號和形狀一起看

| Score | 原稿描述 |
|---|---|
| 1 | 正常或圓形完整包膜典型 BPH；v2.1 典型結節由2降1 |
| 2 | Mostly encapsulated 或均質環狀邊界非典型結節；v2.1 非典型由3降2 |
| 3 | 訊號異質、邊界模糊 |
| 4 | Lenticular／非圓整、均質中度低訊號、<1.5 cm；原文 erased charcoal 描述 |
| 5 | 同4但 ≥1.5 cm，或明確 EPE／侵犯 |

原稿良性比較句另寫 lentiform／完整包膜，但 lenticular 又列可疑，不能只拿「透鏡狀」單字判斷良惡。[^2][^5][^6]

## DWI/ADC：先看兩個訊號是否都明顯

| Score | 原稿描述 |
|---|---|
| 1 | 無異常 |
| 2 | 線狀／楔形 ADC 低或 DWI 高；原文將 indistinct 歸此，常見發炎對照 |
| 3 | 局灶輕中度 ADC 低、高 b 等或輕高，未達 marked 的原稿摘要 |
| 4 | 局灶 marked ADC 低且高 b marked 高，<1.5 cm |
| 5 | 同4但 ≥1.5 cm，或明確侵犯／EPE |

原稿將 marked 解釋為比同分區其他病灶更顯著，精確定義仍待官方原表核對。你可能會想，TZ DWI 很低就一定癌；BPH 的基質或高細胞密度也可受限，所以仍需回看 T2 主導形態。[^2][^5][^7]

## 技術與陷阱放到同一張閱片流程

原稿 DWI 層厚 ≤3–4 mm、無間距、與 T2 對齊；來源7另列 3 mm。高 b ≥1400 s/mm²，範圍 1400–2000，可計算；DCE 時間解析度 ≤15 秒，T2 軸位垂直攝護腺長軸。這些為原稿技術規格，不是本次更新的掃描處方。[^1][^2][^7]

T1 看切片後出血；原文出血常 T1 高且不受限，並用 hemorrhage exclusion 描述出血避開腫瘤。PZ 發炎可呈帶狀／楔形 ADC 低，無相對應局灶 marked DWI 高。Anterior、apex 及 AFMS 範圍要完整看，不能因容易漏而列為不評。[^2][^7]

原 EPE 線索包括低訊號包膜消失、腫瘤緊貼或穿破、後外側 5／7 點 NVB 受累及精囊侵犯；明確侵犯可影響分數與分期，但「緊貼」和「明確穿破」不能等同。[^2]

## 待核對：原稿數個簡化可能改變判分

T2 2、DWI 2/3 及 marked 定義需核官方完整文字；lentiform 良性／lenticular 可疑互相混用。Hemorrhage exclusion 的定義不能縮成 T1高且ADC不受限，切片後 ≥6 週也需按檢查目的而非固定等待。EPE 線索與精囊侵犯的分期層次不同；「任何一個包膜徵象就5」過廣。原文「PI-RADS不評」段落實際是勿漏前部尖部，不能當排除部位。DCE「唯一作用」、csPCa 定義及 PSA density 切片門檻均沿原版本，未新增最新指引查證。

## 回顧

先分區，再看主導序列，最後只走符合條件的升級路徑。量測和形態都要完整，不能用一個形容詞或單一 ADC 表現代替整張評分表。

## 原有考點（原樣保留）

原考點保留供比對；若與上方待核對區相關，仍待醫師與原始來源覆核。

> [!note] 考點：關於 PI-RADS v2,何者「錯誤」?
> 「**MRS 在病灶特徵化有輔助角色**」錯誤——**PI-RADS v2 不納入 MRS**。PZ 以 DWI/ADC 主導(A)、TZ 以 T2WI 主導(B)、DCE 簡化為陰/陽性(D)皆正確。[^1]

## 原有參考來源（原樣保留）

[^1]: *Prostate Imaging Reporting and Data System (PI-RADS)*. Radiopaedia.org（實際查證 accessed 2026-06-18）：「**MR spectroscopy does not form part of PI-RADS scoring**」;TZ「primarily determined by the T2W score」、PZ 以 DWI 主導;DCE 簡化為 positive/negative;DWI 切面厚度與 T2WI 對齊、高 b 值 ≥1400。（Tier 2，輔助）
[^2]: *Prostate Cancer – PI-RADS v2.1*. The Radiology Assistant（radiologyassistant.nl，accessed 2026-06-29）：PZ 以 DWI/ADC 主導、DCE 陽性升 PZ DWI 3→4;TZ 以 T2WI 主導、T2 1–5 描述（典型 BPH 結節、mostly encapsulated、obscured margins、lenticular、erased charcoal）;DWI 1–5;DCE positive/negative;EPE（包膜消失、NVB 5/7 點、精囊侵犯）;陷阱（切片後出血 T1 高訊號、AFMS/anterior、前列腺炎帶狀）。（Tier 1，ACR 教學摘要）
[^3]: Barrett T, Rajesh A, Rosenkrantz AB, et al. *PI-RADS version 2.1: one small step for prostate MRI*. Clin Radiol. 2019;74(11):841-852. doi:10.1016/j.crad.2019.05.019——PZ DWI 主導且 DCE 僅在 DWI=3 時作為陽性升級開關;DCE 陽性定義（早於或與鄰近正常組織同時局灶強化並對應病灶）;1–5 對應 csPCa 風險遞增。（Tier 1，Clin Radiol，摘要層級）
[^4]: Schoots IG, et al. *PI-RADS Committee position on MRI without contrast medium in biopsy-naïve men*. 與多份綜述一致指出 **PI-RADS 3 為模稜兩可分級，常結合 PSA density（≥0.15 ng/mL/cc）決定切片**。AJR 2021;216(1):3-19. doi:10.2214/AJR.20.24268。（Tier 1，AJR，摘要層級）
[^5]: *Diagnostic performance of PI-RADS version 2.1 compared to version 2.0…*. Sci Rep. 2020;10:15982. PMC7525456. doi:10.1038/s41598-020-72544-z——v2.1 變更：典型 BPH 結節 T2 由 2 降為 1、非典型結節由 3 降為 2;**新增 TZ「T2=2＋DWI ≥4 → PI-RADS 3」升級**;線狀／楔形 ADC 低訊號歸 DWI 2;「marked」定義澄清。（Tier 2，PMC 全文）
[^6]: Turkbey B, Rosenkrantz AB, Haider MA, et al. *Prostate Imaging Reporting and Data System Version 2.1: 2019 Update of PI-RADS Version 2*. Eur Urol. 2019;76(3):340-351. doi:10.1016/j.eururo.2019.02.033——TZ 癌「erased charcoal sign」/lenticular（淚滴狀）均質中度低訊號描述;良性 BPH 結節為圓形完整包膜。（Tier 1，Eur Urol 官方更新文件，摘要層級）
[^7]: *PI-RADS version 2: what you need to know*. PMC6369533——DWI 切面厚度 3 mm 無間距、高 b 值 1400–2000;切片後出血在 T1WI 高訊號、出血區常不呈擴散受限（hemorrhage exclusion sign），建議切片後 ≥6 週再掃;BPH 結節含基質/高細胞密度可擴散受限致 TZ DWI 特異度較低。（Tier 2，PMC 全文）

## 原有題目（原樣保留）

> [!question]- For the transition zone of the prostate, which is the primary determining sequence to assign the PI-RADS assessment category? (2021-313)
> **C（T2WI）**——PI-RADS v2/v2.1 移行帶(TZ)以 T2WI 為主導序列決定評分（再以 DWI 修飾，如 T2=3＋DWI=5 升為 4）；周邊帶(PZ)才以 DWI/ADC 主導，DCE 僅為二元開關(positive/negative)且只作用於 PZ、T1WI 用於偵測切片後出血而非評分。

> [!question]- For the peripheral zone of the prostate, which is the primary determining sequence to assign the PI-RADS assessment category? (2021-314)
> **B（DWI/ADC）**——PI-RADS v2/v2.1 周邊帶(PZ)以 DWI/ADC 為主導序列決定評分；移行帶(TZ)才以 T2WI 主導，DCE 僅在 PZ 的 DWI=3 時作為陽性升級(3→4)開關、T2WI 為 TZ 主導序列而非 PZ、T1WI 非評分序列。

## 考題

```dataview
list from #交換 where contains(concepts, "pi-rads")
```
