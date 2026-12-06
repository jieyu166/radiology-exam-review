---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-25
source_concept: thymoma
source_sha256: 15632da6d9e66d09ba038ba22c7765fdd5331964efea2fd7d046e298faa67e54
generation_method: builtin-imagegen
---

# 胸腺瘤｜定位與侵犯範圍

![[summary-graphics/images/batch20-20260925-thymoma-v1.png]]

來源筆記：[[concepts/thymoma]]

圖片管理：[[summary-graphics/assets/asset-0800d8810113c506]]

相關題目：[[questions/2018/2018-383|2018-383]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；不是醫師核准版本，尚未公開。

## 圖像讀回與覆核重點

已讀回前血管腔、胸膜種植與 MG 關聯；橫斷與胸廓組合圖為簡化空間示意。

## 內容取捨

不沿用原文年齡數字與 decade 換算不一致之句子，不使用比例。

## 來源紀錄

以下保留原概念筆記的引用以供回查；本輪未重新驗證全部醫學主張，原有查證日期與全文閱讀紀錄不代表本輪重新查證。

[^1]: Radiology review manual, 6th ed., p.537（2018 交換考題詳解 p.292 引用；Tier 2 教科書）。胸腺瘤典型好發於50-60歲(5th-6th decades)、無性別偏好；與myasthenia gravis密切相關；可能無臨床症狀；前縱膈邊界清楚腫塊。
[^2]: **Tier 1** Goldstein AJ, Oliva I, Honarpisheh H, Rubinowitz A. *A tour of the thymus: a review of thymic lesions with radiologic and pathologic correlation*. Can Assoc Radiol J 2014;66(1):5-15（據 PubMed，DOI [10.1016/j.carj.2013.09.003](https://doi.org/10.1016/j.carj.2013.09.003)；實際查證 accessed 2026-07-04）——加拿大放射學會期刊影像-病理對照回顧：胸腺瘤位於前縱膈、CT 呈邊界清楚軟組織腫塊可伴鈣化/囊變，侵犯性者見包膜外浸潤與胸膜種植；MR 有助區分囊實成分並鑑別胸腺增生/正常胸腺與胸腺上皮腫瘤，避免不必要之追蹤。原「Radiology review manual 教科書」弱來源已由本次 DOI Tier 1 查核升級。

## 精確生成提示詞

```text
Use case: scientific-educational. Create ONE polished landscape 16:9 medical Summary infographic for a Traditional Chinese radiology Obsidian vault. White background, navy/teal headings, restrained coral pathological highlights, large crisp Traditional Chinese typography with English medical labels. Attractive anatomically meaningful illustrations occupy at least half; concise text panels. It is a teaching SCHEMATIC, NOT a real scan or diagnosis. No invented facts, statistics, references or extra text. All labels exactly as supplied; no numbered citations. Include small but clearly readable footer verbatim: 「教學示意｜待醫師覆核」. Title verbatim: 胸腺瘤｜定位與侵犯範圍. Composition: Axialthoraxschematicshowsfocalprevascularmass; smallchestfrontaldiagramhighlightspleuralnodulesforinvasivepattern; clinicalMGicon. Highly legible sparse panels.. Text verbatim (one phrase per panel; bars separate labels): 定位：前血管腔（prevascular）|CT：圓形或分葉軟組織腫塊|可伴鈣化、囊變|主動看：包膜外浸潤與胸膜種植|臨床關聯：myasthenia gravis|MRI 可協助區分囊性與實性成分. Only clearly drawn medical illustrations; no photorealistic synthetic scans. No extra labels.
```

## 修正提示詞

```text
無額外修正提示詞。
```
