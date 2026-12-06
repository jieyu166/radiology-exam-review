---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-23
source_concept: machine-learning-radiomics-basics
source_sha256: d08f95b36acca17ecf5bb9e1d097cb54ee24e45056afaa24636b70591756be42
generation_method: builtin-imagegen
---

# Radiomics：從影像到可驗證模型

![[summary-graphics/images/batch40-20260923-machine-learning-radiomics-basics-v1.png]]

來源與考題：[[concepts/machine-learning-radiomics-basics]]
圖片管理：[[summary-graphics/assets/asset-7ea60d5d9b1304d3]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

影像取得 → 前處理 → 分割 → 特徵 → 建模驗證；訓練／測試角色及泛化限制可讀。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: **Tier 2（全文已讀，開放取用）** Koçak B, Durmaz EŞ, Ateş E, Kılıçkesmez Ö. *Radiomics with artificial intelligence: a practical guide for beginners*. Diagn Interv Radiol. 2019 Nov;25(6):485-495（據 PubMed，DOI [10.5152/dir.2019.19321](https://doi.org/10.5152/dir.2019.19321)，PMC6837295，實際查證 accessed 2026-07-03）——機器學習分監督式(KNN/naïve Bayes/logistic regression/SVM/decision tree/random forest/neural networks)與非監督式(k-means/PCA)；radiomics 五步驟(獲取→前處理→分割→特徵提取→AI 分析)；關鍵概念過度擬合、訓練/驗證/測試集、交叉驗證(K-fold/leave-one-out/nested/bootstrap)、特徵可重現性以 ICC 評估。
[^2]: *Radiomics*. Radiopaedia.org（實際查證 accessed 2026-07-05）：radiomics 工作流程步驟為 initial image processing（重建演算法影響影像品質）→ image segmentation（手動／半自動／全自動 AI，2D ROI 或 3D VOI）→ features extraction and qualification（形狀、密度、強度、紋理等 semantic 與 agnostic 特徵）→後續建模；可套用於 X 光、超音波、CT、MRI、PET。**Backpropagation** 屬神經網路訓練演算法，非 radiomics 標準工作流程步驟（Q2022-381 之答案 E）。另 *Deep learning*. Radiopaedia.org（accessed 2026-07-05）：deep learning 為 machine learning 之子集，基於「多層」人工神經網路；convolutional neural network(CNN) 為其影像應用之主要架構——MLP／CNN／RNN／restricted Boltzmann machine 皆屬神經網路型深度學習架構，**support vector machine(SVM) 屬傳統機器學習、非深度學習**（Q2022-382 之答案 E）。
[^3]: **Tier 1** Chartrand G, Cheng PM, Vorontsov E, et al. *Deep Learning: A Primer for Radiologists*. RadioGraphics 2017;37(7):2113-2131（DOI [10.1148/rg.2017170077](https://doi.org/10.1148/rg.2017170077)，PMID 29131760；據 PubMed／RSNA 摘要實際查證 accessed 2026-07-05）——為放射科醫師回顧深度學習核心概念、技術需求與臨床應用；deep learning 建立於多層人工神經網路，CNN 為醫學影像分類之主力架構，並與傳統機器學習方法（如 SVM）作區分。

## 精確生成提示詞

```text
Use case scientific-educational. ONE landscape 16:9 Traditional Chinese medical teaching infographic. White background navy titles teal accents, large readable labels with ample spacing. Title「Radiomics：從影像到可驗證模型」. Five pictorial workflow steps「影像取得」「前處理」「分割」「特徵擷取」「建模與驗證」. Lower train/test separatecards andwarning「訓練表現好，不代表未見資料也好」. No performancepercent.. STRICT: only specified claims. No invented anatomy, extra text, treatment algorithm or thresholds. All visuals labelled schematics, no simulated patient scans. Footer MUST exactly「教學示意圖｜待醫師覆核」visible with margin.
```

## 圖像修正提示詞

```text
本圖無額外編輯提示詞。
```
