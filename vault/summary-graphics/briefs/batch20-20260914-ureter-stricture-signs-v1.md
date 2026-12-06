---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-14
source_concept: ureter-stricture-signs
source_sha256: f5b824f559a15d97e37d7a69a4095094d2409ee5405af24542912fb0fda06dfa
generation_method: builtin-imagegen
---

# 輸尿管徵象：先定位再看形態

![[summary-graphics/images/batch20-20260914-ureter-stricture-signs-v1.png]]

來源與考題：[[concepts/ureter-stricture-signs]]
圖片管理：[[summary-graphics/assets/asset-60365926f2f02c3f]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

UPJ 箭頭與未擴張輸尿管關係正確；結核管形屬概念示意，不代表固定演變順序。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: 據 PubMed，Nakai H, et al. Imaging of Upper Tract Urothelial Carcinoma. RadioGraphics. 2024;44(11):e240056. [10.1148/rg.240056](https://doi.org/10.1148/rg.240056)（上泌尿道解剖、UPJ/輸尿管狹窄與充盈缺損之影像判讀）；並參 2019 交換考詳解（balloon on a string 定位於 UPJ）。
[^2]: 據 PubMed，Gaudiano C, et al. Multidetector CT urography in urogenital tuberculosis: use of reformatted images. Abdom Radiol (NY). 2017;42(9):2314-2324. [10.1007/s00261-017-1129-0](https://doi.org/10.1007/s00261-017-1129-0)。

## 精確生成提示詞

```text
Use case scientific-educational. Generate ONE polished Traditional Chinese radiology summary infographic, landscape 16:9, white background navy title teal accent, spacious readable text. All images pedagogical schematics not patient scans. Title「輸尿管徵象：先定位再看形態」. Left stylized renal pelvis dilated to UPJ with narrow NONDILATED ureterbelow, arrowatjunction label「Balloon on a string」「典型定位：UPJ」. Right 3 schematic tubular profiles labelled「Sawtooth 鋸齒」「Pipe-stem 僵直」「Beaded 串珠」, grouplabel「可見於泌尿道結核」. Bottom「形態提示不能取代病原學或組織學確認。」 No progression arrows. Use ONLY the specified claims and labels, no invented findings thresholds therapy recommendations sources or logos. All Chinese Traditional. Footer exactly「教學示意圖｜待醫師覆核」. Ensure scientifically correct relationships and legible labels.
```
