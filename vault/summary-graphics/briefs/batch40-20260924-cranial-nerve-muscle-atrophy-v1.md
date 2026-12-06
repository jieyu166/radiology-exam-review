---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-24
source_concept: cranial-nerve-muscle-atrophy
source_sha256: 171e03f5d952478c272ba718744336ba38d586fcb2b0635f7ef8e2639136823e
generation_method: builtin-imagegen
---

# 顱神經去神經：從肌群回查神經

![[summary-graphics/images/batch40-20260924-cranial-nerve-muscle-atrophy-v1.png]]

來源與考題：[[concepts/cranial-nerve-muscle-atrophy]]
圖片管理：[[summary-graphics/assets/asset-6c8f5c79745a2409]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

已移除錯誤神經走向及深部肌肉定位，簡化成肌群關係；讀回 V3、XI、XII 與時間變化。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: 2019 交換考詳解；*Cranial nerves*, Radiopaedia.org（輔助來源）——去神經化萎縮需該神經含運動纖維；CN VIII 純感覺（聽覺＋平衡）無運動成分；CN V（咀嚼肌）、CN VII（表情肌）、CN XII（舌肌）損傷可致萎縮。與 [^2] STATdx 一致。
[^2]: **Tier 1** Lee J, Wiggins RH. *Hypoglossal Nerve Motor Denervation*（Head and Neck, Dx）. STATdx, Elsevier, updated 06/25/25（85 refs；實際查證 accessed 2026-07-03）——去神經影像時序：**急性 <1 月（腫脹水腫、↑T2、變強化）→ 亞急性 1–20 月（脂肪置換、↑T1、↓強化）→ 慢性 >20 月（脂肪萎縮、無強化）**；關鍵＝單側變化之銳利分界線；LMN 舌偏患側/UMN 偏對側（雙側支配故短暫）；palatoglossus 由 CN X 支配；易誤為腫瘤（flaccid hemitongue、FDG 攝取）；病因（顱底/術後/血管/放射）；多顱神經症候群（Tapia/Collet-Sicard/Villaret/Guillain-Alajouanine-Garcin）；對比 MR 評神經全程；去神經不可逆必進展。原「2019 交換考詳解/Radiopaedia only」弱來源已由本次 STATdx Tier 1 查核升級。

## 精確生成提示詞

```text
Create one professional Traditional Chinese radiology teaching Summary infographic, 16:9 landscape, opaque white background, navy headings and teal accents, large legible text, generous margins. Use clean conceptual illustrations, not fake patient scans. Do not add clinical claims, citations, invented source names, numerical thresholds or decorative molecular structures. Title exactly「顱神經去神經：從肌群回查神經」. Content and visual specification: Three matchingicons「V3 → 咀嚼肌」「XI → SCM／斜方肌」「XII → 舌肌」 no exactanatomy. Lowerphasecards「早期可水腫、T2 高訊號」「慢性可脂肪化與萎縮」. Bottom「依支配分布找病灶；時序不以固定月份一概而論。」Noinevitableprogression. Footer exactly「教學示意圖｜待醫師覆核」. All anatomy schematics must be simplified and accurate; prefer relationship diagrams to uncertain realistic anatomy.
```

## 圖像修正提示詞

```text
Edit this infographic to correct the identified error. Keep Traditional Chinese, 16:9 opaque white background, navy/teal style. Replace all THREE detailed head/neck anatomy illustrations with abstract relationship icons, no nerve course or muscle localization. Cards exactly V3 → 咀嚼肌 ; XI → 胸鎖乳突肌／斜方肌 ; XII → 舌肌. Preserve early edema/chronic fat atrophy text and footer. Footer exactly 教學示意圖｜待醫師覆核. Do not add extra claims.
```
