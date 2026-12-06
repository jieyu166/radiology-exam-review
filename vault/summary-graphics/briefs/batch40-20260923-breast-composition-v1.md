---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-23
source_concept: breast-composition
source_sha256: 5a1a709a76fbd1b8dd450b0ad82729ba57be0f7d1b08d2a6665641b02ea1e2ed
generation_method: builtin-imagegen
---

# 乳房組成：a–d 與遮蔽效應

![[summary-graphics/images/batch40-20260923-breast-composition-v1.png]]

來源與考題：[[concepts/breast-composition]]
圖片管理：[[summary-graphics/assets/asset-1f5ea30a99479109]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

a–d 四類組織遮蔽示意，無固定百分比分類；不是實際乳攝。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: ACR BI-RADS Atlas 5th ed.（2013），Breast Composition：「a. almost entirely fatty;b. scattered areas of fibroglandular density;c. heterogeneously dense ... obscure small masses;d. extremely dense ... lowers the sensitivity」;「the **percentages estimates of dense tissue were replaced by** a description of subjectively estimated breast density」。
[^2]: *Breast density (classification)*. Radiopaedia.org（實際查證 accessed 2026-06-18）：a/b/c/d 定義;5th ed「percentages estimates ... were replaced by a description of subjectively estimated breast density」。
[^3]: ACR BI-RADS Atlas 5th ed. / The Radiology Assistant, *BI-RADS for Mammography and Ultrasound 2013*（開放全文已讀 accessed 2026-06-29，radiologyassistant.nl）：「use of percentages is discouraged, because ... more important to take into account the chance that a mass can be obscured ... than the percentage」;範例：纖維腺體 <50% 但上部夠緻密足以遮蔽小腫塊故定 **c**;BPE 屬 MRI 正常實質強化、與 density 為不同概念。
[^4]: McCormack VA, dos Santos Silva I 等及後續系統性回顧;*Mammographic breast density and the risk of breast cancer: a systematic review and meta-analysis*. PMC9530665（開放全文已讀 accessed 2026-06-29）：緻密度為獨立風險因子;extremely dense 相對 scattered（B）約 2 倍（~2.11×）乳癌風險。
[^5]: *Update on Breast Density, Risk Estimation, and Supplemental Screening*. AJR Am J Roentgenol（依摘要未讀全文 accessed 2026-06-29）DOI:10.2214/AJR.19.21994：dense breast（C/D）兼具遮蔽效應降低乳攝敏感度與獨立提高乳癌風險之雙重意義。
[^6]: ACR Appropriateness Criteria® *Supplemental Breast Cancer Screening Based on Breast Density: 2024 Update*. J Am Coll Radiol（依摘要未讀全文 accessed 2026-06-29）DOI:10.1016/j.jacr.2025.xxxxx（S1546-1440(25)00129-2）；acsearch.acr.org doc 3158166：MRI／AB-MRI 補充篩檢敏感度與 CDR 最高、extremely dense 獲益最大;US（含 ABUS）提升 CDR 但偽陽性高;DBT 增益不一致。
[^7]: DENSE trial（Bakker MF 等, *Supplemental MRI Screening for Women with Extremely Dense Breast Tissue*, N Engl J Med 2019）及後續 DENSE-2;與 ACR AC 2024 一致（依摘要未讀全文 accessed 2026-06-29）：extremely dense 補充 MRI 顯著降低間隔癌。
[^8]: U.S. FDA, *MQSA Final Rule — National Breast Density Reporting Standard*（開放全文已讀 accessed 2026-06-29，fda.gov / densebreast-info.org）：自 2024-09-10 起乳攝報告須以「dense／not dense」告知病人，說明緻密組織較難偵測癌、增加罹癌風險並提示可考慮補充影像。
[^9]: *Comparison of breast density assessments according to BI-RADS 4th and 5th editions and experience level*. PubMed 32733694;及 *Breast Density Evaluation ... AI Automated vs Human Visual Assessment*. PMC10146726（依摘要未讀全文 accessed 2026-06-29）：定性分級具觀察者間變異、受經驗影響，AI 自動化評估用以提升一致性。
[^10]: ACR BI-RADS Atlas 5th ed.（MRI）, BPE 分級 minimal/mild/moderate/marked;*From Variability to Standardization: ... Breast Density on Background Parenchymal Enhancement*（依摘要未讀全文 accessed 2026-06-29，medRxiv 2025.04.15.25325851）：BPE 為 MRI／對比乳攝上正常實質強化程度，與乳攝緻密度為不同概念、可不平行。

## 精確生成提示詞

```text
Use case scientific-educational. ONE landscape 16:9 Traditional Chinese medical teaching infographic. White background navy titles teal accents, large readable labels with ample spacing. Title「乳房組成：a–d 與遮蔽效應」. Four nonanatomical rounded grayscale square tissuepatches increasing brightfibroglandular islands labelled「a 幾乎全脂肪」「b 散在纖維腺體」「c 不均勻緻密」「d 極緻密」. Identicalsmallwhite spot progressivelyhidden. Bottom「緻密組織可能遮蔽病灶；分級不靠固定百分比。」 No patientbreasts.. STRICT: only specified claims. No invented anatomy, extra text, treatment algorithm or thresholds. All visuals labelled schematics, no simulated patient scans. Footer MUST exactly「教學示意圖｜待醫師覆核」visible with margin.
```

## 圖像修正提示詞

```text
本圖無額外編輯提示詞。
```
