---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-23
source_concept: post-void-residual
source_sha256: 0f725adb6afaa57aca8b3b80191df4549ef43a01e17f255cf14b2dc10c6c3349
generation_method: builtin-imagegen
---

# PVR：排尿後還剩多少

![[summary-graphics/images/batch40-20260923-post-void-residual-v1.png]]

來源與考題：[[concepts/post-void-residual]]
圖片管理：[[summary-graphics/assets/asset-df1371efb9437596]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

PVR 排尿後儘快量測、記錄；長×寬×高×0.52 與 cm→mL 單位正確，未以單值診斷。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: *Post-void residual*. Radiopaedia.org（rID 152111，DOI [10.53347/rID-152111](https://doi.org/10.53347/rID-152111)；實際查證 accessed 2026-07-06）：PVR 為排尿後膀胱內殘留尿量；**明確升高定義為超過 100–200 mL**；以超音波／膀胱掃描器估算。
[^2]: **Tier 1** Foster BR. *Benign Prostatic Hyperplasia* (Dx). STATdx, updated 09/02/25. Elsevier（經奇美 proxy 實際查證 accessed 2026-07-06）：膀胱／前列腺體積以**前列橢球體公式 長 × 寬 × 高 × 0.52** 估算；BPH 之膀胱出口阻塞可見**排尿後大量餘尿**、膀胱壁增厚小樑化、憩室與續發腎積水。
[^3]: *Sonography Exam Review: Physics, Abdomen, Obstetrics and Gynecology*（Hagen-Ansert）p295（交換考題所引來源）：正常成人排尿後餘尿量**不應超過約 20 mL**。
[^4]: Kaya E, Leslie SW, et al. *Bladder Post Void Residual Volume*. StatPearls（NCBI Bookshelf [NBK539839](https://www.ncbi.nlm.nih.gov/books/NBK539839/)；實際查證 accessed 2026-07-11）：成人 **<100 mL 正常、100–200 mL 可接受、>200 mL 排空不良、>300 mL 疑尿滯留、>400 mL 尿滯留**；兒童 **>20 mL** 即某程度異常（隨年齡而異）；並明言「兩性皆無公認之顯著升高 PVR 門檻、資料互相矛盾」。
[^5]: Lim CS, et al. *Normal postvoid residual urine in healthy adults*. Neurourol Urodynam. 2024;43(1)（PubMed [37767698](https://pubmed.ncbi.nlm.nih.gov/37767698/)，DOI [10.1002/nau.25294](https://doi.org/10.1002/nau.25294)；實際查證 accessed 2026-07-11）：n=515、36–89 歲。PVR 90th 百分位 **男 73.2 mL（25% BV）／女 60.5 mL（21% BV）**；95th **男 102.6／女 93.8 mL**；建議以 90th／95th 百分位作為正常 PVR 上限，超過者需進一步評估。
[^6]: **Tier 1（指引）** *EAU Guidelines on the Management of Non-neurogenic Male LUTS* — Diagnostic Evaluation. Uroweb（實際查證 accessed 2026-07-11）：因 test-retest 變異大且缺乏 outcome 研究，**尚未建立 PVR 治療門檻**（列為研究優先）；以 50 mL 為門檻預測膀胱出口阻塞之 **PPV 63%／NPV 52%**；基準 **PVR ≥ 350 mL** 與症狀進展相關；強烈建議測量 PVR 並追蹤趨勢。
[^7]: **Tier 1（指引，摘要層級）** *AUA Guideline: Management of LUTS Attributed to BPH*（2023 修訂；經指引檢索 accessed 2026-07-11，未親讀 PDF 全文）：PVR 列為 optional 檢查；**無普遍接受之「顯著 PVR」定義**、建議追蹤時間趨勢；任何殘尿量本身皆不強制侵入性治療。→ 待院內／登入核對原文全文。

## 精確生成提示詞

```text
Use case scientific-educational. ONE landscape 16:9 Traditional Chinese medical teaching infographic. White background navy titles teal accents, large readable labels with ample spacing. Title「PVR：排尿後還剩多少」. Beforeafter simple bladder icons latter smallfluid. Steps「排尿」「儘快量測」「記錄殘餘尿量」. Formula「估算體積 ≈ 長 × 寬 × 高 × 0.52」 note「長度用 cm，體積約為 mL」. Bottom「需結合症狀與量測條件；不以單一數值判斷原因。」. STRICT: only specified claims. No invented anatomy, extra text, treatment algorithm or thresholds. All visuals labelled schematics, no simulated patient scans. Footer MUST exactly「教學示意圖｜待醫師覆核」visible with margin.
```

## 圖像修正提示詞

```text
本圖無額外編輯提示詞。
```
