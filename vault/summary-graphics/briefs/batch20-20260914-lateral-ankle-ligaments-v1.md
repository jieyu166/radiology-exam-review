---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-14
source_concept: lateral-ankle-ligaments
source_sha256: 16b836d65b539d02a22e9a2fd25fd86a4c073a84adb9a453cf602c36707a356f
generation_method: builtin-imagegen
---

# 外側踝韌帶：ATFL、CFL、PTFL

![[summary-graphics/images/batch20-20260914-lateral-ankle-ligaments-v1.png]]

來源與考題：[[concepts/lateral-ankle-ligaments]]
圖片管理：[[summary-graphics/assets/asset-19925f6b69793081]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

已移除初稿錯誤的韌帶走向圖，改以腓骨與距骨前後部／跟骨的連結關係圖；不作精確起止點示範。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: *Lateral collateral ligament of the ankle*／*Anterior talofibular ligament*／*Posterior talofibular ligament*. Radiopaedia.org（實際查證 accessed 2026-07-05）：外側副韌帶由 ATFL、CFL、PTFL 三條組成、抵抗內翻；ATFL 為「最弱」且「最常受傷」之外側韌帶；PTFL 為「最少受傷」之外側韌帶（次要穩定角色）；PTFL MRI 常呈條紋狀。Spring ligament 為跟舟足底韌帶，屬內側／足底結構。
[^2]: **Tier 1** 原題引用 *Magn Reson Imaging Clin N Am* 16 (2008):1–18（p.2；Elsevier MRI Clinics 踝韌帶 MRI 章節，Tier 1）：外側副韌帶中 PTFL 最強最厚、ATFL 最弱最常撕裂，CFL 居中；與 STATdx *Ankle and Subtalar Instability*（MSK）所述外側不穩以 ATFL±CFL 受累為主一致。

## 精確生成提示詞

```text
Use case scientific-educational. Generate ONE polished Traditional Chinese radiology summary infographic, landscape 16:9, white background navy title teal accent, spacious readable text. All images pedagogical schematics not patient scans. Title「外側踝韌帶：ATFL、CFL、PTFL」. Three simple labeled bone-pair link diagrams not complex 3D ankle: fibula-to-talus anterior ATFL「最常受傷」; fibula-to-calcaneus CFL; fibula-to-talus posterior PTFL「最強，較少受傷」. Include full English ligament names. Bottom「Spring ligament 屬內側足底支撐，非外側三韌帶。」 Use ONLY the specified claims and labels, no invented findings thresholds therapy recommendations sources or logos. All Chinese Traditional. Footer exactly「教學示意圖｜待醫師覆核」. Ensure scientifically correct relationships and legible labels.
```
