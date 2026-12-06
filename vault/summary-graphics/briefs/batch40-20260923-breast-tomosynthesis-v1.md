---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-23
source_concept: breast-tomosynthesis
source_sha256: 6b74a0dadfaafd3d18ac7aa396596e4c061245d370937fbca0e294726a1c88e1
generation_method: builtin-imagegen
---

# DBT：把組織重疊拆成薄層

![[summary-graphics/images/batch40-20260923-breast-tomosynthesis-v1.png]]

來源與考題：[[concepts/breast-tomosynthesis]]
圖片管理：[[summary-graphics/assets/asset-7e5b6275047bd77a]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

DBT 多角度投影及逐層檢視示意；保留並非所有病灶皆可因此定性之限制。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: （Tier 輔助）*Digital breast tomosynthesis*. Radiopaedia.org（實際查證 accessed 2026-06-17）：DBT 以薄切片消除 summation,**改善腫塊形態與 architectural distortion 分析、降低 recall**;改善微鈣化「可見度」但**未提升其形態/分布評估**（masses 與 distortion 才是 morphological 分析受益者）。
[^2]: （Tier 2，免費 PMC review）Gao Y, et al. *Digital Breast Tomosynthesis: an Overview*. PMC8272763（accessed 2026-06-29）：多角度 15–60° 低劑量投影重建 ~1 mm 薄層去 summation;緻密乳房偵測率 +29%;OTST 6.1→8.0、STORM 5.3→8.1/1000、STORM false-positive −17%;DBT 偵測 architectural distortion 惡性率 10.2% vs FFDM 43.4%（各研究 6.8–50.7%）;synthesized 2D 劑量降 ~45%;DBT 單獨不可靠評估微鈣化、spot magnification FFDM 仍必要;判讀時間約倍增、檔案 200–450 MB、加 2 view 劑量增約 2 倍、step-and-shoot motion artifact、手術夾 ripple/皮膚假性增厚偽影。
[^3]: （Tier 2，免費 PMC review）Hooley RJ, et al. *Digital Breast Tomosynthesis: Lessons Learned from Early Clinical Implementation*. PMC4319526（accessed 2026-06-29）：callback 10.4%→8.8%（約 −24%,OR 1.24,P<.001）;Oslo 試驗整體癌偵測 +27%、侵襲癌 +40%;判讀時間約倍增;微鈣化偵測文獻分歧;synthesized 2D 與 DBT＋傳統 2D 準確度相當,可免額外曝照;逐層 scroll 定位病灶深度供標靶處置。
[^4]: Friedewald SM, et al. *Breast Cancer Screening Using Tomosynthesis in Combination With Digital Mammography.* JAMA 2014;311(24):2499-2507（Tier 1 原始研究；2018 交換考題詳解 p.12 引用）。DBT+FFDM 併用 recall rate 10.7% vs FFDM 單獨 10.3%(p=0.26)；癌偵測率 3.8/1000 vs 1.8/1000(p=0.005)；PPV1 3.6% vs 1.8%(p=0.006)。2019 交換考詳解另引 Skaane P et al. Comparison of digital mammography alone and digital mammography plus tomosynthesis in a population-based screening program. Radiology 2013;267:47-56：判讀時間 45秒(2D) vs 91秒(2D+3D，約2倍)；偵測率 6.1(2D) vs 8.0(2D+3D)/1000；額外偵測25例侵襲癌（約增40%）。
[^5]: 2019 交換考詳解；Breast Tomosynthesis E-Book, p.28：Tomosynthesis 對 focal asymmetry 陽性病灶之 recall rate 降幅最大。

## 精確生成提示詞

```text
Use case scientific-educational. ONE landscape 16:9 Traditional Chinese medical teaching infographic. White background navy titles teal accents, large readable labels with ample spacing. Title「DBT：把組織重疊拆成薄層」. Left abstract overlapping whiteblobs flattenedprojection「2D：組織疊加」. Right separatedstack slices「DBT：逐層檢視」. Scannerangularprojection iconabove. Bottom「減少重疊，不代表所有病灶都更容易定性。」 No doseclaims.. STRICT: only specified claims. No invented anatomy, extra text, treatment algorithm or thresholds. All visuals labelled schematics, no simulated patient scans. Footer MUST exactly「教學示意圖｜待醫師覆核」visible with margin.
```

## 圖像修正提示詞

```text
本圖無額外編輯提示詞。
```
