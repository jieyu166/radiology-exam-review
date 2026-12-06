---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-25
source_concept: chronic-pulmonary-thromboembolism
source_sha256: 7234eb8f64e7e555f6ba4c8b56d5dbb1fa187c3222163bd494583557ce9cba64
generation_method: builtin-imagegen
---

# 慢性肺栓塞｜血管與灌注一起看

![[summary-graphics/images/batch20b-20260925-chronic-pulmonary-thromboembolism-v1.png]]

來源筆記：[[concepts/chronic-pulmonary-thromboembolism]]

圖片管理：[[summary-graphics/assets/asset-fd6c4ed6ddd16e0d]]

相關題目：[[questions/2022/2022-431|2022-431]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；不是醫師核准版本，尚未公開。

## 圖像讀回與覆核重點

貼壁血栓、web/band 與灌注區塊已讀回；側枝的精確起源及周邊線狀陰影位置仍需覆核。

## 內容取捨

不由 CT 單獨診斷肺高壓；省略治疗建議。

## 來源紀錄

以下保留原概念筆記的引用以供回查；本輪未重新驗證全部醫學主張，原有查證日期與全文閱讀紀錄不代表本輪重新查證。

[^1]: 2019 交換考詳解。
[^2]: **Tier 1** Moore J, Altschul E, Remy-Jardin M, Raoof S. *Chronic Thromboembolic Pulmonary Hypertension: Clinical and Imaging Evaluation*. Clin Chest Med 2024;45(2):405-418（據 PubMed，DOI [10.1016/j.ccm.2024.02.012](https://doi.org/10.1016/j.ccm.2024.02.012)；實際查證 accessed 2026-07-04）——回顧 CTEPH 之臨床與影像徵象，含 CTPA 偏心性壁貼血栓、web/band、mosaic 灌注、PA 擴大與 RV 變化，及各影像模態(CTPA、DECT、V/Q)之優缺，強調其常被低估且診斷延遲。原「官方 2019 詳解」弱來源已由本次 DOI Tier 1 查核升級。
[^3]: *Chronic thromboembolic pulmonary hypertension*. Radiopaedia.org（實際查證 accessed 2026-07-06）：CT 徵象含偏心性機化血栓（貼附管壁，與急性 PE 中央「polo mint sign」對比）、完全阻塞之 pouch defect、部分阻塞、狹窄（管徑不一/管壁不規則）、管腔內纖維 web 與 band、中央/近端肺動脈擴張（男 ≥29 mm、女 ≥27 mm）。慢性阻塞造成的是狹窄後**擴張**（post-stenotic dilatation）而非狹窄後變窄。

## 精確生成提示詞

```text
Create ONE polished landscape 1536x1024 Traditional Chinese Taiwan radiology teaching Summary infographic. White background, navy title, teal accents, clear textbook-style anatomical ILLUSTRATIONS, restrained orange pathological highlights, spacious readable typography. NOT a photograph, NOT simulated diagnostic CT/MRI/US images. No invented facts, no decorative nonsensical labels, no citations to unread websites. Use only the specified medical text. Footer exact「AI 教學示意｜待醫師覆核」. Title「慢性肺栓塞｜血管與灌注一起看」. Four illustrated cards with pulmonary artery cutaway and lung:「偏心貼壁血栓，可鈣化」「管腔內 web／band」「馬賽克灌注」「周邊線狀陰影、側枝血管」. Bottom「CT 徵象提示慢性病變；CTEPH 須整合血流動力學與臨床」.
```

## 修正提示詞

```text
無額外修正提示詞。
```
