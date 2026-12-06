---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-25
source_concept: pulmonary-fibrosis-signs
source_sha256: cecf38cafb3501cb561917c9556a963450849c5d0c21cb42ba23379fbab176e1
generation_method: builtin-imagegen
---

# 肺纖維化｜四個影像線索

![[summary-graphics/images/batch20b-20260925-pulmonary-fibrosis-signs-v1.png]]

來源筆記：[[concepts/pulmonary-fibrosis-signs]]

圖片管理：[[summary-graphics/assets/asset-1e4e467261d01094]]

相關題目：請由 [[concepts/pulmonary-fibrosis-signs]] 底部考題查詢查看。

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；不是醫師核准版本，尚未公開。

## 圖像讀回與覆核重點

四項徵象與限制文字可讀；容積減少與裂移位為示意，不是同一病人時間比較。

## 內容取捨

此篇為四徵象總覽，與蜂巢肺專圖互補；不使用缺乏來源的 eponym 或分級。

## 來源紀錄

以下保留原概念筆記的引用以供回查；本輪未重新驗證全部醫學主張，原有查證日期與全文閱讀紀錄不代表本輪重新查證。

[^1]: HRCT 纖維化徵象一手來源（據 PubMed／Radiopaedia,實際查證 accessed 2026-06-20）：Devaraj A. *Imaging: How to Recognise Idiopathic Pulmonary Fibrosis*. Eur Respir Rev. 2014;23(132):215-219. doi:10.1183/09059180.00001514（HRCT 纖維化徵象、honeycombing 與 traction bronchiectasis 之鑑別、traction bronchiectasis 為預後預測）;Walsh SLF, et al. *Connective Tissue Disease Related Fibrotic Lung Disease: HRCT and PFT Prognostic Determinants*. Thorax. 2013;69(3):216-222. doi:10.1136/thoraxjnl-2013-203843（**traction bronchiectasis 嚴重度獨立預測 mortality、判讀者間一致度高於 honeycombing**）;*Traction bronchiectasis*. Radiopaedia.org（纖維化區內之支氣管/細支氣管擴張,一般視為**不可逆**）。**provenance**：本概念整合自演講筆記《Imaging for ILD》吳銘庭 2021-01-23;其『grade 1/2/3 周邊→中央分級』與『**Gatlin gun sign**』eponym 於 Radiopaedia/標準文獻查無對應（Gatlin gun 為演講術語、待補一手出處）。
[^2]: *Honeycombing (lungs)*. Radiopaedia.org（實際查證 accessed 2026-06-19）：「small adjacent **subpleural cystic** structures ... clustered in a row or stacked and with **shared walls** ... walls ... 1-3 mm ... basal lower lobes」;「a **single layer** of cysts is now considered sufficient」。
[^3]: 〔Tier 2 教學整合，accessed 2026-06-29〕The Radiology Assistant. *HRCT – Patterns of pulmonary fibrosis in ILD*. radiologyassistant.nl/chest/hrct/fibrosis-of-the-lung-on-hrct-imaging（纖維化核心徵象：reticulation、traction bronchiectasis、honeycombing、architectural distortion、volume loss;GGO 若為主導成分→提示替代診斷;honeycombing 判讀者間變異大、CT 蜂窩為 subpleural 群聚之囊狀氣腔,需謹慎與牽引性擴張/肺氣腫區分）。
[^4]: 〔Tier 1，accessed 2026-06-29〕Lynch DA, Sverzellati N, Travis WD, et al. *Diagnostic criteria for idiopathic pulmonary fibrosis: a Fleischner Society White Paper*. Lancet Respir Med. 2018;6(2):138-153. doi:10.1016/S2213-2600(17)30433-2（UIP 四分類：typical UIP 含 honeycombing;**probable UIP＝subpleural+basal reticulation＋周邊 traction bronchiectasis/bronchiolectasis 但無 honeycombing**,臨床相符時可不必外科切片;indeterminate;most consistent with non-IPF）。
[^5]: 〔Tier 1，accessed 2026-06-29〕Raghu G, Remy-Jardin M, Myers JL, et al. *Diagnosis of Idiopathic Pulmonary Fibrosis. An Official ATS/ERS/JRS/ALAT Clinical Practice Guideline*. Am J Respir Crit Care Med. 2018;198(5):e44-e68. doi:10.1164/rccm.201807-1255ST（HRCT 四類：UIP／probable UIP／indeterminate／alternative diagnosis;**典型 UIP＝subpleural+basal 為主、honeycombing**;提示替代診斷之分布與徵象列表）。
[^6]: 〔Tier 2 PMC，accessed 2026-06-29〕Hypersensitivity Pneumonitis 影像回顧（依 2020 ATS/JRS/ALAT 指引）, PMC9689332;及 NSIP/sarcoid 分布對照（The Radiology Assistant, HRCT common diagnoses）：**NSIP 下肺為主、常見 subpleural sparing（約 40%）**;**纖維化型 HP 上中肺/瀰漫、相對豁免肺基底、mosaic/air-trapping、小葉中心結節**;**sarcoidosis 上中肺＋支氣管血管周圍、淋巴道結節、淋巴結腫、honeycombing 較少**。

## 精確生成提示詞

```text
Create ONE polished landscape 1536x1024 Traditional Chinese Taiwan radiology teaching Summary infographic. White background, navy title, teal accents, clear textbook-style anatomical ILLUSTRATIONS, restrained orange pathological highlights, spacious readable typography. NOT a photograph, NOT simulated diagnostic CT/MRI/US images. No invented facts, no decorative nonsensical labels, no citations to unread websites. Use only the specified medical text. Footer exact「AI 教學示意｜待醫師覆核」. Title「肺纖維化｜四個影像線索」. Four equally sized drawn lung-detail tiles: reticulation fine intersecting interstitial lines; traction bronchiectasis widened irregular branching bronchi; honeycomb shared-wall subpleural cysts; volume loss smaller lung with displaced fissure. Exact text「網狀影 Reticulation」「牽引性支氣管擴張」「蜂巢肺 Honeycombing」「肺容積減少 Volume loss」. Bottom「整合徵象與分布；單一網狀影不足以定論」.
```

## 修正提示詞

```text
無額外修正提示詞。
```
