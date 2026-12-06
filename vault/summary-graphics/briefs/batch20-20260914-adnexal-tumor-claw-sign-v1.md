---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-14
source_concept: adnexal-tumor-claw-sign
source_sha256: 98861e54a2db309a39f671b3aec220bce19fa1dda0fa35ee7f37235db82833b2
generation_method: builtin-imagegen
---

# 骨盆腫塊：從交界找來源

![[summary-graphics/images/batch20-20260914-adnexal-tumor-claw-sign-v1.png]]

來源與考題：[[concepts/adnexal-tumor-claw-sign]]
圖片管理：[[summary-graphics/assets/asset-e6658499a7f4f8cc]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

子宮肌層爪狀及卵巢組織喙狀來源關係清楚；不是組織診斷。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: *Problem Solving in Abdominal Imaging*, Chapter 21, p.599-635（2018 交換考題詳解 p.211 引用；Tier 2 教科書）。沿圓韌帶自子宮角追蹤可指向卵巢；爪徵有助判斷子宮來源(肌瘤)；喙徵提示卵巢來源(如畸胎瘤)；帶蒂子宮肌瘤應可見血管蒂；卵巢濾泡不可見時可沿卵巢靜脈追蹤定位。
[^2]: **Tier 1** Shetty M. *Nonovarian Mimics of Ovarian Malignancy*. Semin Ultrasound CT MR 2019;40(4):319-331（據 PubMed，DOI [10.1053/j.sult.2019.04.003](https://doi.org/10.1053/j.sult.2019.04.003)；Journal Article, Review；實際查證 accessed 2026-07-04）——闡述辨識正常卵巢為鑑別卵巢/卵巢外來源之關鍵，並列舉帶蒂肌瘤等偽卵巢惡性病灶，佐證爪徵/橋接血管徵指向子宮來源之考點。原「官方/Radiopaedia」弱來源已由本次 DOI Tier 1 查核升級。

## 精確生成提示詞

```text
Use case scientific-educational. Generate ONE polished Traditional Chinese radiology summary infographic, landscape 16:9, white background navy title teal accent, spacious readable text. All images pedagogical schematics not patient scans. Title「骨盆腫塊：從交界找來源」. Two clean nonrealistic organmass interface diagrams. Left uterine myometrium wraps adjacent mass with two tapering claws labelled「Claw sign」「子宮肌層爪狀延伸：提示子宮來源」. Right ovarian tissue with smallfollicles tapers around mass as beak labelled「Beak sign」「卵巢組織喙狀包覆：提示卵巢來源」. Bottom「來源徵象需與完整影像合併判讀。」 No patient or genital imagery. Use ONLY the specified claims and labels, no invented findings thresholds therapy recommendations sources or logos. All Chinese Traditional. Footer exactly「教學示意圖｜待醫師覆核」. Ensure scientifically correct relationships and legible labels.
```
