---
concepts:
  - prostate-mpmri
name: Multiparametric Prostate MRI (mpMRI / PI-RADS)
subspecialty:
  - ABD
aliases:
  - multiparametric prostate MRI
  - mpMRI
  - PI-RADS
  - 多參數攝護腺MRI
dateRev: 2026-06-29
---

# prostate-mpmri

**攝護腺 mpMRI 的三組序列是「結構＋細胞密度＋灌流」：T2WI 看形態、DWI/ADC 看細胞密度（PZ 主導）、DCE 看血流（二元開關）。** Opposed-phase（化學位移）是肝、腎上腺的工具，不屬於 mpMRI——這是唯一的排除考點。判讀分水嶺一：**PZ → DWI/ADC、TZ → T2WI 主導**；判讀分水嶺二：**opposed-phase 不屬 mpMRI 序列**。

## Summary
- **三大序列**：[^1]
  - **T2WI**：解剖、分區評分（TZ 主導）。
  - **DWI（高 b 值）＋ ADC map**：細胞密度,**PZ 主導序列**(option A、B 屬之)。
  - **動態對比增強（DCE）**：早期強化,輔助 PZ（option D 屬之）。
- **不屬 mpMRI**：**opposed-phase image（化學位移成像）** → 故為「不含」之正解（2016-159 正解 C）。[^1]
- PI-RADS v2.1：以上述序列綜合評 1–5 分,評估可疑攝護腺癌。[^1]

> [!note] 考點：何者「不」屬 mpMRI 序列?
> **Opposed-phase image**。mpMRI＝**T2WI ＋ DWI/ADC ＋ DCE**。[^1]

## 影像判讀骨架

> 分工：本檔聚焦 mpMRI **序列組成、分區解剖、各序列判讀與 T 分期**。PI-RADS 1–5 評分流程、DCE 二元規則細節由 PI-RADS 概念負責，這裡僅帶過。

### 序列組成與技術參數
- **T2WI（高解析三平面）**：定義解剖與分區。建議軸位（垂直攝護腺長軸的斜軸位）＋至少一個正交平面（矢狀／冠狀），是 **TZ 病灶的主導序列**。[^2]
- **DWI ＋ ADC map**：反映細胞密度，是 **PZ 病灶的主導序列**。PI-RADS v2.1 要求設定低 b 值（50–100 s/mm²）、中等 b 值（800–1000 s/mm²），並**強制提供高 b 值 ≥1400 s/mm²**（可由實際取得或外推計算）；ADC 由低／中 b 值計算。[^2]
- **DCE（動態對比增強）**：偏好 3D T1W GRE，時間解析度建議 ≤15 秒；在 PZ 屬輔助／確認角色。[^2]

### 分區解剖
- **周邊區（peripheral zone, PZ）**：位於後側方，正常在 T2 為高訊號；約 70–75% 攝護腺癌起源於此。[^2]
- **移行區（transition zone, TZ）**：圍繞尿道，是 **BPH（良性增生）的好發部位**；判讀以 T2WI 為主。[^2]
- **中央區（central zone, CZ）**：位於基部、包繞射精管，癌少見原發。[^2]
- **前纖維肌肉間質（anterior fibromuscular stroma, AFMS）**：正常對稱、新月狀低訊號，本身不發生原發癌（癌由 PZ/TZ 侵入）。[^2]
- **神經血管束（neurovascular bundle, NVB）**：位於後外側 5 與 7 點鐘方向，是 EPE 與手術保留神經規劃的關鍵標的。[^2]

### 正常 vs 癌訊號
- **PZ 癌**：T2 圓形或界線不清的局灶低訊號，**ADC 明顯低訊號＋高 b 值 DWI 明顯高訊號（瀰散受限）**為惡性指標；ADC 與惡性度呈反相關。[^2]
- **TZ 病灶**：BPH 結節為界線清楚、有包膜、形態對稱（多平面一致）；癌則為透鏡狀（lenticular）或界線不清、均質中度低訊號，典型呈「**erased charcoal**（擦過的炭筆）」外觀。[^2]

### T 分期判讀
- **包膜外擴張（EPE，→ T3a）徵象**：包膜接觸長度（length of capsular contact, LCC）、包膜膨出／不規則、神經血管束增厚或侵犯、可測量的包膜外腫瘤。Mehralivand EPE 評分以 **LCC≥15 mm 或包膜膨出/不規則為 grade 1；兩者並存為 grade 2；MRI 可見明確包膜破裂為 grade 3**（原始閾值 15 mm，部分研究外部驗證最佳切點落在 ~14 mm）。[^3]
- **精囊侵犯（SVI，→ T3b）徵象**：精囊在 T2WI 出現相對低訊號、正常分隔／管腔構造消失、與基部腫瘤直接相連。[^4]
- **T 分期重點**：T2＝局限於腺體（T2a/b/c 依範圍）；T3a＝EPE；T3b＝SVI；T4＝侵犯鄰近結構（膀胱頸、直腸、提肛肌、骨盆壁）。[^3]

### 技術陷阱
- **直腸氣體（rectal gas/air）**：在 DWI 造成線狀磁敏感變形（distortion），影響 PZ 後緣判讀；可置氣囊抽氣或調整方向。[^2]
- **切片後出血（post-biopsy hemorrhage）**：T1WI 高訊號的出血會掩蓋／誤判病灶與 SVI，**建議切片後等待 ≥6 週**再做 MRI。出血常迴避腫瘤區，形成「**hemorrhage exclusion sign**」（T1 高訊號區中界線清楚的低訊號區、且 T2 對應均質低訊號）可協助辨認真正癌灶。[^2][^5]
- **精囊偽侵犯**：切片相關出血可模擬 SVI，需以 T1WI 對照（出血在 T1 為高訊號、與 T2 低訊號不對應）排除。[^4]
- **DWI distortion／ADC 計算**：高 b 值若由外推產生需注意人工假影；ADC 須以一致 b 值組計算，數值門檻會因設定而異（文獻常引 ADC 偏低提示癌，但無單一通用絕對閾值）。[^2]

### biparametric MRI（bpMRI）趨勢
- bpMRI＝**僅用 T2WI ＋ DWI/ADC，省略 DCE（不打對比劑）**，可縮短檢查時間、降低成本與含釓對比劑暴露。在篩檢／低風險族群多項研究顯示診斷效能接近 mpMRI；DCE 在 PZ 模稜兩可或切片後出血等情境仍具加值，故目前指引仍保留 DCE。[^2]

### 參考來源
[^1]: *Prostate Imaging Reporting and Data System (PI-RADS)*. Radiopaedia.org（輔助來源，accessed 2026-06-17）：multiparametric prostate MRI 由 **T2W、DWI（含 ADC）、dynamic contrast enhancement (DCE)** 構成；PI-RADS 綜合此三者預測臨床顯著攝護腺癌機率。
[^2]: The Radiology Assistant — *Prostate Cancer — PI-RADS v2.1*（Tier 1，教學整理；accessed 2026-06-29）：序列組成與 b 值（高 b 值 ≥1400 s/mm²、低 50–100、中 800–1000）、DCE ≤15 s／3D T1W GRE、分區解剖（PZ/TZ/CZ/AFMS/NVB）、PZ DWI 主導 vs TZ T2 主導、erased charcoal、直腸氣體 distortion、切片後等待 6 週、bpMRI。https://radiologyassistant.nl/abdomen/prostate/prostate-cancer-pi-rads-v2-1
[^3]: Mehralivand S, et al. *A Grading System for the Assessment of Risk of Extraprostatic Extension of Prostate Cancer at Multiparametric MRI*. Radiology 2019（Tier 1；摘要＋PMC 外部驗證層級）：EPE grade 1–3（LCC≥15 mm 或包膜膨出/不規則；兩者並存；明確包膜破裂）。DOI: 10.1148/radiol.2018181278。外部驗證（最佳 LCC 切點 ~14 mm）：PMC11075987。
[^4]: Sala E, et al. *Endorectal MR imaging in the evaluation of seminal vesicle invasion*；及 Schiebler/與切片後出血鑑別文獻（Tier 1/2，PubMed/Radiology 層級）：SVI 徵象＝精囊 T2 低訊號、正常構造消失、與腫瘤直接相連；切片相關出血可模擬 SVI，須 T1 對照排除。參見 Radiology 1992;185(2):533（biopsy-related hemorrhage simulating tumor invasion）。
[^5]: Rosenkrantz AB, et al. *The T1 Hemorrhage Exclusion Sign in the Detection of Prostate Cancer at MRI*（Tier 2，PMC 全文；accessed 2026-06-29）：hemorrhage exclusion sign＝T1 高訊號出血區內界線清楚的低訊號區，對應 T2 均質低訊號，提示癌灶。PMC5854319 / PMC3359512。

## 考題
```dataview
list from #交換 where contains(concepts, "prostate-mpmri")
```
