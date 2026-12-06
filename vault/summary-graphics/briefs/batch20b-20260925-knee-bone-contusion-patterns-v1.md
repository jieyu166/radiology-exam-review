---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-25
source_concept: knee-bone-contusion-patterns
source_sha256: 7765afaee6c36cf1432a19148f733cd675e9a33a5b6a3c5c1e0a31ea943e32a5
generation_method: builtin-imagegen
---

# 膝部骨挫傷｜從分布回推機轉

![[summary-graphics/images/batch20b-20260925-knee-bone-contusion-patterns-v1.png]]

來源筆記：[[concepts/knee-bone-contusion-patterns]]

圖片管理：[[summary-graphics/assets/asset-6243c35070889e62]]

相關題目：[[questions/2017/2017-052|2017-052]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；不是醫師核准版本，尚未公開。

## 圖像讀回與覆核重點

三種機轉文字可讀；優先覆核 pivot-shift 脛骨後側挫傷與外側股骨髁的精確位置。

## 內容取捨

不納入來源較易混淆的外翻合併機轉；優先覆核挫傷位置與方向。

## 來源紀錄

以下保留原概念筆記的引用以供回查；本輪未重新驗證全部醫學主張，原有查證日期與全文閱讀紀錄不代表本輪重新查證。

[^1]: Sanders TG, Medynski MA, Feller JF, et al. Bone contusion patterns of the knee at MR imaging: footprint of the mechanism of injury. RadioGraphics 2000;20:S135-S151：Pivot shift injury骨挫傷位於外側脛骨平台後側與外側股骨髁;Clip injury主要外側股骨髁大範圍挫傷、內側較小範圍(MCL應力);Hyperextension injury形成kissing挫傷，合併外翻力則挫傷位置偏向脛骨股骨內側前緣;Transient lateral patellar dislocation挫傷見於外側股骨髁與內側髕骨。

## 精確生成提示詞

```text
Create ONE polished landscape 1536x1024 Traditional Chinese Taiwan radiology teaching Summary infographic. White background, navy title, teal accents, clear textbook-style anatomical ILLUSTRATIONS, restrained orange pathological highlights, spacious readable typography. NOT a photograph, NOT simulated diagnostic CT/MRI/US images. No invented facts, no decorative nonsensical labels, no citations to unread websites. Use only the specified medical text. Footer exact「AI 教學示意｜待醫師覆核」. Title「膝部骨挫傷｜從分布回推機轉」. Three illustrated anatomical panels with explicit view labels: lateral knee sagittal pivot shift bruises lateral femoral condyle + posterior lateral tibial plateau; sagittal hyperextension bruises anterior femoral/tibial surfaces; axial patellofemoral transient lateral patellar dislocation bruises medial patella and lateral femoral condyle. Exact text「Pivot shift：外側股骨髁＋外側脛骨平台後側」「過度伸直：股骨與脛骨前側對吻挫傷」「髕骨外側脫位：內側髕骨＋外側股骨髁」「依骨挫傷分布，回查韌帶與軟骨」.
```

## 修正提示詞

```text
無額外修正提示詞。
```
