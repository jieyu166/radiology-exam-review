---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-14
source_concept: msk-mri-fat-suppression-magic-angle
source_sha256: eb8abe3e01554c7e9dc0ffec3b6c80d9e4668c6851dcce77f5d0879d9c9ba74a
generation_method: builtin-imagegen
---

# Magic angle：肌腱亮了不一定撕裂

![[summary-graphics/images/batch20-20260914-msk-mri-fat-suppression-magic-angle-v1.png]]

來源與考題：[[concepts/msk-mri-fat-suppression-magic-angle]]
圖片管理：[[summary-graphics/assets/asset-42e38e09a12fa6eb]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

55° 與短／較長 TE 的文字正確；肌腱影像為生成示意，非實際序列對照。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: *Fat-suppressed imaging sequences / short tau inversion recovery (STIR)*. Radiopaedia.org（實際查證 accessed 2026-07-05）——脂肪抑制常用法含 frequency-selective（化學位移飽和）、STIR（依脂肪短 T1，非選擇性、對磁場不均與金屬較穩健）與同反相位法；frequency-selective 與 opposed-phase 抑制脂肪／脂-水界面而非水本身。
[^2]: *Magic angle effect (MRI artifact)*. Radiopaedia.org（實際查證 accessed 2026-07-05）——魔術角為短 TE（<32 ms；T1WI/PD/GRE）序列假影，見於緊密膠原於 **54.74°** 於 B0 時 T2 延長、呈偽高訊號，可誤判為 tendinopathy。
[^3]: **Tier 1** Richardson ML, Amini B, Richards TL. *Some new angles on the magic angle: what MSK radiologists know and don't know about this phenomenon.* Skeletal Radiol. 2018;47(12):1673–1681（DOI [10.1007/s00256-018-3011-8](https://doi.org/10.1007/s00256-018-3011-8)，PubMed 查證 accessed 2026-07-05）——魔術角於 55°、強烈 TE 依存（短 TE 最顯，TE>37 ms 可消除）；除肌腱、韌帶外，**軟骨、enthesis、周邊神經、椎間盤亦受影響**，故 GRE（短 TE）評估關節軟骨仍會遇魔術角。基礎 TE 閾值另見 Erickson SJ 等 *Radiology* 1991;181:389–392（DOI [10.1148/radiology.181.2.1924777](https://doi.org/10.1148/radiology.181.2.1924777)）。

## 精確生成提示詞

```text
Use case scientific-educational. Generate ONE polished Traditional Chinese radiology summary infographic, landscape 16:9, white background navy title teal accent, spacious readable text. All images pedagogical schematics not patient scans. Title「Magic angle：肌腱亮了不一定撕裂」. B0 upward arrow and tendon fibers at 55 degrees to vertical with arc. Labels「纖維與 B0 約 55°」「短 TE 可出現假性高訊號」. Two conceptual same tendon gray images: short TE bright intact fibers, longer TE diminished brightness intact fibers. Bottom「對照較長 TE 與肌腱形態，避免只憑亮度判斷撕裂。」 Only magic angle focus. Use ONLY the specified claims and labels, no invented findings thresholds therapy recommendations sources or logos. All Chinese Traditional. Footer exactly「教學示意圖｜待醫師覆核」. Ensure scientifically correct relationships and legible labels.
```
