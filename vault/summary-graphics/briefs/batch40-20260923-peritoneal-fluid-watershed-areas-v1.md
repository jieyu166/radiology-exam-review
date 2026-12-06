---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-23
source_concept: peritoneal-fluid-watershed-areas
source_sha256: 91a8fb497f566ce92301f85776577b1e59c49d48f6c272d60ab8c2603a749a7a
generation_method: builtin-imagegen
---

# 腹膜液流：繫膜引導路徑

![[summary-graphics/images/batch40-20260923-peritoneal-fluid-watershed-areas-v1.png]]

來源與考題：[[concepts/peritoneal-fluid-watershed-areas]]
圖片管理：[[summary-graphics/assets/asset-45ff408ccb8f5cf6]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

三種繫膜以抽象摺疊與液流示意；修正透明／黑底，非個別腹腔解剖流向圖。 頁尾已再次修正並讀回為待醫師覆核。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: 2019 交換考詳解；Radiographics. 2009 Mar-Apr;29(2):347-373, p.348。

## 精確生成提示詞

```text
Use case scientific-educational. ONE landscape 16:9 Traditional Chinese medical teaching infographic. White background navy titles teal accents, large readable labels with ample spacing. Title「腹膜液流：繫膜引導路徑」. Abstract transparent sheets direct bluefluidarrows, explicitlylabel「路徑概念示意」. Threecards「橫結腸繫膜」「小腸繫膜」「乙狀結腸繫膜」. Bottom「繫膜皺褶影響液流與聚積；不是自由均勻分布。」 No realistic abdominaldirections or erroneousflowmap.. STRICT: only specified claims. No invented anatomy, extra text, treatment algorithm or thresholds. All visuals labelled schematics, no simulated patient scans. Footer MUST exactly「教學示意圖｜待醫師覆核」visible with margin.
```

## 圖像修正提示詞

```text
Use opaque solid white background throughout. Remove all transparency or black background artifacts. Preserve all other illustrations, text and footer. Ensure entire navy title legible.

Second edit:
Edit ONLY the small bottom-right footer. Erase its current contents and replace with exactly these Traditional Chinese characters in readable navy text on opaque white: 「教學示意圖｜待醫師覆核」. No invented source attribution. No other change anywhere. Preserve opaque white background, all title/body text and illustrations.
```
