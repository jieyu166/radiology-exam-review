---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-24
source_concept: contrast-enhanced-mra
source_sha256: a6d7eca671106cb97258730c1adfec485aa6222181503677ce479df97e57d479
generation_method: builtin-imagegen
---

# MRA：對比劑與非對比路徑

![[summary-graphics/images/batch40-20260924-contrast-enhanced-mra-v1.png]]

來源與考題：[[concepts/contrast-enhanced-mra]]
圖片管理：[[summary-graphics/assets/asset-436b2226a64d7198]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

讀回確認 CE-MRA 與 TOF 原理及時相重點。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: MR 血管攝影技術（Radiopaedia *MR angiography*／心血管 MR 教科書）：CE-MRA 與 time-resolved MRA（TRICKS/TWIST）需釓;TOF（inflow）、cine SSFP、navigator-gated 3D whole-heart（SSFP 血池）為非對比技術。（輔助層級）
[^2]: IMAIOS e-MRI, *Contrast-enhanced MR Angiography*（教學章節，Tier 2）：3D T1 SPGR 序列、釓縮短 T1、約 0.1 mmol/kg 劑量＋saline chaser、脂肪抑制與減影、bolus-chase 與時間解析法、應用部位。https://www.imaios.com/en/e-mri/mra-and-flow-mri/contrast-enhanced-mra
[^3]: Maki JH 等, *Contrast-enhanced MR Angiography*（CME tutorial／MRI Questions, Tier 2）：3D spoiled GRE、釓 T1 縮短、centric/elliptic-centric k-space 排序、test bolus 與 MR fluoroscopy 觸發、團注傳輸時間個體差異（腎動脈 10 vs ≥50 秒）、ringing/Maki 假象、靜脈污染機轉。https://mriquestions.com/contrast-enhanced-mra.html
[^4]: Wang Y 等／Saloner 等綜述（*Magnetic Resonance Angiography: Technique*, Radiology Key 章節，Tier 2）：k-space 中央決定對比、centric 排序對 timing 敏感、Maki/ringing 與 truncation（Gibbs）假象、減影配準失準殘影。https://radiologykey.com/magnetic-resonance-angiography-technique/
[^5]: Edelman RR 等, *Noncontrast MRA for the Diagnosis of Peripheral Vascular Disease*（**Circulation: Cardiovascular Imaging**, Tier 1）：QISS 較 TOF 不易高估狹窄、狹窄後訊號流失較少；非對比法在 CKD 之角色。https://www.ahajournals.org/doi/10.1161/CIRCIMAGING.118.008844
[^6]: *Nonenhanced Methods for Lower-Extremity MRA: A Phantom Study*（PMC, Tier 2）：TOF 因 in-plane 飽和與狹窄後亂流去相位造成訊號流失而誇大狹窄；QISS 在高流速下訊號較一致。https://pmc.ncbi.nlm.nih.gov/articles/PMC3210566/
[^7]: *Contrast material–enhanced MRA overestimates severity of carotid stenosis, compared with 3D time-of-flight MRA*（**Journal of Vascular Surgery**, Tier 1/PubMed 12844086）：CE-MRA 相對 3D TOF 傾向高估頸動脈狹窄嚴重度。https://pubmed.ncbi.nlm.nih.gov/12844086/
[^8]: ACR Manual on Contrast Media（2024/2025）與腎功能不全釓劑投予指引 v3（PMC12052744, Tier 2）：group II（多大環狀）釓劑在 CKD 4/5（含洗腎）NSF 風險可忽略、門診不強制先驗 eGFR；釓沉積無證實臨床後果。https://pmc.ncbi.nlm.nih.gov/articles/PMC12052744/

## 精確生成提示詞

```text
Create one professional Traditional Chinese radiology teaching Summary infographic, 16:9 landscape, opaque white background, navy headings and teal accents, large legible text, generous margins. Use clean conceptual illustrations, not fake patient scans. Do not add clinical claims, citations, invented source names, numerical thresholds or decorative molecular structures. Title exactly「MRA：對比劑與非對比路徑」. Content and visual specification: Two cards「CE-MRA：對比劑團注與時相」timeframesarterialtovenousillustratedbyabstracttubes;「TOF：流入增強，可不使用對比劑」movingbloodintoimaging slab. Bottom「技術名稱與臨床目的都要確認；不是所有 MRA 都需打藥。」Noclaimalltimeresolvedcontrast. Footer exactly「教學示意圖｜待醫師覆核」. All anatomy schematics must be simplified and accurate; prefer relationship diagrams to uncertain realistic anatomy.
```

## 圖像修正提示詞

```text
本圖無額外編輯提示詞。
```
