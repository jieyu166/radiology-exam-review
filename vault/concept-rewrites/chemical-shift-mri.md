---
name: Chemical Shift MRI (In-phase / Opposed-phase)
subspecialty:
  - ABD
  - MSK
source_concept: "[[concepts/chemical-shift-mri]]"
source_sha256: a90ab166e7d96235826c4535966c94f99dee14c8cdf0c0e70385cd60dc31af35
publish: false
review_status: needs-physician-review
---

# Chemical Shift MRI (In-phase / Opposed-phase)

原始筆記：[[concepts/chemical-shift-mri]]

> [!warning] 教學式改寫草稿・待醫師覆核
> 本文沿用原稿引用，未逐項重新查證。來源中的查閱日期與「已讀」紀錄屬原稿紀錄，不代表本輪查證。原稿疑義另列；題目與圖片保留原樣。



## 先看哪個TE變暗，再問脂或鐵

原稿用同TR、兩個TE的成對GRE比較脂水相位；1.5T例為OOP約 **2.2 ms**、IP約 **4.4 ms**。先理解脂水同voxel相消，再看長TE的T2*影響，最後落到器官病灶；不能僅依「哪張暗」就忽略採集參數。[^1][^2]

## 同一voxel有什麼，決定能否相消

微觀／細胞內脂與水並存，OOP兩者向量相反，使訊號下降。原稿應用包括脂肪肝、focal fatty sparing／infiltration、腎上腺腺瘤與癌／轉移鑑別、lipid-poor AML、RCC、胸腺增生與骨髓。必須對照參數相近的IP以控制T1、T2*，才討論脂質。[^1][^2]

脂水界面同樣機轉形成India ink黑線，可確認OOP，不要誤為病灶。純巨觀脂缺水，OOP不整體相消，主要邊缘有India ink；myelolipoma或脂肪為主的AML可用frequency-selective fat-sat與其他影像確認。[^1][^2]

## 鐵的方向為何可能相反

在原稿IP較長TE的配對，鐵、出血、金屬、黑色素的磁化率／T2*讓IP更暗。肝脂肪OOP降、鐵過載IP降是原比較；兩者並存須看TE及主導效應，不能把IP名稱本身當作鐵檢查。相關 [[concepts/hepatic-iron-overload-mri]]、[[concepts/gre-hemorrhage-detection]]。[^1]

## 器官應用與原稿尚缺的門檻

腎上腺原文稱OOP相對IP下降「≥某比例」，以chemical-shift ratio或adrenal SI index支持富脂腺瘤；並未給數值，本次也不補造門檻。原來源適用病灶還含adrenocortical carcinoma、HCC／肝腺瘤、myelolipoma、AML、RCC。[^1][^2]

原稿整理肝脂質「幾乎僅見原發肝細胞腫瘤與脂肪肝」，腎／腎上腺可局部脂（AML／myelolipoma）或瀰漫脂（clear-cell RCC／腺瘤）。這些器官型態及「幾乎僅」用語來自舊來源，範圍需覆核，不拿脂質存在直接定良惡性。[^2]

## 回顧與待核對

先確認參數，分清內部脂水相消、邊緣India ink及TE相關磁化率。原稿「同參數」實際仍有TE不同，須理解為其餘比較條件；「IP暗就是鐵」「巨觀脂絕不整體降」、器官限制與未給的SI門檻均保留適用限制。沒有新增定量或診斷公式。

## 原稿考點提醒（保留原文）

> [!note] 考點：關於 chemical shift（in-/opposed-phase）成像
> **反相位掉訊號代表「微觀/細胞內脂」**（脂肪肝、腎上腺腺瘤）；**巨觀塊狀脂不會整體掉訊號**（僅邊緣 India ink）；**in-phase 掉訊號代表鐵/出血/金屬/黑色素（磁化率）**——脂與鐵掉訊號的 TE 方向相反，是核心鑑別。[^1]

### 參考來源（原定義保留）

[^1]: *In-phase and out-of-phase sequences*. Radiopaedia.org, rID-42534, DOI 10.53347/rID-42534（輔助來源）——IP/OOP＝同 TR、兩 TE 之成對 GRE；主用途為以 **OOP 相對 IP 掉訊號偵測微觀（細胞內）脂**（脂肪肝、focal fatty sparing、腎上腺腺瘤、lipid-poor AML、RCC、胸腺增生、骨髓）；**hemochromatosis 之鐵於 in-phase（TE 較長）掉訊號**；反相位脂-水界面 India ink artifact。
[^2]: **Tier 1** Outwater EK, Blasbalg R, Siegelman ES, Vala M. *Detection of lipid in abdominal tissues with opposed-phase gradient-echo images at 1.5 T: techniques and diagnostic importance*. RadioGraphics 1998;18(6):1465-1480（據 PubMed，DOI [10.1148/radiographics.18.6.9821195](https://doi.org/10.1148/radiographics.18.6.9821195)，實際查證 accessed 2026-07-03）——**OOP 相對 IP 之相對訊號流失可定性評估組織內少量脂質**；**須與 in-phase 以相似參數比對以控制 T1 與 T2\* 效應、方能確認脂質**；frequency-selective fat-sat 主用於辨識以脂肪為主之腫塊（如 AML）；OOP 可鑑別含脂之腎上腺腺瘤 vs 無脂之轉移；適用譜含脂肪肝、肝細胞性腫瘤、myelolipoma、腎上腺皮質癌、AML、RCC；**肝內脂質幾乎僅見於原發肝細胞性腫瘤**、腎/腎上腺可為局部脂或瀰漫脂。原「官方 2019 詳解／MRI physics」弱來源已由本次 Tier 1 RadioGraphics 查核升級。

## 題目
> [!question]- 關於化學位移成像（in-/opposed-phase），何者敘述正確？ (2019)
> **反相位掉訊號＝微觀/細胞內脂；in-phase 掉訊號＝鐵/出血/金屬/黑色素（磁化率）；巨觀塊狀脂不會在反相位整體掉訊號（僅邊緣 India ink）。**[^1]

## 考題
```dataview
list from #交換 where contains(concepts, "chemical-shift-mri")
```
