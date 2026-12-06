---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-14
source_concept: hair-on-end-skull
source_sha256: 20a1b68c73b36a19ed28d154e8a776307a8262252b48cf35fad3e4f02c19a552
generation_method: builtin-imagegen
---

# Hair-on-end skull：板障擴張

![[summary-graphics/images/batch20-20260914-hair-on-end-skull-v1.png]]

來源與考題：[[concepts/hair-on-end-skull]]
圖片管理：[[summary-graphics/assets/asset-19aa4a7526157a1c]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

板障擴張、垂直骨小梁及內外板方向清楚；疾病圖示不取代血液抹片。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: 2019 交換考詳解。
[^2]: **Tier 1** Hajimoradi M, Haseli S, Abadi A, Chalian M. *Musculoskeletal imaging manifestations of beta-thalassemia*. Skeletal Radiol 2021;50(9):1749-1762（據 PubMed，DOI [10.1007/s00256-021-03732-9](https://doi.org/10.1007/s00256-021-03732-9)；實際查證 accessed 2026-07-04）——回顧文獻詳述慢性貧血代償性骨髓增生造成板障擴張、粗大骨小梁、骨質疏鬆與hair-on-end顱骨外觀，並說明鐵過載之MRI表現。原「官方詳解」弱來源已由本次 DOI Tier 1 查核升級。

## 精確生成提示詞

```text
Use case scientific-educational. Generate ONE polished Traditional Chinese radiology summary infographic, landscape 16:9, white background navy title teal accent, spacious readable text. All images pedagogical schematics not patient scans. Title「Hair-on-end skull：板障擴張」. Left normal curved skull layers and right widened diploicspace vertical trabeculae between tables, outertablethin. Labels「骨髓增生」「板障增寬」「垂直骨小梁」. Three disease smallcards「Thalassemia」「Sickle cell disease」「Hereditary spherocytosis」. Bottom「顱骨板障變化，勿與長骨腫瘤的放射狀骨膜反應混為一談。」 Use ONLY the specified claims and labels, no invented findings thresholds therapy recommendations sources or logos. All Chinese Traditional. Footer exactly「教學示意圖｜待醫師覆核」. Ensure scientifically correct relationships and legible labels.
```
