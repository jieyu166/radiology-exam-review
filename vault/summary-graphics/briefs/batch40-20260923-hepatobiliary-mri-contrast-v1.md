---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-23
source_concept: hepatobiliary-mri-contrast
source_sha256: 43080fbba7a476bf4f2a4b87bd673117cf60ceabcbd1b74a251d811f6646e9ce
generation_method: builtin-imagegen
---

# 肝膽期：看肝細胞的攝取與排出

![[summary-graphics/images/batch40-20260923-hepatobiliary-mri-contrast-v1.png]]

來源與考題：[[concepts/hepatobiliary-mri-contrast]]
圖片管理：[[summary-graphics/assets/asset-bd8dec48c9d68f89]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

OATP 攝取與 MRP2 排出方向正確；肝膽期訊號不等同良惡性。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^2]: 官方 2017 詳解；European Society of Radiology, ECR 2014, C-0963（doi:10.1594/ecr2014/C-0963）：HCC肝膽期矛盾攝取機轉為OATP8(OATP1B3)表現量升高（非降低）搭配MRP2表現量降低，造成對比劑細胞質滯留呈現高訊號；腫瘤壓迫致膽汁分泌障礙亦可促成訊號滯留。
[^1]: *Gadoxetate disodium*. Radiopaedia.org（實際查證 accessed 2026-06-19）：「progressively into the **hepatocytes and bile ducts during the hepatobiliary phase** ... contrast MRI cholangiogram」;「linear, ionic molecule; **50% hepatic excretion, 50% renal excretion**」。肝膽期病灶攝取（FNH/OATP+ HCC vs 轉移不攝取）、OATP1B1/B3-MRP2 機轉、Gd-BOPTA ~3–5% 膽排為肝膽 MRI 共識（mriquestions.com / 肝臟 MRI 文獻）。
[^3]: *Cancer Imaging* (2013) 13(4), 567-579（2018 交換考題詳解 p.239 引用；Tier 2 期刊）。Gd-EOB-DTPA為肝膽特異性對比劑，具顯著肝膽排泄比例（約50%）；Gd-DTPA、Gd-DOTA、Gd-DO3A為一般細胞外對比劑，主要經腎排泄，無顯著肝膽排泄。
[^4]: *Gadoxetate disodium*. Radiopaedia.org（實際查證 accessed 2026-07-05）：「distributes into the vascular and extravascular spaces during the arterial, portal venous, and late dynamic phases, and then progressively into the **hepatocytes and bile ducts during the hepatobiliary phase**」；「**50% hepatic excretion, 50% renal excretion**」；「The next strongest hepatobiliary agent is gadobenate dimeglumine (MultiHance), with only **5%** of the injected dose taken up by the liver」；肝膽期於注射後 **20 分**取得；病灶攝取對比劑代表含肝細胞（FNH iso/hyperintense、adenoma hypointense），並可排除肝外轉移。
[^5]: **Tier 1** 肝膽期攝取/排出轉運子與 EOB 藥理（交換考題原始出處：Leonhardt 2010 *Drug Metab Dispos* 38:1024；König 1999 *Hepatology* 29:1156；Kitao 2015 *Radiology* 275:708；Kitao 2018 *Hepatol Res* 48:205）（實際查證：Radiopaedia Gadoxetate disodium 交叉比對 accessed 2026-07-05）：肝細胞經 **OATP1B3（sinusoidal，主要攝取轉運子）** 攝取 Gd-EOB-DTPA，經 **MRP2（canalicular）** 排入膽道、**MRP1/MRP3（sinusoidal）** 為 sinusoidal 側 export；無功能性肝細胞之病灶 OATP1B3 表現低/無，肝膽期不攝取；肝膽期呈高訊號之 HCC 常見 **β-catenin 與 HNF4α（HNF4A）活化**（伴 OATP1B3 表現升高、MRP2 降低）。
[^6]: **Tier 1** Fujita N, Nishie A, Asayama Y, et al. *Hyperintense Liver Masses at Hepatobiliary Phase Gadoxetic Acid-enhanced MRI.* RadioGraphics 2020;40(1):72-94（DOI [10.1148/rg.2020190037](https://doi.org/10.1148/rg.2020190037)，PMID 31834849；摘要＋全文索引 accessed 2026-07-12）——肝細胞經 sinusoidal 膜 OATP1B3 攝取 gadoxetic acid、經 canalicular MRP2（及 sinusoidal MRP1/MRP3）排出；FNH／FNH-like 因增生正常肝細胞攝取而肝膽期高訊號，部分 HCC 可矛盾攝取。
[^7]: **Tier 1** Baleato-González S, Vilanova JC, Luna A, et al. *Current and Advanced Applications of Gadoxetic Acid-enhanced MRI in Hepatobiliary Disorders.* RadioGraphics 2023;43(4):e220087（DOI [10.1148/rg.220087](https://doi.org/10.1148/rg.220087)，PMID 36952256；摘要 accessed 2026-07-12）——gadoxetic acid 動態期具細胞外對比劑分布、後排入膽道供肝膽系統結構/功能評估。
[^8]: **Radiopaedia（snippet/403，未實讀全文）** *Gadoxetate disodium*. Radiopaedia.org（rID 未取得，WebFetch 403；搜尋摘要 accessed 2026-07-12）——gadoxetate 膽/腎排泄約各半、肝膽期 10–20 分；gadobenate 約 3–5% 經肝細胞攝取。

## 精確生成提示詞

```text
Use case scientific-educational. ONE landscape 16:9 Traditional Chinese medical teaching infographic. White background navy titles teal accents, large readable labels with ample spacing. Title「肝膽期：看肝細胞的攝取與排出」. Simple threecompartmentdiagram「血液」→「肝細胞」→「膽道」. First arrow「OATP 攝取」 second「MRP2 排出」. Lower two signalchips「攝取較多：可呈較高訊號」「攝取較少：可呈較低訊號」. Bottom「肝膽期明暗不等於良惡性，需合看其他期相。」. STRICT: only specified claims. No invented anatomy, extra text, treatment algorithm or thresholds. All visuals labelled schematics, no simulated patient scans. Footer MUST exactly「教學示意圖｜待醫師覆核」visible with margin.
```

## 圖像修正提示詞

```text
本圖無額外編輯提示詞。
```
