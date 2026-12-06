---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-25
source_concept: air-trapping
source_sha256: b102a70e53e1e093b4bee3c60de3f3719223580f326c8c861b0fc2fe7a31a161
generation_method: builtin-imagegen
---

# Air trapping｜呼氣時看差異

![[summary-graphics/images/batch20-20260925-air-trapping-v1.png]]

來源筆記：[[concepts/air-trapping]]

圖片管理：[[summary-graphics/assets/asset-41de08da11d28e76]]

相關題目：[[questions/2016/2016-202|2016-202]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；不是醫師核准版本，尚未公開。

## 圖像讀回與覆核重點

已讀回正常呼氣密度增加與滯留區持續低密度對比；保留少量氣體滯留非特定診斷。

## 內容取捨

不納入百分比與過度絕對的鑑別規則。

## 來源紀錄

以下保留原概念筆記的引用以供回查；本輪未重新驗證全部醫學主張，原有查證日期與全文閱讀紀錄不代表本輪重新查證。

[^1]: *Air trapping*. Radiopaedia.org（輔助來源；accessed 2026-06-18）：「**air-trapping of limited extent is common in normal individuals, occurring in ~50% of CT thorax**」;**輕度（<25%）可無症狀/臨床不顯著**;呼氣相顯現、以小葉界線分界;病態見於小氣道阻塞性病變（氣喘、COPD、支氣管擴張等）。
[^2]: Tier 1。Kligerman SJ, et al. *Mosaic Attenuation: Etiology, Methods of Differentiation, and Pitfalls.* RadioGraphics 2015;35(5):1360-1380. DOI: 10.1148/rg.2015140308（查證至摘要／文獻通論層級）：mosaic attenuation 三大成因為小氣道病、浸潤性、阻塞性血管病；呼氣相 CT 用以鑑別 air trapping；小氣道病低密度區為異常、呼氣相滯留肺不隨正常肺縮小。
[^3]: Tier 1。Lee GM, et al. *Mosaic Attenuation Pattern: A Guide to Analysis with HRCT.* Radiol Clin North Am 2022;60(6):963-978. PMID: 36202482; DOI: 10.1016/j.rcl.2022.06.009（摘要層級）：三成因＝細支氣管炎（cellular/constrictive）、任何急慢性 GGO、CTEPH 等血管病；呼氣相為關鍵鑑別技術。
[^4]: Tier 1。Arakawa H, Webb WR. *Expiratory high-resolution CT scan.* AJR 2000;175(6):1537-1543. DOI: 10.2214/ajr.175.6.1751537（摘要層級）：呼氣相 HRCT 對偵測 air trapping／小氣道病的診斷價值；正常肺呼氣相密度上升、滯留肺維持低密度且體積不縮。
[^5]: Tier 2。Grosse A, et al. 與 PMC5548246 *Mosaic Pattern of Lung Attenuation on Chest CT in Patients with Pulmonary Hypertension*（PMC，accessed 2026-06-29）：CTEPH 馬賽克衰減的低密度（少血流）區血管口徑明顯變細、高密度（高灌流）區血管較粗；呼氣相無 air trapping，全肺體積均勻縮小，可與小氣道病鑑別。
[^6]: Tier 2／Tier 1 章節。*Imaging of Hypersensitivity Pneumonitis* 與 HRCT in HP（Radiol Clin North Am 2016;54(6), PMID: 27719974, DOI: 10.1016/j.rcl.2016.05.013；PMC6571018，accessed 2026-06-29）：head-cheese／三密度徵＝毛玻璃＋air trapping＋正常肺三種衰減地圖狀分界；air trapping 可見於高達 ~75% HP 病人；慢性期中上肺野為主。

## 精確生成提示詞

```text
Use case: scientific-educational. Create ONE polished landscape 16:9 medical Summary infographic for a Traditional Chinese radiology Obsidian vault. White background, navy/teal headings, restrained coral pathological highlights, large crisp Traditional Chinese typography with English medical labels. Attractive anatomically meaningful illustrations occupy at least half; concise text panels. It is a teaching SCHEMATIC, NOT a real scan or diagnosis. No invented facts, statistics, references or extra text. All labels exactly as supplied; no numbered citations. Include small but clearly readable footer verbatim: 「教學示意｜待醫師覆核」. Title verbatim: Air trapping｜呼氣時看差異. Composition: Two equally scaled schematic axial lung diagrams inspiration and expiration. Normal lung region smaller/denser on expiration; trapped region remains dark with less volume reduction. Lung outlines correct, no fabricated CT labels.. Text verbatim (one phrase per panel; bars separate labels): 吸氣：肺含氣量增加|呼氣：正常肺變小、密度增加|Air trapping：局部仍低密度、縮小較少|重點：比較吸氣與呼氣影像|少量氣體滯留不等於特定疾病. Use only clearly drawn vector-like anatomical illustration, absolutely no photorealistic synthetic CT/MRI/US scans. No extra anatomical labels.
```

## 修正提示詞

```text
無額外修正提示詞。
```
