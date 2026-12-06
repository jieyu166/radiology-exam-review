---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-14
source_concept: ankle-mortise-view
source_sha256: 8a02e8b3710e0aa4fdd32dd78bd120ffce914af3627808f5a5952373f5f9c2d7
generation_method: builtin-imagegen
---

# 踝 Mortise view：打開關節間隙

![[summary-graphics/images/batch20-20260914-ankle-mortise-view-v1.png]]

來源與考題：[[concepts/ankle-mortise-view]]
圖片管理：[[summary-graphics/assets/asset-020a47ad7534d84b]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

內轉角度與內外側關節間隙標示已讀回；不作精確擺位量角模板。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: 官方 2017 詳解附圖：AP/15-20度oblique(Mortise)/45度oblique三種踝關節攝影角度比較圖，Mortise view為足部內轉15-20度使內外髁等高、可同時顯示內外側關節間隙;標準AP view距骨遮蔽部分外髁。
[^2]: Bell D, et al. *Ankle (mortise view)*. Radiopaedia, rID-40730, DOI 10.53347/rID-40730（輔助來源）——**踝三視角系列之一，最適評估 tibial plafond 與兩髁對 talar dome 之 mortise 關節**；技術為**下肢內轉 15°–20°，使 intermalleolar line 平行偵測器**；適應症含疑似骨折/脫位、osteochondral injury、骨關節炎——佐證角度與用途。
[^3]: **Tier 1** Okanobo H, Khurana B, Sheehan S, et al. *Simplified diagnostic algorithm for Lauge-Hansen classification of ankle injuries*. RadioGraphics 2012;32(2):E71-84（據 PubMed，DOI [10.1148/rg.322115017](https://doi.org/10.1148/rg.322115017)；Review；實際查證 accessed 2026-07-04）——**以 AP、mortise、lateral 三張踝 X 光及『受傷時足位＋變形力方向』兩準則，依 Lauge-Hansen 系統將踝損傷分型並指導治療**；踝損傷依機轉呈可預測之韌帶斷裂/骨折序列。佐證 mortise view 為三視角必要組合、榫關節對稱性判讀與機轉導向分類。原「官方/Radiopaedia」弱來源已由本次 RadioGraphics DOI Tier 1 查核升級。

## 精確生成提示詞

```text
Use case scientific-educational. Generate ONE polished Traditional Chinese radiology summary infographic, landscape 16:9, white background navy title teal accent, spacious readable text. All images pedagogical schematics not patient scans. Title「踝 Mortise view：打開關節間隙」. Simple positioning top view foot inward rotation arrow「下肢內轉約 15–20°」. Separate schematic ankle mortise frontal showing tibia medial fibula lateral talus below with joint spaces labelled「同時評估內、外側關節間隙」. Bottom「擺位示意；旋轉不足會影響間隙判讀。」 Use ONLY the specified claims and labels, no invented findings thresholds therapy recommendations sources or logos. All Chinese Traditional. Footer exactly「教學示意圖｜待醫師覆核」. Ensure scientifically correct relationships and legible labels.
```
