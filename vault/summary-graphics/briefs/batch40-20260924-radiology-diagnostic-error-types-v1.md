---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-24
source_concept: radiology-diagnostic-error-types
source_sha256: 6f7ff3fd31214236674781463f4a903c5b4172b6f5eccadb2966a4957b9e646c
generation_method: builtin-imagegen
---

# 影像診斷錯誤：沒看到，或看錯意思

![[summary-graphics/images/batch40-20260924-radiology-diagnostic-error-types-v1.png]]

來源與考題：[[concepts/radiology-diagnostic-error-types]]
圖片管理：[[summary-graphics/assets/asset-4fbf9a80b8396784]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

已移除將 perceptual error 一律歸因於視線位置的說法；讀回兩類錯誤差異。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: *Errors in diagnostic radiology (classification)*. Radiopaedia.org，rID 31221，DOI [10.53347/rID-31221](https://doi.org/10.53347/rID-31221)（實際查證 accessed 2026-07-10）：採 Renfrew（1992）／Kim–Mansfield（2014）分類；其中 **type 4 under-reading（回溯可見的漏看）為最常見錯誤**，對應 perceptual/知覺型錯誤。
[^2]: **Tier 1** *Breast MRI: False-Negative Results and Missed Opportunities*. RadioGraphics 2021;41(3):645-664. DOI [10.1148/rg.2021200145](https://doi.org/10.1148/rg.2021200145)（實際查證正文 accessed 2026-07-10）：診斷放射學錯誤分 perceptual 與 cognitive(interpretive) 兩類；**perceptual error 最常見、占 60%–80%**；perceptual＝異常僅回溯可見、前瞻未偵測，成因為 subtle findings、satisfaction of search、workplace distractions、radiologist fatigue、poor lesion conspicuity；cognitive＝異常已偵測但意義誤判，成因為 lack of medical knowledge、radiologist bias、incorrect/incomplete clinical information。

## 精確生成提示詞

```text
Create one professional Traditional Chinese radiology teaching Summary infographic, 16:9 landscape, opaque white background, navy headings and teal accents, large legible text, generous margins. Use clean conceptual illustrations, not fake patient scans. Do not add clinical claims, citations, invented source names, numerical thresholds or decorative molecular structures. Title exactly「影像診斷錯誤：沒看到，或看錯意思」. Content and visual specification: Two panels sameabstractimagebrightspot:「Perceptual：異常未被偵測」eye lookingaway;「Cognitive：已看到，但解讀錯誤」eye pointsdotthen incorrectlabelicon. Bottom「搜尋與注意力，和知識／偏誤／臨床資訊，需分別檢視。」No rates or blame. Footer exactly「教學示意圖｜待醫師覆核」. All anatomy schematics must be simplified and accurate; prefer relationship diagrams to uncertain realistic anatomy.
```

## 圖像修正提示詞

```text
Edit this infographic to correct the identified error. Keep Traditional Chinese, 16:9 opaque white background, navy/teal style. Change lower LEFT caption from 視線未落在異常處，因此沒有發現 to 異常未被辨識；可能涉及搜尋或注意力. This is not always a gaze failure. Preserve everything else. Footer exactly 教學示意圖｜待醫師覆核. Do not add extra claims.
```
