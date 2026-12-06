---
source_concept: mammography-dose-reduction-techniques
source_sha256: 31a551f4cb3a71e1937524d40dda45731146619bac12024208c013d5dbbcd6c7
publish: false
review_status: needs-physician-review
name: Mammography Dose Reduction Techniques
subspecialty:
  - Breast
  - Physics
---

# Mammography Dose Reduction Techniques

原始概念：[[concepts/mammography-dose-reduction-techniques]]

> [!warning] 教學改寫草稿・待醫師覆核
> 本次沿用原稿引用，未逐項重新查證。下方來源文字所載的既往查證日期屬原稿記錄，不代表本次重新讀過來源。只借用先建立問題、再逐步解釋的教學方法，不將醫學內容歸於李宏毅。

## 本篇先限定傳統 screen-film 系統

原降低底片式乳攝劑量的三種方法，是脂肪型乳房免 grid、用 fast screen-film、extended processing。它們分別改變散射處理、感度與顯影，不是可直接搬到 FFDM 的同一組操作。[^1]

## Grid 的代價用 Bucky factor 描述

Grid 吸收散射以提升對比，但需增加曝光；Bucky factor 是有 grid 與無 grid 所需入射劑量比，受 grid ratio 與 kVp 影響。原散射較少的脂肪型乳房可免 grid，緻密乳房多保留；實際是否可省略仍需足夠影像品質與設備條件。[^1]

## 提高感度會換來什麼影像代價

Fast screen-film 降低所需曝光，原代價為解析度降低或顆粒／雜訊增加，尤其要注意微鈣化可視性。Extended processing 延長顯影時間，原稱提高感度、降低曝光，同時犧牲對比或壓縮對比動態範圍；這些對比變化須核實際底片與處理條件，不能只背「越久越好」。[^1]

## 數位乳攝的優勢不能反證底片細節

原 FFDM 比 screen-film 動態範圍寬、可後處理，緻密乳房偵測較佳，並有利劑量最佳化與減少重照。這是原比較方向，但數位比較研究不一定逐項支持免 grid、快速 screen 或延長顯影的所有操作敘述。[^1]

## 待核對：唯一引用與歷史技術條件

唯一來源只有 AJR 2009 標題，缺作者、頁碼、DOI；需確認是否真的支持三種 screen-film 降劑量方法。Extended processing 對對比／latitude 的方向、脂肪乳房免 grid 條件與數位偵測率族群都尚未逐項核，不能作現代乳攝設備設定建議。

## 回顧

每個降劑量方法都要問它犧牲什麼：grid 對比、screen-film 解析度／雜訊、顯影特性；保住微小病灶可視性才有意義。[^1]

## 原有參考來源（原樣保留）

[^1]: Comparison of Digital Mammography and Screen-Film Mammography in Breast Cancer Screening. *AJR* 2009.

## 考題

```dataview
TABLE WITHOUT ID
  file.link AS 題目,
  answer AS 答案
FROM "vault/cards"
WHERE contains(concepts, [[mammography-dose-reduction-techniques]])
SORT file.name ASC
```
