---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-24
source_concept: hrct-lung-technique
source_sha256: d0af201971292a4f64bd0a962fcd5f420957c1ccdfec31adb4a58230acdbc390
generation_method: builtin-imagegen
---

# HRCT：解析度與雜訊的取捨

![[summary-graphics/images/batch40-20260924-hrct-lung-technique-v1.png]]

來源與考題：[[concepts/hrct-lung-technique]]
圖片管理：[[summary-graphics/assets/asset-baceb0751795ab45]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

讀回確認 sharp／soft kernel 取捨、薄切與吸吐氣用途。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: 官方 2017 詳解；Elicker BM, Webb WR. *Fundamentals of High-Resolution Lung CT*, p.10：HRCT 用 sharp/hard 重組 kernel 凸顯肺與骨等小而離散特徵(代價噪訊高),軟組織用 soft kernel 降噪;薄切、吸／吐氣相、主評估瀰漫性肺病。
[^2]: Weerakkody Y, et al. *HRCT chest (protocol)*. Radiopaedia, rID-68126, DOI 10.53347/rID-68126（輔助來源）——**現代掃描器以 0.5–0.625 mm 薄切 + sharp reconstruction algorithm 取得 HRCT**；ILD 時另加**吐氣相、俯臥相**輔助——佐證 HRCT 用 sharp（非 smooth）kernel、薄切、吐氣相。
[^3]: **Tier 1** Kazerooni EA. *High-resolution CT of the lungs*. AJR Am J Roentgenol 2001;177(3):501-19（據 PubMed，DOI [10.2214/ajr.177.3.1770501](https://doi.org/10.2214/ajr.177.3.1770501)；Review；實際查證 accessed 2026-07-04）——肺 HRCT 技術與判讀之經典綜述：**薄切（≤1–1.5 mm）＋high-spatial-frequency（sharp/bone）重組演算法**以顯示次級肺小葉層級結構，**吐氣相偵測 air trapping、俯臥相區分墜積性變化與早期纖維化**；並討論 sharp kernel 之高雜訊代價與呼吸/dependent opacity 等假影陷阱。佐證 HRCT 用 sharp（非 smooth）kernel、薄切、吐/俯臥相之技術要點。原「官方/Radiopaedia」弱來源已由本次 AJR DOI Tier 1 查核升級。

## 精確生成提示詞

```text
Create one professional Traditional Chinese radiology teaching Summary infographic, 16:9 landscape, opaque white background, navy headings and teal accents, large legible text, generous margins. Use clean conceptual illustrations, not fake patient scans. Do not add clinical claims, citations, invented source names, numerical thresholds or decorative molecular structures. Title exactly「HRCT：解析度與雜訊的取捨」. Content and visual specification: Two pairedabstracttextures「Sharp kernel：邊緣清楚、雜訊較高」「Soft kernel：較平滑」. Lower twocards「薄切：看細節」「必要時吐氣相：評估 air trapping」. Bottom「以全吸氣影像為主，技術依臨床問題調整。」Nofixedmillimeters. Footer exactly「教學示意圖｜待醫師覆核」. All anatomy schematics must be simplified and accurate; prefer relationship diagrams to uncertain realistic anatomy.
```

## 圖像修正提示詞

```text
本圖無額外編輯提示詞。
```
