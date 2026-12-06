---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-14
source_concept: bowel-wall-us-gut-signature
source_sha256: 57530c7e255c62f141aa982c567191852f9e7afb99fe6cd8891b114431d7a473
generation_method: builtin-imagegen
---

# Gut signature：腸壁五層交替回音

![[summary-graphics/images/batch20-20260914-bowel-wall-us-gut-signature-v1.png]]

來源與考題：[[concepts/bowel-wall-us-gut-signature]]
圖片管理：[[summary-graphics/assets/asset-505626ef4f0fc220]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

由腸腔向外 1–5 層高低交替正確；刻意不附爭議性組織層對照，紋理非病例影像。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: 官方 2020 詳解；Ref: *Nongynecologic Findings Seen at Pelvic US*. RadioGraphics 2017;37(7):2045-2062, DOI 10.1148/rg.2017170053（題目所引；accessed 2026-07-03）——正常腸壁呈交替高低回音同心圓環（gut signature）；小腸壁 ≤3 mm、大腸壁 ≤4 mm；經腹超音波視野較廣優於經陰道；膿瘍內可見漂浮回音。
[^2]: Gaillard F, et al. *Gut signature sign*. Radiopaedia, rID-25173, DOI 10.53347/rID-25173——腸壁 **5 層交替高/低回音**（淺層黏膜 echogenic / 黏膜肌層 hypoechoic / **submucosa echogenic 最厚** / 固有肌層 hypoechoic / 漿膜 echogenic）；intussusception 之配置與正常 5 層不同。

## 精確生成提示詞

```text
Use case scientific-educational. Generate ONE polished Traditional Chinese radiology summary infographic, landscape 16:9, white background navy title teal accent, spacious readable text. All images pedagogical schematics not patient scans. Title「Gut signature：腸壁五層交替回音」. Large schematic bowel crosssection zoom and flat five horizontal layers from lumenoutward alternating bright dark bright dark bright, numbered1to5 and label「高、低、高、低、高」. Heading「由腸腔向外觀察」 with arrow. Do NOT assign histologic layer names. Bottom「看層次是否保留；不能把腸壁簡化成單一高回音環。」 Use ONLY the specified claims and labels, no invented findings thresholds therapy recommendations sources or logos. All Chinese Traditional. Footer exactly「教學示意圖｜待醫師覆核」. Ensure scientifically correct relationships and legible labels.
```
