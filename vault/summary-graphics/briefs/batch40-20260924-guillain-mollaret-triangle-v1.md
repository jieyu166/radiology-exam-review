---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-24
source_concept: guillain-mollaret-triangle
source_sha256: a09de031e325cb07146280fba1bf2909c8b835628efb52c4ccbf14a459539253
generation_method: builtin-imagegen
---

# Guillain–Mollaret：從路徑看 HOD

![[summary-graphics/images/batch40-20260924-guillain-mollaret-triangle-v1.png]]

來源與考題：[[concepts/guillain-mollaret-triangle]]
圖片管理：[[summary-graphics/assets/asset-d1846b57aadf2451]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

讀回確認齒狀核至對側紅核、再至同側下橄欖核的關係；示意不代表完整纖維束。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: 官方 2017 詳解：Guillain-Mollaret 三角＝red nucleus＋inferior olivary nucleus＋contralateral dentate nucleus。
[^2]: **全文已讀（醫師提供 PDF，accessed 2026-06-28）**。Goyal M, Versnick E, Tuite P, Saint Cyr J, Kucharczyk W, Montanera W, Willinsky R, Mikulis D. Hypertrophic olivary degeneration: meta-analysis of the temporal evolution of MR findings. *AJNR Am J Neuroradiol*. 2000;21(6):1073–1077.（亦見 [^1] 對應原始 meta-analysis 數據）
[^3]: **Tier 2（免費 PMC 全文，accessed 2026-06-29）**。Van Eetvelde R, Lemmerling M, Backaert T, et al. Imaging Features of Hypertrophic Olivary Degeneration. *J Belg Soc Radiol*. 2016;100(1):71. DOI: 10.5334/jbr-btr.1065. PMCID: PMC6100676.（三角解剖、CTT 不交叉／SCP 交叉之側別規則、三期訊號演化、DDx）
[^4]: **Tier 2（摘要／案例層級，accessed 2026-06-29）**。HOD 與顎肌震顫之臨床—影像對應綜整，參 AJNR Case Collection: Hypertrophic Olivary Degeneration（ajnr.org/ajnr-case-collections-diagnosis）及 Nature Sci Rep 2025（DOI: 10.1038/s41598-025-14912-1，腦幹／小腦出血後 HOD 臨床特徵）。
[^5]: **Tier 1** Kitajima M, Korogi Y, Takahashi M, et al. *Hypertrophic olivary degeneration: MR imaging and pathologic findings.* Radiology. 1994;192(2):539-543（DOI [10.1148/radiology.192.2.8029428](https://doi.org/10.1148/radiology.192.2.8029428)；PMID 8029428；摘要 accessed 2026-07-12）：側別規則——中央被蓋束病灶 → 同側 HOD、齒狀核／上小腦腳病灶 → 對側 HOD；T2 高訊號約 3 週先現、橄欖肥大約 5–15 個月；HOD 為跨突觸性神經元肥大。
[^6]: *Hypertrophic olivary degeneration*. Radiopaedia.org（rID 1478；DOI [10.53347/rID-1478](https://doi.org/10.53347/rID-1478)；搜尋摘要 accessed 2026-07-12）：Guillain-Mollaret 三角破壞後的下橄欖核跨突觸退化性肥大、T2 高訊號、不強化。

## 精確生成提示詞

```text
Create one professional Traditional Chinese radiology teaching Summary infographic, 16:9 landscape, opaque white background, navy headings and teal accents, large legible text, generous margins. Use clean conceptual illustrations, not fake patient scans. Do not add clinical claims, citations, invented source names, numerical thresholds or decorative molecular structures. Title exactly「Guillain–Mollaret：從路徑看 HOD」. Content and visual specification: Two-column relational diagram not real anatomy. Left box「齒狀核」arrow crosses dotted midline to right「紅核」then straight downward right「下橄欖核」. Labels first arrow「上小腦腳：交叉」 second「中央被蓋束：同側」. Below separate card「路徑受損後：下橄欖核可 T2 高訊號、腫大」. Bottom「側別需配合原發病灶位置；示意僅畫主要傳出路徑。」No return tract or time thresholds. Footer exactly「教學示意圖｜待醫師覆核」. All anatomy schematics must be simplified and accurate; prefer relationship diagrams to uncertain realistic anatomy.
```

## 圖像修正提示詞

```text
本圖無額外編輯提示詞。
```
