---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-23
source_concept: ionizing-radiation-characteristics
source_sha256: 5ec935e904051006986942570d8a813f9bc3d89c15f2583e186fc00c6ef67ec2
generation_method: builtin-imagegen
---

# 游離輻射：能量讓電子離開原子

![[summary-graphics/images/batch40-20260923-ionizing-radiation-characteristics-v1.png]]

來源與考題：[[concepts/ionizing-radiation-characteristics]]
圖片管理：[[summary-graphics/assets/asset-aebff914692c2bfa]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

游離電子與儀器量測示意；不可用感覺判斷曝露。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: Weerakkody Y, et al. *Ionizing radiation*. Radiopaedia, rID-59177, DOI 10.53347/rID-59177——游離輻射為能量足以把軌道電子撞出原子形成離子之輻射，主要以**游離**散逸能量並致生物分子傷害；間接（X 光/γ）與直接型。佐證能量以游離沉積、非可感知之熱。
[^2]: 官方 2020 詳解；Ref: 原子、輻射、與輻射防護, Ch.1, p.2（題目所引）——游離輻射特性為無色、無味、人體無法直接感知；官方詳解本身對答案 D 與熱效應之敘述存疑（見上方 [!warning]），建議醫師覆核。
[^3]: **Tier 1（權威一手）** ICRP. *The 2007 Recommendations of the International Commission on Radiological Protection. ICRP Publication 103*. Ann ICRP 2007;37(2-4):1-332（據 PubMed，DOI [10.1016/j.icrp.2007.10.003](https://doi.org/10.1016/j.icrp.2007.10.003)；實際查證 accessed 2026-07-04）——國際放射防護體系之基準文件：**三大基本原則 justification／optimisation（ALARA）／application of dose limits**；更新 radiation/tissue weighting factors 與 equivalent/effective dose；區分 planned／emergency／existing 曝露情境並各設 dose/risk constraints 與 reference levels；維持計畫性曝露之個人劑量限值。佐證游離輻射須以儀器量測、以三原則防護（無法靠感官感知）。原「官方/Radiopaedia」弱來源已由本次 ICRP 權威一手來源查核升級。

## 精確生成提示詞

```text
Use case scientific-educational. ONE landscape 16:9 Traditional Chinese medical teaching infographic. White background navy titles teal accents, large readable labels with ample spacing. Title「游離輻射：能量讓電子離開原子」. Atomdiagram incidentenergyarrow ejectingoneelectron「游離」. Detectoricon「需要儀器量測」. Bottom「不能以有沒有感覺，判斷有沒有曝露。」 No doseorlegalclaimsorofficialexamanswer.. STRICT: only specified claims. No invented anatomy, extra text, treatment algorithm or thresholds. All visuals labelled schematics, no simulated patient scans. Footer MUST exactly「教學示意圖｜待醫師覆核」visible with margin.
```

## 圖像修正提示詞

```text
本圖無額外編輯提示詞。
```
