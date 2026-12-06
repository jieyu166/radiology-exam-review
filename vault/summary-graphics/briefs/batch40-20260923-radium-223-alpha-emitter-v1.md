---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-23
source_concept: radium-223-alpha-emitter
source_sha256: f0e393ae45c9d0bcc80ea3ef2f7d13fb576b5298a365019ea6778417e7f27a4e
generation_method: builtin-imagegen
---

# Ra-223：骨定位與 α 放射

![[summary-graphics/images/batch40-20260923-radium-223-alpha-emitter-v1.png]]

來源與考題：[[concepts/radium-223-alpha-emitter]]
圖片管理：[[summary-graphics/assets/asset-800c058978849d69]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

Ra-223 鈣模擬、骨轉換處沉積與局部 α 作用為機轉圖，未提供用藥適應症。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: *Radium-223 dichloride*. Radiopaedia.org（實際查證 accessed 2026-07-05）——Xofigo（Bayer）為核准治療攝護腺癌症狀性骨轉移（無內臟病）之放射藥物；模擬鈣、與羥基磷灰石結合於高骨轉換處；高能 α 粒子造成雙股 DNA 斷裂；半衰期 11.4 天、α decay（95.3% 能量為 α）、α 最大射程 <100 μm（<10 細胞直徑）。
[^2]: **Tier 1** Poeppel TD, Handkiewicz-Junak D, Andreeff M, et al. *EANM guideline for radionuclide therapy with radium-223 of metastatic castration-resistant prostate cancer.* Eur J Nucl Med Mol Imaging. 2018;45(5):824–845（DOI [10.1007/s00259-017-3900-4](https://doi.org/10.1007/s00259-017-3900-4)，PubMed 查證 accessed 2026-07-05）——Ra-223 為靶向 α 治療、選擇性沉積於高骨轉換之骨轉移；α 之高 LET（≈80 keV/μm）造成高頻率雙股 DNA 斷裂、射程 <100 μm（<10 細胞直徑）限制正常組織傷害；ALSYMPCA 證實存活效益、低骨髓抑制。

## 精確生成提示詞

```text
Use case scientific-educational. ONE landscape 16:9 Traditional Chinese medical teaching infographic. White background navy titles teal accents, large readable labels with ample spacing. Title「Ra-223：骨定位與 α 放射」. Three molecularicons「鈣模擬物」→「骨轉換活躍處沉積」→「局部 α 粒子作用」. Alpha shorttracks near generic bone mineral NOThumans. Bottom「機轉示意；不是治療適應症或用藥指引。」 No uniqueapprovedclaim numbersorothernuclides.. STRICT: only specified claims. No invented anatomy, extra text, treatment algorithm or thresholds. All visuals labelled schematics, no simulated patient scans. Footer MUST exactly「教學示意圖｜待醫師覆核」visible with margin.
```

## 圖像修正提示詞

```text
本圖無額外編輯提示詞。
```
