---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-23
source_concept: ct-urography
source_sha256: a8b14da625f55eeb71cef8ecc0adca72efb181c6796b5c43677c7a21957397ab
generation_method: builtin-imagegen
---

# CTU：不同時相回答不同問題

![[summary-graphics/images/batch40-20260923-ct-urography-v1.png]]

來源與考題：[[concepts/ct-urography]]
圖片管理：[[summary-graphics/assets/asset-22671ee33e0e624f]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

未增強、腎實質及排泄期分工清楚；不宣稱每個 CTU 都必須三期。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: *CT urography (protocol)*. Radiopaedia.org（實際查證 accessed 2026-06-18）：「Example of 3-phase protocol: **Non-contrast KUB** to assess for renal calculi;**Nephrogram** ... at 100 seconds;**Excretory phase** to assess for renal collecting systems」;split-bolus 變化型。
[^2]: Potenta SE, D'Agostino R, Sternberg KM, Tatsumi K, Perusse K. *CT Urography for Evaluation of the Ureter*. RadioGraphics. 2015;35(3):709-726. https://doi.org/10.1148/rg.2015140209 （**全文已讀，醫師提供 PDF，accessed 2026-06-28**;Tier 1）：完整 CTU 含 nonenhanced＋contrast-enhanced＋excretory 三期（Table 2）;triple-phase nephrographic 於 bolus 後 100 秒、excretory 於 5–15 分;split-bolus 第一/第二 bolus 間延遲 5–15 分、合併期於第二 bolus 後 100 秒;single-phase dual-energy 以 virtual nonenhanced 取代真實未顯影期但對小結石敏感度較低。判讀以 excretory 期 axial source images＋寬窗為佳;輸尿管全程充盈、利尿/俯臥輔助、外壓與蠕動所致假性缺損之辨識。
[^3]: Vikram R, et al.（依文中對應）。*CT Urography Findings of Upper Urinary Tract Carcinoma and Its Mimickers: A Pictorial Review*. Medicina (Kaunas). 2020;56(12):705. https://doi.org/10.3390/medicina56120705 （Tier 2，PMC 全文 accessed 2026-06-29，https://pmc.ncbi.nlm.nih.gov/articles/PMC7766367/ ）：UTUC 三型態（papillary 充盈缺損／oncocalyx／phantom calyx;flat 同心或偏心壁增厚;infiltrative 腎竇脂肪條紋化而保留 reniform shape）;UTUC 早期強化以與不強化血塊區分;鑑別含結石（對照未顯影期、腫瘤鈣化）、血塊（不強化、可移動）、肥大乳突、papillary necrosis（teardrop／signet ring）、fibroepithelial polyp（長條有蒂被對比劑包繞）、suburothelial 出血（未顯影期壁高密度）、pyeloureteritis cystica（多發毫米級均質缺損）、結核、發炎（對稱環狀、可消退）、RCC（膨脹性）、淋巴瘤（弱強化、可塑性）。
[^4]: AJR 文獻針對「CTU 偵測上尿路 urothelial carcinoma 是否需 nephrographic 與 excretory 雙期」之探討（*CT Urography for Diagnosis of Upper Urinary Tract Urothelial Carcinoma: Are Both Nephrographic and Excretory Phases Necessary?* AJR Am J Roentgenol. https://doi.org/10.2214/AJR.14.14075 ;Tier 1 全文付費，僅取得摘要層級，accessed 2026-06-29）：探討單一期相是否足夠;臨床實務多保留雙期以兼顧充盈缺損型與壁增厚/浸潤型病灶之偵測（摘要層級，未取全文細節）。
[^5]: *Positive Predictive Value of CT Urography in the Evaluation of Upper Tract Urothelial Cancer*. AJR Am J Roentgenol. https://doi.org/10.2214/AJR.09.4147 （Tier 1 全文付費，僅摘要層級，accessed 2026-06-29）：76 例可疑 CTU 中 40 例病理證實 UTUC，整體 PPV 約 53%;歸類為「大腫塊」者 PPV 約 83%。
[^6]: *Pitfalls in MDCT urography*. Applied Radiology. https://appliedradiology.com/articles/pitfalls-in-mdct-urography （Tier 2，accessed 2026-06-29）：MDCT 尿路攝影常見技術陷阱——充盈不全／輸尿管蠕動造成假性壁增厚或假性缺損、tortuous 輸尿管部分容積偽影、外在壓迫之辨識，以及利尿/水化/俯臥改善充盈。

## 精確生成提示詞

```text
Use case scientific-educational. ONE landscape 16:9 Traditional Chinese medical teaching infographic. White background navy titles teal accents, large readable labels with ample spacing. Title「CTU：不同時相回答不同問題」. Three cards with simple kidney collectingpipe icons「未顯影：找結石」「腎實質期：看腎實質」「排泄期：看集尿系統與輸尿管」. Bottom「協定可依問題調整；不是所有 CTU 都固定三次掃描。」 No timingsdose.. STRICT: only specified claims. No invented anatomy, extra text, treatment algorithm or thresholds. All visuals labelled schematics, no simulated patient scans. Footer MUST exactly「教學示意圖｜待醫師覆核」visible with margin.
```

## 圖像修正提示詞

```text
本圖無額外編輯提示詞。
```
