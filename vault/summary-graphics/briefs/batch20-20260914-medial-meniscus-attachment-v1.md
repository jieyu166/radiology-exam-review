---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-14
source_concept: medial-meniscus-attachment
source_sha256: 36a30aa29804357d85102cf2bda8987dc1153c881389c78bae1f4fae9e6348f3
generation_method: builtin-imagegen
---

# 半月板附著：內外側不同

![[summary-graphics/images/batch20-20260914-medial-meniscus-attachment-v1.png]]

來源與考題：[[concepts/medial-meniscus-attachment]]
圖片管理：[[summary-graphics/assets/asset-6b37800993b4ad83]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

已刪除初稿中央腓骨側別錯誤的小圖；深層 MCL、淺層 MCL 與外側 FCL 的關係文字已讀回。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: University of Michigan Medical School, musculoskeletal quiz（2018 交換考題詳解 p.266 引用；Tier 2/3 教學資源）。內側半月板牢固附著於脛側副韌帶(TCL/MCL)，故活動度低、受外力時易撕裂；外側半月板不附著於腓側副韌帶，活動度較大。
[^2]: **Tier 1** Bhatia S, LaPrade CM, Ellman MB, LaPrade RF. *Meniscal root tears: significance, diagnosis, and treatment*. Am J Sports Med 2014;42(12):3016-30（據 PubMed，DOI [10.1177/0363546514524162](https://doi.org/10.1177/0363546514524162)；實際查證 accessed 2026-07-04）——回顧半月板 root 附著之解剖、生物力學與功能：root 附著使半月板固定並維持環狀（hoop）應力傳遞，root 撕裂造成半月板外突、接觸壓力上升，生物力學上近似全半月板切除，MRI 與關節鏡進步使早期診斷與修補成為可能。原「University of Michigan 教學資源（Tier 2/3）」弱來源已由本次 DOI Tier 1 查核升級。
[^3]: **Radiopaedia（全文實讀）** *Meniscotibial ligaments*. Radiopaedia.org, rID 78522, DOI [10.53347/rID-78522](https://doi.org/10.53347/rID-78522)（accessed 2026-07-12）——meniscotibial ligaments＝coronary ligaments；內側半月板中段經**深層內側副韌帶的 meniscotibial 成分**附著脛骨、後角經 posterior meniscotibial ligament；外側 lateral meniscotibial 斜行於腓側副韌帶正下方（相鄰非附著）。
[^4]: **Radiopaedia（全文實讀）** *Knee menisci*. Radiopaedia.org, rID 26810, DOI [10.53347/rID-26810](https://doi.org/10.53347/rID-26810)（accessed 2026-07-12）——內側半月板 C 形較大、內側面附著於**深層（第三層）內側副韌帶**；外側較小、**不附著腓側副韌帶**、因 popliteus tendon 通過 popliteal hiatus 而部分不連關節囊；meniscofemoral ligament（後方 Wrisberg 較常見、前方 Humphry）連外側後角至股骨內髁外側面。
[^5]: **Tier 1（全文，RSNA 登入）** Tomsan H, Gorbachova T, Fritz RC, et al. *Knee MRI: Meniscus Roots, Ramps, Repairs, and Repercussions.* RadioGraphics 2023（DOI [10.1148/rg.220208](https://doi.org/10.1148/rg.220208)；全文 accessed 2026-07-12）——環狀膠原束傳遞 hoop stress；meniscotibial 破壞＋外突增 root 應力；外側 popliteomeniscal fascicle 破壞可致 hypermobile lateral meniscus。
[^6]: **Tier 1（全文，RSNA 登入）** Lundquist RB, Matcuk GR, Schein AJ, et al. *Posteromedial Corner of the Knee: The Neglected Corner.* RadioGraphics 2015;35(4):1123-1137（DOI [10.1148/rg.2015140166](https://doi.org/10.1148/rg.2015140166)；全文 accessed 2026-07-12）——深層 MCL（layer III）含 meniscotibial 與 meniscofemoral 成分，meniscotibial ligament 錨定內側半月板於脛骨。

## 精確生成提示詞

```text
Use case scientific-educational. Generate ONE polished Traditional Chinese radiology summary infographic, landscape 16:9, white background navy title teal accent, spacious readable text. All images pedagogical schematics not patient scans. Title「半月板附著：內外側不同」. Two simplified coronal knee insets magnified attachment relationship. Medial shows meniscus edge linked to deep MCL, superficial MCL separate external band. labels「內側：深層 MCL 關聯」「勿混同淺層 MCL 主體」. Lateral shows lateral meniscus separated from FCL labelled「外側：不直接附著 FCL」. Bottom「關係示意；相鄰不等於直接附著。」 Use ONLY the specified claims and labels, no invented findings thresholds therapy recommendations sources or logos. All Chinese Traditional. Footer exactly「教學示意圖｜待醫師覆核」. Ensure scientifically correct relationships and legible labels.
```
