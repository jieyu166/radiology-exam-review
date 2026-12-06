---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-23
source_concept: fnac-vs-core-needle-biopsy
source_sha256: 0d1beafd82e7256a13e751685804928017d846c0b7f33105df5bb1700873f65d
generation_method: builtin-imagegen
---

# FNAC 與 Core biopsy：取得的材料不同

![[summary-graphics/images/batch40-20260923-fnac-vs-core-needle-biopsy-v1.png]]

來源與考題：[[concepts/fnac-vs-core-needle-biopsy]]
圖片管理：[[summary-graphics/assets/asset-ce659012caa1b5b4]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

FNAC 細胞學材料與 core 組織架構分開；未提供穿刺操作指示。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: 官方 2020 詳解（北榮）；Ref: Berg WA, et al. Diagnostic Imaging: Breast, 2006, V-2-41（題目所引）——FNAC 最適 US 導引、快且安全、亦可抽囊液；MR 導引多用於 core needle biopsy（已由下述一手來源查核佐證）。
[^2]: Mitra S, Dey P. *Fine-needle aspiration and core biopsy in the diagnosis of breast lesions: a comparison and review of the literature*. CytoJournal 2016;13:18, DOI 10.4103/1742-6413.189637（PMID 27651820, 開放全文；accessed 2026-07-03）——FNAC 敏感度/特異度受取樣與 cytopathologist 經驗影響、整體不確定度較 CNB 高；CNB 提供組織結構與分級、於 gray zone（B3/C3 以上）較能定診；FNAC 於明確良性（fibroadenoma）與囊液抽取有其優勢。

## 精確生成提示詞

```text
Use case scientific-educational. ONE landscape 16:9 Traditional Chinese medical teaching infographic. White background navy titles teal accents, large readable labels with ample spacing. Title「FNAC 與 Core biopsy：取得的材料不同」. Two nonprocedural specimenicons. FNAC small dropletofscatteredcells「細胞學材料」; Core cylinder of organizedtissue「保留組織架構」. Bottom「依臨床問題選擇；取樣品質與判讀經驗都影響結果。」 No needle insertion or accuracyclaims.. STRICT: only specified claims. No invented anatomy, extra text, treatment algorithm or thresholds. All visuals labelled schematics, no simulated patient scans. Footer MUST exactly「教學示意圖｜待醫師覆核」visible with margin.
```

## 圖像修正提示詞

```text
本圖無額外編輯提示詞。
```
