---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-23
source_concept: radiation-deterministic-effects
source_sha256: 5d334d255a45d7f2235d0a0d2e59ede88015b547c9b81ad9450d5c859b59509f
generation_method: builtin-imagegen
---

# 組織反應：閾值與嚴重度

![[summary-graphics/images/batch40-20260923-radiation-deterministic-effects-v1.png]]

來源與考題：[[concepts/radiation-deterministic-effects]]
圖片管理：[[summary-graphics/assets/asset-ab0d78ac9fc82989]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

閾值後反應嚴重度上升；無臨床數值門檻，刪除易誤解的內照射箭頭。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: *Acute radiation syndrome*. Radiopaedia.org（實際查證 accessed 2026-06-17）：ARS「usually over 0.5 Gy」全身/部分照射;**hematopoietic 1–8 Gy**、gastrointestinal 5–20 Gy。
[^2]: 性腺/晶體確定性效應閾值（males, acute single exposure）。
[^3]: 102年第一次專門職業及技術人員高等考試 放射師考試（2018 交換考題詳解 p.289 引用；Tier 2/3 國考題）。輻射防護目的為防止發生確定效應(deterministic effects，有閾值可完全避免)、並限制機率效應(stochastic，無閾值)之發生率；輻射工作人員可在劑量限值內接受輻射。
[^3]: 官方2020詳解；The Essential Physics for Medical Imaging, 3rd ed., p.772（題目所引）——眼球水晶體劑量限度以防止確定效應（白內障）為考量而訂定；性腺/肺/甲狀腺劑量限度主要考量隨機效應；眼球水晶體職業等價劑量限度100mSv/5年或50mSv/年。
[^4]: 官方2020詳解；Ref: 原子、輻射、與輻射防護, Ch.13, p.566（題目所引）——確定性效應損害程度取決於劑量、存在閾值；隨機性效應損害程度與劑量無關、不存在閾值、發生機率與劑量有關；遺傳效應屬隨機性效應而非確定性效應。
[^5]: 官方2020詳解；Ref: 游離輻射防護安全標準第七條（民國94年修正版）（題目所引）——輻射工作人員有效劑量一年50mSv/五年100mSv；眼球水晶體等價劑量一年內不得超過150mSv；皮膚或四肢等價劑量一年內不得超過500mSv；一般人有效劑量1mSv、眼球水晶體15mSv/年、皮膚或四肢50mSv/年。

## 精確生成提示詞

```text
Use case scientific-educational. ONE landscape 16:9 Traditional Chinese medical teaching infographic. White background navy titles teal accents, large readable labels with ample spacing. Title「組織反應：閾值與嚴重度」. Schematicplot x劑量 y反應嚴重度, staysflat until labeled「閾值示意」 then rises. Three pictorialcards「組織種類」「照射方式」「時間因素」. Bottom「閾值與反應依條件而異；此圖不提供臨床劑量門檻。」 No doseunitsorlaw.. STRICT: only specified claims. No invented anatomy, extra text, treatment algorithm or thresholds. All visuals labelled schematics, no simulated patient scans. Footer MUST exactly「教學示意圖｜待醫師覆核」visible with margin.
```

## 圖像修正提示詞

```text
Keep threshold curve and text. In 照射方式 panel replace all three radiation drawings and their labels with one simple clock-and-beam icon labeled「照射條件影響反應」. No internal irradiation arrow diagram. Add「低於閾值：無此組織反應」under left graph. Preserve footer.
```
