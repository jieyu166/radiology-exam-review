---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-24
source_concept: breast-cancer-genetics
source_sha256: cc0ab3d8ba2a80ce6af450a3fede3eae9d987439cadc437760767ebbdf7c4d16
generation_method: builtin-imagegen
---

# BRCA1 與 BRCA2：染色體位置配對

![[summary-graphics/images/batch40-20260924-breast-cancer-genetics-v1.png]]

來源與考題：[[concepts/breast-cancer-genetics]]
圖片管理：[[summary-graphics/assets/asset-d4fac2b265575484]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

讀回確認 BRCA1 第 17 與 BRCA2 第 13 染色體，未加入個人風險數字。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: 官方2020詳解；Ref: Grainger & Allison's Diagnostic Radiology Essentials, 2nd ed., p.676-689; RadioGraphics DOI:10.1148/rg.2020190181; cancer.org 乳癌風險因子頁面（題目所引）——高風險基因BRCA1/BRCA2/TP53/PTEN/CDH1/STK11；中度風險基因ATM/CHEK2/PALB2；TP53胚系突變致Li-Fraumeni syndrome，為乳癌之罕見成因。
[^2]: 據 PubMed，Vegunta S, Bhatt AA, Choudhery SA, Pruthi S, Kaur AS. *Identifying women with increased risk of breast cancer and implementing risk-reducing strategies and supplemental imaging.* Breast Cancer. 2021;29(1):19-29. [DOI](https://doi.org/10.1007/s12282-021-01298-x)（綜述）。乳癌風險受基因（含 BRCA）、乳房密度、生活型態、生育荷爾蒙等影響；高風險（終生風險 ≥20%）者應加做輔助性乳房 MRI 篩檢；篩檢與預防須個別化並經共享決策。
[^3]: **Tier 1** 染色體位置與終生風險：Radiopaedia《Hereditary breast and ovarian cancer syndrome》逐字載「the tumor suppressor genes BRCA1 and BRCA2 are located on chromosomes 17 and 13, respectively」（實際查證 accessed 2026-07-10）；終生風險數據見官方 2021 詳解引 **RadioGraphics 2017;37:1005-1023**——BRCA1 帶原者 55–65%、BRCA2 約 45% 至 70 歲發病，一般族群平均終生風險約 12.3%。綜述／參考文章級。

## 精確生成提示詞

```text
Create one professional Traditional Chinese radiology teaching Summary infographic, 16:9 landscape, opaque white background, navy headings and teal accents, large legible text, generous margins. Use clean conceptual illustrations, not fake patient scans. Do not add clinical claims, citations, invented source names, numerical thresholds or decorative molecular structures. Title exactly「BRCA1 與 BRCA2：染色體位置配對」. Content and visual specification: Two large matching chromosome icons labels「BRCA1 → 17」「BRCA2 → 13」. SmallDNAshieldicon「腫瘤抑制基因」. Bottom「致病變異與遺傳風險相關；位置口訣不等於個人風險估算。」No penetrance riskfiguresorPALB2risk. Footer exactly「教學示意圖｜待醫師覆核」. All anatomy schematics must be simplified and accurate; prefer relationship diagrams to uncertain realistic anatomy.
```

## 圖像修正提示詞

```text
本圖無額外編輯提示詞。
```
