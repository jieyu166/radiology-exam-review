---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-24
source_concept: breast-normal-anatomy
source_sha256: 229ee19ee805428a01ab939535ee95ad657398b06e07a8e4eab417acfe8ac807
generation_method: builtin-imagegen
---

# 乳房基本結構：從腺葉到 TDLU

![[summary-graphics/images/batch40-20260924-breast-normal-anatomy-v1.png]]

來源與考題：[[concepts/breast-normal-anatomy]]
圖片管理：[[summary-graphics/assets/asset-78b1733cf3c80077]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

經兩輪修正，改成腺葉包含小葉、小葉包含腺泡的集合圖；讀回 TDLU 定義與 Cooper 韌帶支持功能。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: 官方2016詳解；Breast Imaging (Bassett LW et al.), p.224-226（題目所引）——乳房由15-25個腺葉組成（非5-10個）各自匯入獨立主乳管終於乳頭；Cooper氏韌帶定義；小葉為功能單位（終末導管+腺泡）；組織組成與乳攝偵測敏感度關聯。
[^2]: Bell D, et al. *Breast*. Radiopaedia, rID-25714, DOI 10.53347/rID-25714（輔助來源）——乳房為 apocrine 腺、主要由脂肪與腺體組成，**成人乳房約 14-18 個 lactiferous lobes、各 lobe 由數個 lobule、各 lobule 由數個 acinus 組成、匯入分支導管收斂至單一主乳管**；Cooper's ligaments 為結締組織支持——佐證腺葉數遠多於「5-10」（文獻分歧 14-18 至 15-25）。
[^3]: **Tier 1** Ramsay DT, Kent JC, Hartmann RA, Hartmann PE. *Anatomy of the lactating human breast redefined with ultrasound imaging*. J Anat 2005;206(6):525-34（據 PubMed，DOI [10.1111/j.1469-7580.2005.00417.x](https://doi.org/10.1111/j.1469-7580.2005.00417.x)；PMC1571528；實際查證 accessed 2026-07-04）——以超音波重新界定哺乳期乳房解剖（21 名哺乳婦）：**主乳管數約 9.6±2.9（左）/9.2±2.9（右）、管徑約 1.9 mm、乳管於乳暈半徑內即分支（首支距乳頭 8.0±5.5 mm）、無典型集乳竇（sinus）**；乳管淺表易壓、管內回音為乳汁脂肪球；腺體/脂肪分布個體間差異大但同人兩側相近；指出**舊解剖文獻之不一致影響乳房生理、哺乳管理與超音波判讀**。佐證乳管數與型態之現代修訂（對照經典 15-25 腺葉之說）。原「官方/Radiopaedia」弱來源已由本次 J Anat DOI Tier 1 查核升級。

## 精確生成提示詞

```text
Create one professional Traditional Chinese radiology teaching Summary infographic, 16:9 landscape, opaque white background, navy headings and teal accents, large legible text, generous margins. Use clean conceptual illustrations, not fake patient scans. Do not add clinical claims, citations, invented source names, numerical thresholds or decorative molecular structures. Title exactly「乳房基本結構：從腺葉到 TDLU」. Content and visual specification: Clean threelevel zoomdiagram「腺葉 Lobe → 小葉 Lobule → 腺泡 Acini」, finalgrapelikecluster linkedto terminalduct label「TDLU：終末導管與小葉單位」. Smallsidecard「Cooper 韌帶：結構支持」withribbonicon. No counts. Bottom「結構層級與影像組成分開記。」 Footer exactly「教學示意圖｜待醫師覆核」. All anatomy schematics must be simplified and accurate; prefer relationship diagrams to uncertain realistic anatomy.
```

## 圖像修正提示詞

```text
Edit this infographic to correct the identified error. Keep Traditional Chinese, 16:9 opaque white background, navy/teal style. Replace the incorrect bottom hierarchy chain lobe→lobule→acini→TDLU with TWO separate lines: 腺葉含小葉；小葉含腺泡 and TDLU＝終末導管＋小葉. Do not show TDLU as a smaller structure after acini. Preserve rest. Footer exactly 教學示意圖｜待醫師覆核. Do not add extra claims.

Second edit:
Simplify this infographic to remove inaccurate anatomical hierarchy illustrations. DELETE all breast/lobule/acini zoom pictures, the explanatory paragraphs, and bottom boxes. Replace left two thirds with a single abstract nesting diagram: large outlined rectangle labelled 腺葉 Lobe containing three medium circles labelled 小葉 Lobule; one medium circle contains small pink dots labelled 腺泡 Acini. Below it a separate text box TDLU＝終末導管＋小葉. Do not label an entire lobule as acini. Keep right Cooper ligament card with text 連接皮膚與深部筋膜，提供結構支持. Title 乳房基本結構：腺葉、小葉與 TDLU. Bottom 腺葉含小葉；小葉含腺泡. Footer 教學示意圖｜待醫師覆核. Use large Traditional Chinese text, navy/teal, opaque white. Add no additional paragraphs.
```
