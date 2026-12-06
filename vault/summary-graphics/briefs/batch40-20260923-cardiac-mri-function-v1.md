---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-23
source_concept: cardiac-mri-function
source_sha256: 3d5911c0fc44b0e8f05de0eb0b025c06c8ae2c2db586245bfd6a80442fd51762
generation_method: builtin-imagegen
---

# Cine CMR：從容積到射出分率

![[summary-graphics/images/batch40-20260923-cardiac-mri-function-v1.png]]

來源與考題：[[concepts/cardiac-mri-function]]
圖片管理：[[summary-graphics/assets/asset-5319a0d09dfb4f80]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

EDV、ESV 與 EF=(EDV−ESV)/EDV×100% 公式可讀；短軸容積示意與完整涵蓋提醒保留。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: 心臟 MR 功能評估（Radiopaedia *cardiac MRI*／心臟影像教科書）：cine SSFP 短軸堆疊以 Simpson 法量化,**為 RV/LV 容積與 EF 的參考標準**,優於 echo（幾何假設）、CT（輻射/時間解析）、導管攝影（侵入）。
[^2]: Tier 2 教學文獻整合（PMC 開放全文）：*Cardiac MRI: An Alternative Method to Determine the Left Ventricular Function*（Diagnostics 2023, PMC10137814, doi:10.3390/diagnostics13081437）＋ MRIquestions *Ventricular function*：LV/RV 功能研究以 bSSFP/TrueFISP cine、2/3/4-chamber 定位後取 8–12 層短軸堆疊（自二尖瓣至心尖、整個心動週期）為核心;局部室壁運動於 cine 分節評估;LGE 看疤痕、T1/T2 mapping 看瀰漫病變屬組織特徵化分工。
[^3]: Tier 1/2 指引層級（SCMR 2025 reference values, *J Cardiovasc Magn Reson* 2025, PMC12159681, doi:10.1016/j.jocmr.2025.101868）：成人 LVEF 男 66±7%（53–79）、女 67±6%（55–80）;RVEF 男 60±9%（44–77）、女 63±7%（49–77）;所有容積/質量以 BSA 標準化並男女分列;乳頭肌/肌小樑須一致歸入心肌質量「或」血池容積、不可重複計入。
[^4]: Tier 2 開放文獻（Circ Cardiovasc Imaging 2024 meta-analysis, doi:10.1161/CIRCIMAGING.123.016090,及對應 Simpson 法乳頭肌討論 PMC4044521）：乳頭肌計入血池會高估 EDV/ESV 並略低估 EF;將乳頭肌排除於血池量得之 EF 平均約高出數個百分點（文獻引約 6%）,故乳頭肌/肌小樑處理慣例顯著影響 LV 參數,前後須一致。
[^5]: Tier 1/2 文獻（*Role of CMR in Native Valvular Regurgitation*, Front Cardiovasc Med 2022, doi:10.3389/fcvm.2022.881141;JACC: Cardiovascular Imaging 2021, doi:10.1016/j.jcmg.2020.09.029）：瓣膜逆流以 2D PC velocity mapping 於瓣上垂直切面直接量逆流量/逆流分率,或用 cine SV 減前向流之間接法,VENC 須避免 aliasing,4D flow 為進階全方向流速;心肌應變以 tagging/feature-tracking 量化。
[^6]: Tier 1 主流影像期刊（*Artifacts at Cardiac MRI: Imaging Appearances and Solutions*, RadioGraphics 2024, doi:10.1148/rg.230200, PMID 39745866;dark-rim 補充 MRIquestions）：心律不整/屏氣不佳致 ghosting 與 blurring,可改 real-time free-breathing cine;dark-rim artifact 為 Gibbs 疊加運動之心內膜下一過性低訊號,勿誤判灌注缺損;bSSFP 場不均勻造成 off-resonance banding,3T 尤甚,以 shimming／短 TR／frequency scout 緩解。

## 精確生成提示詞

```text
Use case scientific-educational. ONE landscape 16:9 Traditional Chinese medical teaching infographic. White background navy titles teal accents, large readable labels with ample spacing. Title「Cine CMR：從容積到射出分率」. Workflow stylized stackedrings in ED and ES then calculator. Text「短軸堆疊」「舒張末容積 EDV」「收縮末容積 ESV」「EF = (EDV − ESV) / EDV × 100%」. Bottom「左右心室皆需完整涵蓋；分割邊界會影響結果。」. STRICT: only specified claims. No invented anatomy, extra text, treatment algorithm or thresholds. All visuals labelled schematics, no simulated patient scans. Footer MUST exactly「教學示意圖｜待醫師覆核」visible with margin.
```

## 圖像修正提示詞

```text
本圖無額外編輯提示詞。
```
