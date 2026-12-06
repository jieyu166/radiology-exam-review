---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-23
source_concept: hepatic-vein-variants
source_sha256: 35874fcd3441e2af6b5a353220294aa7e93b95e593c31750a09a4046659b695b
generation_method: builtin-imagegen
---

# 右下肝靜脈：另一條直入 IVC 的路

![[summary-graphics/images/batch40-20260923-hepatic-vein-variants-v1.png]]

來源與考題：[[concepts/hepatic-vein-variants]]
圖片管理：[[summary-graphics/assets/asset-b5a301549270265c]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

RHV 與 RIHV 改為獨立引流至 IVC 的關係圖；存在 RIHV 不代表 RHV 缺如。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: *Accessory right inferior hepatic vein*. Radiopaedia.org。最常見肝靜脈變異、可多條、引流右葉後下段(含 seg 6)入 IVC、可達約 48%、可占肝靜脈引流約 11%、肝切除/移植重要（實際查證 accessed 2026-06-15）。
[^2]: *Focal Liver Lesions: Detection, Characterization, Ablation*, p.69-70（題目所引；大 RIHV 引流 seg 6 約 15–20%；有 RIHV 則 RHV 較小；RHV 缺如需大 RIHV＋predominant MHV；MPR CT 有助。**未逐字核實該書頁**，依題目陳述與 [^1] 解剖）。
[^3]: **[Tier 1]** Hepatic vein variations in 500 patients: surgical and radiological significance. *The British Journal of Radiology* 2019（IF>5）。DOI: 10.1259/bjr.20190487。單一 RHV 91.6%；MHV–LHV 共幹 81%（405/500）、19% 各自入 IVC；accessory inferior RHV 37%（185/500，含多條）；RHV 較小時由 large RIHV 21%、accessory RHV 8.5%、發達 MHV 6.5% 代償。
[^4]: **[Tier 1]** Imaging Evaluation of Living Liver Donor Candidates: Techniques, Protocols, and Anatomy. *RadioGraphics* 2021。DOI: 10.1148/rg.2021210012。肝靜脈走葉間/門脈走段中央、三主肝靜脈與 Couinaud 分段、肝頂三支匯流型態、MPR 顯示與術前/介入規劃。
[^5]: **[Tier 2]** Surgical Implications of Portal Vein Variations and Liver Segmentations: A Recent Update. *PMC* PMC5376876。Couinaud 八段依門脈與肝靜脈分布；肝靜脈為段間平面（intersegmental）、門脈分支為段內中央（intrasegmental）。
[^6]: **[Tier 1]** Living Donor Liver Transplantation: Preoperative Planning and Postoperative Complications. *AJR* 2018。DOI: 10.2214/AJR.18.21064。RIHV 引流 seg 6/7、可單或多條；引流 MHV 的 V5/V8 大屬支（≥5 mm）與 accessory hepatic vein（≥3 mm）右葉移植常需重建以防瘀血。
[^7]: **[Tier 1]** Budd-Chiari Syndrome: Spectrum of Imaging Findings. *AJR* 2007。DOI: 10.2214/AJR.05.0168。BCS 直接徵象＝肝靜脈/IVC 阻塞與肝內側枝（spider-web、comma-shaped）、間接徵象＝尾葉肥大與不均勻強化；判讀前須辨識正常肝靜脈與變異以免誤判。
[^8]: *Atlas of Applied Internal Liver Anatomy*, p.149-194（2018 交換考題詳解 p.36 引用；Tier 3 教科書）。segment 5 可引流入 MHV、RHV、accessory inferior RHV，不引流入 LHV（LHV 屬左外側段引流）。

## 精確生成提示詞

```text
Use case scientific-educational. ONE landscape 16:9 Traditional Chinese medical teaching infographic. White background navy titles teal accents, large readable labels with ample spacing. Title「右下肝靜脈：另一條直入 IVC 的路」. Abstract drainage network.「右葉後下部」→「右下肝靜脈 RIHV」→「IVC」. Separate upperparallelpath「右肝靜脈 RHV」→IVC. Bottom「變異引流影響術前規劃；存在 RIHV 不等於 RHV 缺如。」 No percentages.. STRICT: only specified claims. No invented anatomy, extra text, treatment algorithm or thresholds. All visuals labelled schematics, no simulated patient scans. Footer MUST exactly「教學示意圖｜待醫師覆核」visible with margin.
```

## 圖像修正提示詞

```text
Replace entire liver organ and vessels with two independent abstract flow paths. Top: box「肝右葉」→ box「右肝靜脈 RHV」→ shared box「IVC」. Bottom: box「右葉後下部」→ box「右下肝靜脈 RIHV」→ same IVC box. No connection between RHV and RIHV upstream, no liver anatomy picture. Preserve title and bottom caveat and footer. Label「引流路徑示意」.
```
