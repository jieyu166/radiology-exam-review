---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-14
source_concept: salter-harris
source_sha256: 12cfc47baa8468a068f3b5dd214255cc1feb7a174f9bd380c47079fe767ebf2d
generation_method: builtin-imagegen
---

# Salter–Harris：沿骨折線找層次

![[summary-graphics/images/batch20-20260914-salter-harris-v1.png]]

來源與考題：[[concepts/salter-harris]]
圖片管理：[[summary-graphics/assets/asset-29db7ed51923e1e7]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

五型標題與主要骨折走向已讀回；III 型示意強調延伸至骨骺，生長板內橫向部分較不明顯，醫師可評估是否需進一步強化。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: Cepela DJ, et al. *Classifications In Brief: Salter-Harris Classification of Pediatric Physeal Fractures.* Clin Orthop Relat Res. 2016;474(11):2531-2537（PMC 開放全文 PMC5052189，實際查證 accessed 2026-06-29）。本文層級：peer-reviewed review。Type II「most common type, accounting for **74%**」帶 Thurston-Holland fragment;Type I 經生長板、好發較年幼厚生長板;Type III 關節內經骺端、較 II 少見;Type IV 貫穿三層、可形成 transphyseal bony bar 與完全生長停滯;Type V crush、rare;分型本身「not an independent predictor of prognosis」，**初始移位與復位準確度為最重要預後指標**;MRI 可判定累及之生長板帶;平片對移位「consistently underappreciated」;Peterson 加 Type I/VI、Ogden 九型。DOI: https://doi.org/10.1007/s11999-016-4891-3 （資料來源 PubMed/PMC）
[^2]: Little JT, et al. *Pediatric distal forearm and wrist injury: an imaging review.* RadioGraphics. 2014;34(2):472-490（abstract 查證 accessed 2026-06-29;全文付費，僅依摘要）。RG（RSNA）review。摘要明載：Salter-Harris 分型依影像分級且**有預後意義——較高分級代表較高生長障礙可能**;骨挫傷可用流體敏感壓脂 MRI 診斷且可改變預後;distal radial physis 早閉會致正 ulnar variance 與尺骨撞擊。DOI: https://doi.org/10.1148/rg.342135073 （資料來源 PubMed）
[^3]: *Salter-Harris classification* 及 *Salter-Harris type V fracture*. Radiopaedia.org（輔助來源，accessed 2026-06-29）：SALTR 記憶法（S slipped / A above / L lower / T through / R crush）;**type V 幾乎都 occult，常於追蹤出現臨床畸形或生長停滯時回溯診斷**;type I 多可見但無移位時平片可近乎正常。
[^4]: Kallini JR, et al. *Growth Disturbance Following Intra-articular Distal Radius Fractures in the Skeletally Immature Patient.* J Pediatr Orthop. 2020;40(10):e910-e915（abstract 查證 accessed 2026-06-29）。case series。28 例關節內 distal radius 骨折（SH-III 9 例、SH-IV 19 例），**生長停滯發生率 43%**（含 3 例 SH-III、9 例 SH-IV），顯著高於關節外生長板骨折。DOI: https://doi.org/10.1097/BPO.0000000000001626 （資料來源 PubMed）

## 精確生成提示詞

```text
Use case scientific-educational. Generate ONE polished Traditional Chinese radiology summary infographic, landscape 16:9, white background navy title teal accent, spacious readable text. All images pedagogical schematics not patient scans. Title「Salter–Harris：沿骨折線找層次」. Five identical distal longbone diagrams epiphysis bottom metaphysis top horizontal physis teal. I fracture along physis only; II physis then exits metaphysis wedge; III physis exits epiphysis articular surface; IV vertical crossing metaphysis physis epiphysis; V compressed physis inward arrows no fake fractureline. Labels「I 生長板」「II 生長板＋幹骺端」「III 生長板＋骨骺」「IV 貫穿三者」「V 壓砸」. Bottom「I／V 初期平片可能不明顯；分型不是唯一預後指標。」 Use ONLY the specified claims and labels, no invented findings thresholds therapy recommendations sources or logos. All Chinese Traditional. Footer exactly「教學示意圖｜待醫師覆核」. Ensure scientifically correct relationships and legible labels.
```
