---
source_concept: cbct-vs-mdct
source_sha256: 796dd7f886d12bf60f276eeb252174319867a673359a0110b4e78387b18426b3
publish: false
review_status: needs-physician-review
---

原筆記：[[concepts/cbct-vs-mdct]]

> [!warning] 教學式改寫草稿・待醫師覆核
> 原文引用與考題保留；本輪重新查證範圍另列於文末。未逐項重新核實的原主張不可視為已驗證。

# CBCT 與 MDCT：空間解析好，不等於時間解析也好

這是一篇成像物理比較。先分清 **看得多細（空間解析）** 與 **多快取得所需資訊（時間解析）**，再看散射及臨床用途，就能理解原題為何把 higher temporal resolution 列為錯誤。[^1]

## 一、從幾何理解原稿的差異

原稿描述 CBCT 使用錐狀束與 2D 平板偵測器，一次旋轉取得涵蓋 FOV 的容積；MDCT 則以扇狀束、多排偵測器與快速螺旋掃描作比較。這是原 2009 頭頸 CBCT 文獻的教學框架，不代表所有現代 CT 幾何與掃描方式只有這兩種固定形式。[^1]

| 比較面向 | 原稿對 CBCT 相較 MDCT 的描述 | 應保留的條件 |
|---|---|---|
| 空間解析 | 可有較高、等向性解析，適合高對比細節 | 依設備、voxel 與用途，不能說所有 CBCT 都必優於所有 MDCT |
| 時間解析 | 較慢旋轉、取得時間長 | 原題方向是較低，不能與空間解析混同 |
| 重建時間 | 較長 | 是來源年代與設備的比較，非固定永遠如此 |
| 散射／低對比 | 散射較多、偽影增加、低對比偵測受限 | 骨細節清楚不等於軟組織對比同樣好 |
| 劑量 | 原稿可用相對低劑量顯示高對比結構 | 必須有比較協定與 FOV，不能只看 CBCT 名稱判劑量 |

散射是原稿列的主要品質限制，也提有多種抑制方法；本篇不補未提供的算法或性能數值。[^1][^2]

## 二、把技術優勢接到臨床問題

牙齒、骨、顳骨、副鼻竇與顱顏高對比結構，是原來源討論的用途，原稿也列介入導引。低對比軟組織、實質器官與動態／心臟等時間敏感問題，不能僅因細骨看得清楚就認為 CBCT 可全面取代 MDCT。[^1][^2]

大 FOV 也可能出現上頜竇滯留囊腫、鼻竇炎、頸動脈鈣化等偶然發現；原稿要求完整影像由合格者判讀，不只看最初關心的牙或骨。[^3]

## 三、原引用有一個不能省略的對象差異

正文稱 CBCT「不應取代 conventional CT 作全面評估」，但其 incidental findings 綜述腳註寫的是「不應取代 conventional radiographs」。**Radiographs 與 CT 不是同一對象**；本輪保留原稿的限制方向，將該引用配對列為待核對，不能把它當已驗證的 CT 替代指引。[^3]

## 回到原題

2019-344 原答案保留 **2：higher temporal resolution** 為錯誤；原題其餘方向為 higher spatial resolution、longer reconstruction time、more scatter artifact。這些應連同頭頸 CBCT 的來源與設備背景記憶，不能推成跨世代所有設備的定律。

### 本輪查證範圍

本篇未新增技術或醫學來源；保留原 2009／2019 引用與比較項目，當代設備效能及 radiographs／CT 引用差異尚待重新查證。


### 原筆記參考來源（原樣保留）

[^1]: Miracle AC, Mukherji SK. Conebeam CT of the head and neck, part 1: physical principles. AJNR Am J Neuroradiol. 2009;30(6):1088-95. 據 PubMed，[DOI](https://doi.org/10.3174/ajnr.A1653)（原文：CBCT 提供「relatively low-dose high-spatial-resolution visualization of high-contrast structures」；討論散射與低對比偵測限制）。
[^2]: Miracle AC, Mukherji SK. Conebeam CT of the head and neck, part 2: clinical applications. AJNR Am J Neuroradiol. 2009;30(7):1285-92. 據 PubMed，[DOI](https://doi.org/10.3174/ajnr.A1654)（副鼻竇/顳骨/顱顏之臨床應用與 CBCT 適用範圍）。
[^3]: Dief S, et al. A systematic review on incidental findings in cone beam computed tomography (CBCT) scans. Dentomaxillofac Radiol. 2019;48(7):20180396. 據 PubMed，[DOI](https://doi.org/10.1259/dmfr.20180396)（CBCT 不應取代 conventional radiographs；偶然發現頻率高）。


> [!question]- 關於 Cone beam CT (CBCT) 與 MDCT 相比，何者為錯誤？ (2019-344)
> 正確答案 **2**：Higher temporal resolution（錯誤，CBCT 時間解析度較低）。[^1]

## 考題
```dataview
list from #交換 where contains(concepts, "cbct-vs-mdct")
```
