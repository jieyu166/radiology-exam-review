---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-23
source_concept: breast-asymmetry
source_sha256: 323846d40c667a2d177e8855a1fd8ed5318f979c02de1fbd7b2d9f1b47cad9b0
generation_method: builtin-imagegen
---

# 乳攝不對稱：投影與時間都要看

![[summary-graphics/images/batch40-20260923-breast-asymmetry-v1.png]]

來源與考題：[[concepts/breast-asymmetry]]
圖片管理：[[summary-graphics/assets/asset-b794150614184fd3]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

四類不對稱以投影與時間比較；已改抽象組織圖塊，避免不準確乳攝解剖。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: 教科書／圖譜級。ACR BI-RADS Atlas 5th ed.（2013）, Mammography — Asymmetries：focal asymmetry「visible on and has a similar shape on different mammographic projections ... lacks the **convex-outward borders** ... borders are **concave-outward**」;developing asymmetry「new, larger, or more conspicuous ... **Approximately 15%** ... malignant ... Absence of a sonographic correlate ... should not avert biopsy」;asymmetry「seen on only one projection」、global asymmetry 多為正常變異。
[^2]: 期刊原始系列（一級）。Leung JWT, Sickles EA. *Developing Asymmetry Identified on Mammography: Correlation with Imaging Outcome and Pathologic Findings.* AJR Am J Roentgenol 2007;188(3):667–675. DOI:10.2214/AJR.06.0413。發展性不對稱：篩檢偵測 PPV1 ~12.8%、診斷性偵測 PPV1 ~26.7%;「the likelihood of malignancy is sufficiently high to justify recall and biopsy」、「Normal sonographic findings do not exclude malignancy in the case of developing asymmetry」。
[^3]: 期刊回顧（RadioGraphics,一級）。Chesebro AL, Winkler NS, et al. *Developing Asymmetries at Mammography: A Multimodality Approach to Assessment and Management.* RadioGraphics 2016;36(2):322–334. DOI:10.1148/rg.2016150123。四型分類、評估流程（spot compression → lateral/rolled views → DBT → targeted US → MRI）、「lack of a US correlate should not preclude biopsy of a developing asymmetry」。
[^4]: 期刊（一級,輔助佐證無 US 對應之惡性率）。*Suspicious Ultrasound-Occult Non-Calcified Mammographic Masses, Asymmetries, and Architectural Distortions Are Moderate Probability for Malignancy.* Cancers (Basel) 2024。無 US 對應之 asymmetry 惡性率 44/194（22.7%）,屬 BI-RADS 4b 中度機率,支持切片建議。
[^5]: ACR BI-RADS Atlas 2013, Page 86（2018 交換考題詳解 p.285 引用；Tier 1 圖譜）。focal asymmetry範圍<一象限、global asymmetry範圍≥一象限(多為normal variant)；typically benign calcifications含round/rim/dystrophic/milk of calcium；architectural distortion可與asymmetry或鈣化並存。
[^6]: **Tier 1** *Nonmass Findings at Breast US: Definition, Classifications, and Differential Diagnosis.* RadioGraphics. 2020;40(2)（DOI [10.1148/rg.2020190125](https://doi.org/10.1148/rg.2020190125)；vault PDF「2020 RG Nonmass Findings at Breast US」；查證 accessed 2026-07-10）——**最常於超音波上呈 non-mass 表現之乳攝病灶＝鈣化、focal／developing asymmetry、architectural distortion**；spiculated mass 屬 mass（腫塊）表現而非 non-mass。
[^7]: **Radiopaedia（公開）**：Weerakkody Y, Kruger G. *Asymmetry (mammography)*. Radiopaedia.org, rID 15627, DOI [10.53347/rID-15627](https://doi.org/10.53347/rID-15627)（last revised 23 Mar 2023；accessed 2026-07-10）。乳房不對稱為單側纖維腺體緻密之形態學描述譜；含 asymmetry（僅單一投影）、focal asymmetry、global asymmetry、developing asymmetry 四型，佐證概念之四型分類與惡性度排序。

## 精確生成提示詞

```text
Use case scientific-educational. ONE landscape 16:9 Traditional Chinese medical teaching infographic. White background navy titles teal accents, large readable labels with ample spacing. Title「乳攝不對稱：投影與時間都要看」. Four panels with abstract projection cards only.「Asymmetry：單一投影」「Focal：兩個投影的局部不對稱」「Global：較大範圍不對稱」「Developing：新出現或更顯著」. Firstonecard; secondtwo; thirdlargepatch; fourtholdnewpairedpatch. Bottom「比對前片與追加影像，釐清重疊或真實變化。」 No managementcategories.. STRICT: only specified claims. No invented anatomy, extra text, treatment algorithm or thresholds. All visuals labelled schematics, no simulated patient scans. Footer MUST exactly「教學示意圖｜待醫師覆核」visible with margin.
```

## 圖像修正提示詞

```text
Preserve all text and four columns. Replace the breast-shaped anatomical images with abstract rectangular gray tissue patches with pale irregular asymmetry areas, and label them「投影示意」. No breast outlines, no pectoral muscles. Keep one patch for single-view, paired patches for two-view, broad patch for global, before/after patches for developing. Preserve footer.
```
