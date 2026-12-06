---
name: Cerebral Venous Thrombosis — MRI Signal Evolution
subspecialty:
  - NR
source_concept: "[[concepts/cerebral-venous-thrombosis-mri]]"
source_sha256: 79768f9e0807557f152e1b80999f82c9727b0636041ce8c0e0a38dca573e0205
publish: false
review_status: needs-physician-review
---

# Cerebral Venous Thrombosis — MRI Signal Evolution

原始筆記：[[concepts/cerebral-venous-thrombosis-mri]]

> [!warning] 教學式改寫草稿・待醫師覆核
> 本文沿用原稿引用，未逐項重新查證。來源中的查閱日期與「已讀」紀錄屬原稿紀錄，不代表本輪查證。原稿疑義另列；題目與圖片保留原樣。



## 同樣是暗的，可能是血流，也可能是血栓

這篇的核心是血栓訊號隨時間改變。先分急性與亞急性，再看磁化率序列，最後用MRV確認顯影；不要只因T2呈黑色就認定是正常flow void。[^1]

| 時期／序列 | 原稿訊號與陷阱 |
|---|---|
| 急性T1 | 等訊號，原稿提醒容易不被辨認、與正常血管外觀混淆 |
| 急性T2 | 低訊號，可像正常flow void |
| 亞急性T1 | 轉高訊號 |
| T2* GRE／SWI | 磁化率造成誇大的訊號流失，有助找血栓 |

原引文列 **T1SE敏感度87%、T2*SW94%**，高於其他序列；這些是該來源結果，不是所有病程、設備或血管大小的固定敏感度。[^1]

## 怎麼把序列組合起來

原稿建議懷疑CVT納入T1SE與T2*GRE／SWI，分別回答血栓時序及磁化率問題，再以MRV評估靜脈竇顯影缺損。原文稱MRV為「間接但關鍵確認徵象」，此直接／間接用語與實際血栓顯影仍需核對。[^1]

原題容易混淆的是FLAIR血栓「訊號缺失」；原稿表示這不是典型直接徵象的標準描述，不應與T2*的磁化率訊號流失混成同一句。[^1]

## 回顧與待核對

先問時期，再問是哪種序列的黑訊號。原來源僅列Neurol Int日期與題解頁碼，欠完整文章識別；87%／94%、MRV措辭與FLAIR判題範圍須回原文核實。原血栓訊號全部保留，不新增未提供的逐日分期。

### 參考來源（原定義保留）

[^1]: *Neurol Int*. 2011 Nov 29（2018 交換考題詳解 p.59 引用；Tier 2）。急性血栓 T1 等訊號、T2 低訊號（似 flow void）；亞急性血栓 T1 轉高訊號；T2*GRE 因磁化率效應訊號誇大流失，T1SE（87%）與 T2*SW（94%）敏感度高於其他序列。

## 考題
```dataview
list from #交換 where contains(concepts, "cerebral-venous-thrombosis-mri")
```
