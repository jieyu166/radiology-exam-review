---
source_concept: "[[concepts/hrct-lung-technique]]"
source_sha256: d0af201971292a4f64bd0a962fcd5f420957c1ccdfec31adb4a58230acdbc390
name: HRCT of the Lung — Technique
subspecialty:
  - CH
  - Physics
publish: false
review_status: needs-physician-review
---

# HRCT of the Lung — Technique

原始筆記：[[concepts/hrct-lung-technique]]

> [!info] 教學式改寫草稿・待醫師覆核
> 本文沿用原稿引用與考題，未逐項重新查證；下列來源中的既有「accessed／實際查證」日期屬原稿紀錄，不代表本輪已開啟。此次僅重整與忠實改寫，不新增醫學來源。

## HRCT要看細節，先理解解析度和雜訊的交換

這篇先看薄切與重組，再按問題加吐氣或俯臥，最後排除假影。原主要用於ILD、emphysema、bronchiectasis及small airways disease，並非只是把一般胸CT畫面放大。[^1][^3]

## 第一步：薄切、演算法與訊號一起決定品質

原三支柱為≤1–1.5 mm薄切、high-spatial-frequency sharp／hard／bone kernel及足夠kVp／mAs。原現代協定另列0.5–0.625 mm，考題0.625–1.25 mm；這些是不同技術描述，不能把其中一個數字當所有設備唯一標準。[^1][^2][^3]

Sharp凸顯細網狀、結節、支氣管壁、小葉間隔與次級肺小葉，代價雜訊較高；肺、骨等高對比小結構常需銳利邊緣，腦／腹部等低對比軟組織則原偏soft kernel降噪。Ultra-smooth並非原HRCT考題正確策略。[^1][^3]

## 第二步：每一補充相位回答不同問題

主體全吸氣，必要時吐氣找air trapping／小氣道問題；下肺dependent opacity可加俯臥，區分墜積性塌陷與早期纖維化。不是所有陰影都靠同一相位，也不因需要高解析就無條件增加所有相位。[^1][^2][^3]

## 第三步：把技術假影與疾病分開

呼吸／運動假影、dependent opacity與高雜訊可妨礙細節。原提醒不要為降噪單純改smooth而失去細微結構；實際應先確認採集與重組是否滿足問題，再下纖維化或小氣道診斷。[^3]

## 回顧：目的決定技術選擇

薄切配適當sharp reconstruction顯示結構，吐氣辨氣體滯留，俯臥處理墜積混淆。原三者數值與演算法為來源年代的骨架，並不代表本輪已驗證最新掃描器。[^1][^2][^3]

## 待核對區

- 原「不可用smooth」應限診斷肺實質重組，不否定可另有軟組織系列；足夠kVp/mAs不是固定高劑量要求。現代0.5–0.625與2001來源、俯臥適應須依設備和臨床問題核對。

## 原稿考點（保留原文）

> [!note] 考點：關於肺部 HRCT,何者「不正確」?
> 「**用 ultra-smooth kernel 來降噪**」不正確——HRCT 用 **sharp（hard）kernel** 凸顯細微結構（噪訊較高但解析度佳）。吸／吐氣相、0.625–1.25 mm 薄切、主用於瀰漫性肺病皆正確。[^1]

### 參考來源
[^1]: 官方 2017 詳解；Elicker BM, Webb WR. *Fundamentals of High-Resolution Lung CT*, p.10：HRCT 用 sharp/hard 重組 kernel 凸顯肺與骨等小而離散特徵(代價噪訊高),軟組織用 soft kernel 降噪;薄切、吸／吐氣相、主評估瀰漫性肺病。
[^2]: Weerakkody Y, et al. *HRCT chest (protocol)*. Radiopaedia, rID-68126, DOI 10.53347/rID-68126（輔助來源）——**現代掃描器以 0.5–0.625 mm 薄切 + sharp reconstruction algorithm 取得 HRCT**；ILD 時另加**吐氣相、俯臥相**輔助——佐證 HRCT 用 sharp（非 smooth）kernel、薄切、吐氣相。
[^3]: **Tier 1** Kazerooni EA. *High-resolution CT of the lungs*. AJR Am J Roentgenol 2001;177(3):501-19（據 PubMed，DOI [10.2214/ajr.177.3.1770501](https://doi.org/10.2214/ajr.177.3.1770501)；Review；實際查證 accessed 2026-07-04）——肺 HRCT 技術與判讀之經典綜述：**薄切（≤1–1.5 mm）＋high-spatial-frequency（sharp/bone）重組演算法**以顯示次級肺小葉層級結構，**吐氣相偵測 air trapping、俯臥相區分墜積性變化與早期纖維化**；並討論 sharp kernel 之高雜訊代價與呼吸/dependent opacity 等假影陷阱。佐證 HRCT 用 sharp（非 smooth）kernel、薄切、吐/俯臥相之技術要點。原「官方/Radiopaedia」弱來源已由本次 AJR DOI Tier 1 查核升級。

## 題目
> [!question]- 關於肺部 high resolution CT,何者「不正確」? (2017-178)
> 「**用 ultra-smooth kernel 降噪**」不正確——HRCT 用 **sharp（hard）kernel** 凸顯細微結構。吸／吐氣相、0.625–1.25 mm 薄切、主用於瀰漫性肺病皆正確。[^1]

## 考題
```dataview
list from #交換 where contains(concepts, "hrct-lung-technique")
```
