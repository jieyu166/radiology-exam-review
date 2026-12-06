---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-24
source_concept: lung-disease-distribution
source_sha256: 8b96f65d012278cf4b3589c71b855d215614493d2a5193110c3c1446da032ffe
generation_method: builtin-imagegen
---

# 肺病分布：上肺與下肺周邊

![[summary-graphics/images/batch40-20260924-lung-disease-distribution-v1.png]]

來源與考題：[[concepts/lung-disease-distribution]]
圖片管理：[[summary-graphics/assets/asset-7738573a6d737a5e]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

讀回確認上肺與下肺周邊常見分布配對；保留分布不能單獨確診。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: 官方 2017 詳解；Primer of Diagnostic Imaging 5th ed., p.31-33,65：上肺＝sarcoidosis/silicosis/CWP;下肺周邊＝asbestosis/IPF。
[^2]: Gaillard F, et al. *Asbestosis*. Radiopaedia, rID-5017, DOI 10.53347/rID-5017（輔助來源）——石綿纖維吸入相關之纖維化肺病，**纖維化為下肺葉（lower lobe）為主、可進展**，肺癌風險增加，胸膜斑塊表現不定——佐證 asbestosis 屬下肺分布（非上肺）。
[^3]: **Tier 1** Zompatori M, Sverzellati N, Poletti V, et al. *High-resolution CT in diagnosis of diffuse infiltrative lung disease*. Semin Ultrasound CT MR 2005;26(5):332-47（據 PubMed，DOI [10.1053/j.sult.2005.07.004](https://doi.org/10.1053/j.sult.2005.07.004)；Review；實際查證 accessed 2026-07-04）——**胸片為第一線、HRCT 為評估肺間質與診斷瀰漫性浸潤肺病（DILD）之最佳工具**；**以 HRCT 之 signs/patterns/distributions + 臨床綜合判讀之實務途徑**——上/下肺與中央/周邊分布為縮小 DDx 之關鍵軸（上肺 sarcoid/silicosis/CWP/PLCH/TB、下肺周邊 asbestosis/UIP）。原「官方/Radiopaedia」弱來源已由本次 Semin Ultrasound CT MR DOI Tier 1 查核升級。

## 精確生成提示詞

```text
Create one professional Traditional Chinese radiology teaching Summary infographic, 16:9 landscape, opaque white background, navy headings and teal accents, large legible text, generous margins. Use clean conceptual illustrations, not fake patient scans. Do not add clinical claims, citations, invented source names, numerical thresholds or decorative molecular structures. Title exactly「肺病分布：上肺與下肺周邊」. Content and visual specification: Two pairedlung silhouettes, left highlightapices label「上肺為主：sarcoidosis、silicosis、CWP」; right highlightbasalperipheralouterregions label「下肺／周邊：asbestosis、UIP」. Bottom「好發分布是線索，不能單独確診。」Nootherdiseases. Footer exactly「教學示意圖｜待醫師覆核」. All anatomy schematics must be simplified and accurate; prefer relationship diagrams to uncertain realistic anatomy.
```

## 圖像修正提示詞

```text
本圖無額外編輯提示詞。
```
