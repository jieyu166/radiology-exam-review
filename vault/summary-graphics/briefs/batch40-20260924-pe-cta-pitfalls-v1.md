---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-24
source_concept: pe-cta-pitfalls
source_sha256: 8776e4a62faff200ae2f5c28d99c95892bbd8d186adce73fbaa544aac97bd37c
generation_method: builtin-imagegen
---

# CTPA：先認對血管，再看缺損

![[summary-graphics/images/batch40-20260924-pe-cta-pitfalls-v1.png]]

來源與考題：[[concepts/pe-cta-pitfalls]]
圖片管理：[[summary-graphics/assets/asset-2d9de258abbe5251]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

已區分血液／對比劑混合與部分容積，讀回三種假影說明及肺血管辨識。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: Wittram C, Maher MM, Yoo AJ, Kalra MK, Shepard JO, McLoud TC. *CT Angiography of Pulmonary Embolism: Diagnostic Criteria and Causes of Misdiagnosis*. RadioGraphics. 2004;24(5):1219-1238. https://doi.org/10.1148/rg.245045008 （Tier 1 RadioGraphics；本機原文 PDF 已讀，accessed 2026-06-29）。
[^2]: 急性 PE 充盈缺損與管壁夾銳角、慢性夾鈍角且血管萎縮之判讀準則，Radiology Key《Imaging of Acute Pulmonary Embolism》章節（教科書摘錄，依開放網頁摘要查證、未讀全章紙本）。https://radiologykey.com/imaging-of-acute-pulmonary-embolism/ （accessed 2026-06-29）。
[^3]: Leng S, et al. *Prediction of chronic thromboembolic pulmonary hypertension with standardised evaluation of initial CTPA*（CTEPH 六項 CT 預測徵象：webs、arterial retraction、dilated bronchial arteries、pulmonary trunk dilatation、RV wall hypertrophy、flattened septum）. PMC8921171（Tier 2，開放全文已讀）. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8921171/ （accessed 2026-06-29）。
[^4]: Contrast opacification on thoracic CT angiography: challenges and solutions（transient interruption of contrast 機轉—深吸氣使 IVC 未顯影血優先回右心；與真栓子鑑別—同層多血管同步低顯影且管腔不膨脹；呼吸指令建議）. PMC5265191（Tier 2，開放全文已讀）. https://pmc.ncbi.nlm.nih.gov/articles/PMC5265191/ （accessed 2026-06-29）。

## 精確生成提示詞

```text
Create one professional Traditional Chinese radiology teaching Summary infographic, 16:9 landscape, opaque white background, navy headings and teal accents, large legible text, generous margins. Use clean conceptual illustrations, not fake patient scans. Do not add clinical claims, citations, invented source names, numerical thresholds or decorative molecular structures. Title exactly「CTPA：先認對血管，再看缺損」. Content and visual specification: Three simplecards「肺動脈：常伴支氣管」paired hollow airway andcontrastvessel;「肺靜脈：回流左心房」abstractflowarrow;「假影：混合、動作、部分容積」genericblur/slices. Bottom「低顯影不等於血栓；跨切面確認管腔與顯影品質。」Noacutechronicangles orabsoluteunopacifiedequalsPE. Footer exactly「教學示意圖｜待醫師覆核」. All anatomy schematics must be simplified and accurate; prefer relationship diagrams to uncertain realistic anatomy.
```

## 圖像修正提示詞

```text
Edit this infographic to correct the identified error. Keep Traditional Chinese, 16:9 opaque white background, navy/teal style. In the right artifact panel use exactly these captions: 混合：對比劑與未顯影血液混合 ; 動作：呼吸或心跳造成模糊 ; 部分容積：同一體素包含不同組織. Delete any explanation equating mixing with different structures in one pixel. Preserve other panels. Footer exactly 教學示意圖｜待醫師覆核. Do not add extra claims.
```
