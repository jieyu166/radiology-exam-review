---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-23
source_concept: hepatic-ligaments-fetal-remnants
source_sha256: a960a7f883971848d7525a2d373ddf13e5954c1d8485d359a6bc758dd1162288
generation_method: builtin-imagegen
---

# 肝韌帶：從胎兒結構記來源

![[summary-graphics/images/batch40-20260923-hepatic-ligaments-fetal-remnants-v1.png]]

來源與考題：[[concepts/hepatic-ligaments-fetal-remnants]]
圖片管理：[[summary-graphics/assets/asset-ad1024b69b40b382]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

臍靜脈→圓韌帶、靜脈導管→靜脈韌帶、腹側腸繫膜→鐮狀韌帶對照可讀。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: 官方 2017 詳解；Ref: Abdomen 100 question exam（腹部解剖標準教材）——ligamentum teres 為臍靜脈殘留（鐮狀韌帶游離緣內）；falciform ligament 為腹側腸繫膜殘留（非血管）；ligamentum venosum 為靜脈導管殘留（左門靜脈至 IVC 線狀構造、分隔左葉與尾狀葉）。
[^2]: Gaillard F, et al. *Couinaud classification of hepatic segments*. Radiopaedia, rID-4474, DOI 10.53347/rID-4474（輔助來源）——尾狀葉（segment I）**前界為 ligamentum venosum、後外側界為 IVC 窩**；佐證靜脈韌帶分隔左葉與尾狀葉之解剖關係。
[^3]: **Tier 1** Lafortune M, Madore F, Patriquin H, Breton G. *Segmental anatomy of the liver: a sonographic approach to the Couinaud nomenclature*. Radiology 1991;181(2):443-8（據 PubMed，DOI [10.1148/radiology.181.2.1924786](https://doi.org/10.1148/radiology.181.2.1924786)；實際查證 accessed 2026-07-04）——以 Couinaud 命名建立肝段之簡化超音波描述：**以門靜脈分支指向各段中心為關鍵界標，並以肝靜脈、韌帶、裂隙與膽囊作為肝段之外部邊界**。佐證 ligamentum venosum（裂隙）分隔左葉與尾狀葉、ligamentum teres 裂隙分左葉內/外側段之影像界標角色。原「官方/Radiopaedia」弱來源已由本次 Radiology DOI Tier 1 查核升級。

## 精確生成提示詞

```text
Use case scientific-educational. ONE landscape 16:9 Traditional Chinese medical teaching infographic. White background navy titles teal accents, large readable labels with ample spacing. Title「肝韌帶：從胎兒結構記來源」. Three pairedcards arrows「臍靜脈 → 圓韌帶」「靜脈導管 → 靜脈韌帶」「腹側腸繫膜 → 鐮狀韌帶」. Genericvessel-to-fibrouscord iconsfirsttwo sheettofoldthird. Bottom「鐮狀韌帶是腹膜皺褶；游離緣含圓韌帶。」. STRICT: only specified claims. No invented anatomy, extra text, treatment algorithm or thresholds. All visuals labelled schematics, no simulated patient scans. Footer MUST exactly「教學示意圖｜待醫師覆核」visible with margin.
```

## 圖像修正提示詞

```text
本圖無額外編輯提示詞。
```
