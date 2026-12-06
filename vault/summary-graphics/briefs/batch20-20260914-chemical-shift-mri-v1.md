---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-14
source_concept: chemical-shift-mri
source_sha256: a90ab166e7d96235826c4535966c94f99dee14c8cdf0c0e70385cd60dc31af35
generation_method: builtin-imagegen
---

# 反相位訊號下降：需要脂與水

![[summary-graphics/images/batch20-20260914-chemical-shift-mri-v1.png]]

來源與考題：[[concepts/chemical-shift-mri]]
圖片管理：[[summary-graphics/assets/asset-8966c87c88669caa]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

已確認脂水同體素與單一成分對照；生成器補上純水欄，與抵消原理一致。箭頭僅示意，不表示定量脂肪比例。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: *In-phase and out-of-phase sequences*. Radiopaedia.org, rID-42534, DOI 10.53347/rID-42534（輔助來源）——IP/OOP＝同 TR、兩 TE 之成對 GRE；主用途為以 **OOP 相對 IP 掉訊號偵測微觀（細胞內）脂**（脂肪肝、focal fatty sparing、腎上腺腺瘤、lipid-poor AML、RCC、胸腺增生、骨髓）；**hemochromatosis 之鐵於 in-phase（TE 較長）掉訊號**；反相位脂-水界面 India ink artifact。
[^2]: **Tier 1** Outwater EK, Blasbalg R, Siegelman ES, Vala M. *Detection of lipid in abdominal tissues with opposed-phase gradient-echo images at 1.5 T: techniques and diagnostic importance*. RadioGraphics 1998;18(6):1465-1480（據 PubMed，DOI [10.1148/radiographics.18.6.9821195](https://doi.org/10.1148/radiographics.18.6.9821195)，實際查證 accessed 2026-07-03）——**OOP 相對 IP 之相對訊號流失可定性評估組織內少量脂質**；**須與 in-phase 以相似參數比對以控制 T1 與 T2\* 效應、方能確認脂質**；frequency-selective fat-sat 主用於辨識以脂肪為主之腫塊（如 AML）；OOP 可鑑別含脂之腎上腺腺瘤 vs 無脂之轉移；適用譜含脂肪肝、肝細胞性腫瘤、myelolipoma、腎上腺皮質癌、AML、RCC；**肝內脂質幾乎僅見於原發肝細胞性腫瘤**、腎/腎上腺可為局部脂或瀰漫脂。原「官方 2019 詳解／MRI physics」弱來源已由本次 Tier 1 RadioGraphics 查核升級。

## 精確生成提示詞

```text
Use case scientific-educational. Generate ONE polished Traditional Chinese radiology summary infographic, landscape 16:9, white background navy title teal accent, spacious readable text. All images pedagogical schematics not patient scans. Title「反相位訊號下降：需要脂與水」. Three voxel diagrams.「同一體素：脂＋水」 show IP parallel arrows and OOP opposing unequal arrows producing smaller net signal.「純脂肪」 single arrow, text「缺乏水，不能用脂水抵消解釋變暗」. Bottom「反相位沒有下降，不代表沒有脂肪。」 No iron comparison, no numerical TE. Use ONLY the specified claims and labels, no invented findings thresholds therapy recommendations sources or logos. All Chinese Traditional. Footer exactly「教學示意圖｜待醫師覆核」. Ensure scientifically correct relationships and legible labels.
```
