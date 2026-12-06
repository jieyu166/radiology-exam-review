---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-23
source_concept: dysmyelinating-u-fiber
source_sha256: cc39252ecf5d739983086dcdd08c0b6018a98d95ade75ba9507fdaac596126e8
generation_method: builtin-imagegen
---

# 白質病變：皮質下 U-fibers 有沒有保留

![[summary-graphics/images/batch40-20260923-dysmyelinating-u-fiber-v1.png]]

來源與考題：[[concepts/dysmyelinating-u-fiber]]
圖片管理：[[summary-graphics/assets/asset-3ecd7b5bca4d4197]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

U-fibers 位於皮質下；MLD／X-ALD 早期保留與 Canavan／Alexander 可受累有階段限制。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: Subcortical U-Fibers: Signposts to the Diagnosis of White Matter Disease. Neurographics, Volume 8, Number 4, 2018, pp. 234-243(10).
[^2]: **Tier 1** van der Knaap MS, Bugiani M. *Leukodystrophies: a proposed classification system based on pathological changes and pathogenetic mechanisms*. Acta Neuropathol 2017;134(3):351-382（據 PubMed，DOI [10.1007/s00401-017-1739-1](https://doi.org/10.1007/s00401-017-1739-1)；Journal Article, Review；PMC5563342；實際查證 accessed 2026-07-04）——由白質病變權威提出以 MRI 型態辨識結合基因診斷之分類架構，佐證 dysmyelinating 疾病以侵犯部位/U-fiber 是否保留作為判讀主軸之考點。原「Radiopaedia」弱來源已由本次 DOI Tier 1 查核升級。

## 精確生成提示詞

```text
Use case scientific-educational. ONE landscape 16:9 Traditional Chinese medical teaching infographic. White background navy titles teal accents, large readable labels with ample spacing. Title「白質病變：皮質下 U-fibers 有沒有保留」. Two abstract cortical ribbons over white matter with shallow U fibersjustbeneath cortex. Left Ubandspared deepwhitecolored「深部白質受累，U-fibers 保留」 rightUbandcolored「U-fibers 也受累」. Cards「MLD／X-ALD：早期可保留」「Canavan／Alexander：可受累」. Bottom「分布隨疾病與階段改變；不是單一確診徵象。」. STRICT: only specified claims. No invented anatomy, extra text, treatment algorithm or thresholds. All visuals labelled schematics, no simulated patient scans. Footer MUST exactly「教學示意圖｜待醫師覆核」visible with margin.
```

## 圖像修正提示詞

```text
本圖無額外編輯提示詞。
```
