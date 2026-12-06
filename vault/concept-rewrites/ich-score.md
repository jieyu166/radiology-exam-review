---
name: ICH Score — Intracranial Hemorrhage Risk Stratification
subspecialty:
  - NR
source_concept: "[[concepts/ich-score]]"
source_sha256: 19b5afde9d1c35e1fd0d1fa29798a7db1cb8aea654878fde7f09081429045e66
publish: false
review_status: needs-physician-review
---

# ICH Score — Intracranial Hemorrhage Risk Stratification

原始筆記：[[concepts/ich-score]]

> [!warning] 教學式改寫草稿・待醫師覆核
> 本文沿用原稿引用，未逐項重新查證。來源中的查閱日期與「已讀」紀錄屬原稿紀錄，不代表本輪查證。原稿疑義另列；題目與圖片保留原樣。



## 先分清楚：這個分數描述風險，不是決定放棄治療

ICH score把初始意識、血腫大小、腦室延伸、幕下來源與年齡加總，用於30天死亡風險分層。先會算分，再理解影像量測限制，最後記住它不會告訴我們出血病因，也不能取代個案處置。[^1][^2]

## 第一步：五個因子怎麼給分？

| 因子 | 給分 |
|---|---|
| GCS | **3–4：2分；5–12：1分；13–15：0分** |
| ICH體積 | **≥30cm³：1分；<30：0分** |
| IVH | 有1分、無0分 |
| Infratentorial origin | 幕下起源1分、否0分 |
| 年齡 | **≥80歲：1分；<80：0分** |

總分 **0–6**，GCS最多可貢獻2分，是原稿權重最高的項目。原文將五類列為30天死亡的獨立預測因子，應按原始建立研究理解。[^1][^2]

## 第二步：放射科最直接提供三項影像資訊

非增強CT以 **ABC／2**估體積：A是最大血腫層面的最長徑，B是同層垂直最長徑，C為涉及層數乘層厚，長度用cm，體積即cm³。這是估算，不是每個不規則形狀都符合的精確體積。[^2]

不規則、多分葉或凝血溶解血腫可高估／低估；接近30cm³門檻，需更注意跨層實際出血面積比例。再看側腦室、第三與第四腦室有無血，以及起源是否在腦幹／小腦等幕下；IVH同時與續發腦室擴大、水腦相關。[^2]

## 第三步：原考題的location陷阱要精確理解

原題把泛稱 **location of ICH** 列為非正式因子，正式欄位是 **infratentorial origin**。這並不是「位置完全不計分」，而是指定幕下與否，不依每個幕上部位分別給分。原題與note保留，避免把考題用語誤教成解剖位置無關。[^1]

## 分數之外，還要做什麼判讀？

原稿依皮質下／腦葉出血考慮CAA，基底節／視丘偏高血壓，說明score本身不辨病因。高分與較高死亡率關聯，原稿描述0分幾乎全存活、5–6分極高；這些是原研究層級結果，不是個別病人的確定結局。它用於初始presentation的標準化protocol與研究分層，**不是單憑分數放棄治療**。[^2]

原稿另稱自發性腦內出血占中風 **10–15%**，以及「至今無明確有效專一治療」。後者引用2001研究背景，不能當作2026現況；前者的族群亦需核對。這兩項原主張保留於此待查證，不延伸新治療建議。[^2]

## 回顧

五因子是GCS、30cm³、IVH、幕下、80歲。算完還要確認ABC／2限制、出血原因與臨床背景；「location不列入」只是原題措辭比較，不等於幕下位置不影響分數。

## 原稿考點提醒（保留原文）

> [!note] 考點：ICH score不包含何項因子？
> **Location of ICH（E）**——正式因子為更具體之「infratentorial origin」而非泛稱的「location」。GCS score、age≥80、infratentorial origin、IVH皆為正式納入之5因子。[^1]

### 參考來源（原定義保留）

[^1]: Hemphill JC 3rd, Bonovich DC, Besmertis L, Manley GT, Johnston SC. *The ICH score: a simple, reliable grading scale for intracerebral hemorrhage*. Stroke 2001 Apr;32(4):891-7（2018 交換考題詳解 p.244 引用；Tier 1 期刊）。ICH score五因子：GCS score(3–4:2分/5–12:1分/13–15:0分)、ICH volume(≥30cm³:1分)、IVH(有:1分)、infratentorial origin(是:1分)、age≥80(1分)，總分0–6，為30天死亡率獨立預測因子；「location of ICH」非正式因子。
[^2]: **Tier 1** Hemphill JC 3rd, Bonovich DC, Besmertis L, Manley GT, Johnston SC. *The ICH score: a simple, reliable grading scale for intracerebral hemorrhage*. Stroke 2001;32(4):891-897（據 PubMed，DOI [10.1161/01.str.32.4.891](https://doi.org/10.1161/01.str.32.4.891)；實際查證 accessed 2026-07-04）——原始建立ICH score之世代研究，明確列出GCS、age≥80、infratentorial origin、ICH volume≥30 cm³（以ABC/2法量測）、IVH五因子與其權重，並示範30天死亡率隨分數遞增。原「官方詳解」引用來源已由本次 DOI Tier 1 查核升級。

## 題目
> [!question]- Which is not the factor included in intracranial hemorrhage (ICH) score? (2018-334)
> **Location of ICH（E）**——正式因子為infratentorial origin，非泛稱之location。[^1]

## 考題
```dataview
list from #交換 where contains(concepts, "ich-score")
```
