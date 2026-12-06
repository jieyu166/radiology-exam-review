---
source_concept: medulloblastoma-subtypes
source_sha256: e66ab8af19ad24890ef27e21750d5ca59605e4004d27e2423a52b9e941651af5
publish: false
review_status: needs-physician-review
name: medulloblastoma-subtypes
subspecialty:
  - NR
  - PED
---

# medulloblastoma-subtypes

原始概念：[[concepts/medulloblastoma-subtypes]]

> [!warning] 教學改寫草稿・待醫師覆核
> 本次沿用原稿引用，未逐項重新查證。下方來源文字所載的既往查證日期屬原稿記錄，不代表本次重新讀過來源。只借用先建立問題、再逐步解釋的教學方法，不將醫學內容歸於李宏毅。

## 位置可以提示亞群，不能取代分子分類

本文沿原 WHO 2016 四亞群教學框架：WNT、SHH、Group 3、Group 4。相關較完整原概念見 [[concepts/medulloblastoma-molecular-subgroups]]。先定位後顱窩腫瘤，再用年齡、DWI、增強與播散提出亞群方向，最終分子身分不能單靠影像決定。[^1]

| 原亞群 | 位置 | 年齡／原預後 |
|---|---|---|
| WNT-activated | Cerebellar peduncle／CPA，偏中線外 | 兒童至青少年，原最佳、存活 >90% |
| SHH-activated | Rostral cerebellar hemisphere | 嬰幼兒／成人雙峰，原中等 |
| Group 3 | 中線、第四腦室頂／蚓部 | 嬰幼兒至兒童，原最差；可邊界不清、廣泛不均質增強 |
| Group 4 | 中線、第四腦室 | 兒童至青少年，原中等；最常見約 35% |

表格是原影像關聯，不能把沒有典型位置的病例排除。[^1]

## DWI 與播散各回答不同問題

Medulloblastoma 原為小圓藍細胞、高細胞密度，DWI 受限、ADC 低，四群皆可見。它幫忙和較低度膠質瘤比較，但不是某一群專屬。Group 3 原常 leptomeningeal dissemination，需全脊髓增強 MRI 評 M stage；播散影響預後及放療範圍／劑量。[^1]

## 與其他兒童後顱窩腫瘤比較

Ependymoma 可經第四腦室出口塑形延伸、有鈣化，WNT 的 CPA／peduncle 外觀容易混淆。Pilocytic astrocytoma 常囊實、增強壁結節、ADC 較高；ATRT 年齡更小、侵襲性高。原應合用位置、ADC 與增強，不能單靠預後去定性。[^1]

## 臨床背景與治療版本

原稱兒童最常見惡性腦瘤、WHO grade 4 embryonal tumor，多後顱窩；阻塞第四腦室可頭痛、嘔吐、步態不穩。原治療手術＋craniospinal irradiation＋化療，依亞群與危險分層調整，WNT 減量治療原屬探索方向。[^1]

## 待核對：WHO 2016 簡表不是目前完整分類

原 WHO 四型與分子正式命名／TP53 等細分需依版本核對；>90% 未列存活年限、Group 4 35% 及影像型態不是每例必有。單一 RadioGraphics 年卷頁缺作者標題，無法以此重新認證全部位置、年齡與治療條件；尤其嬰幼兒不可直接套一律顱脊放療。

## 回顧

位置提出亞群方向，DWI 提示細胞密度，神經軸增強看播散；每個影像問題分開回答，再與分子結果整合。[^1]

## 原有參考來源（原樣保留）

[^1]: RadioGraphics 2018; 38:37-55

## 考題

```dataview
TABLE WITHOUT ID file.link AS 卡片, questionText AS 題目
FROM "vault/cards"
WHERE contains(concepts, "medulloblastoma-subtypes")
```
