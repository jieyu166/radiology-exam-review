---
source_concept: pet-prostate-cancer
source_sha256: c510f01a9ef9bf45b8d9282ac7940a6e8291551c624e95606d8427e0c38af155
publish: false
review_status: needs-physician-review
name: PET Imaging in Prostate Cancer
subspecialty:
  - ABD
---

# PET Imaging in Prostate Cancer

原始概念：[[concepts/pet-prostate-cancer]]

> [!warning] 教學改寫草稿・待醫師覆核
> 本次沿用原稿引用，未逐項重新查證。下方來源文字所載的既往查證日期屬原稿記錄，不代表本次重新讀過來源。只借用先建立問題、再逐步解釋的教學方法，不將醫學內容歸於李宏毅。

## 先問臨床情境，再選擇示蹤劑的解讀方式

這篇先說 FDG 為何對多數原發攝護腺癌受限，再讀 choline 的 PSA 依赖，最後整理 PSMA 的復發分布。不同示蹤劑的角色與疾病階段有關，不能用「哪一種最好」取代臨床問題。[^1][^2]

## FDG 的限制不等於完全沒有用途

原稿多數攝護腺癌葡萄糖代謝較低，加上尿路／膀胱活性可遮蓋攝護腺床，使原發與早期復發偵測受限。但轉移性去勢抗性疾病中，FDG 對骨骼病灶治療反應及預後仍有角色。原題 2018-432 正是把這兩句同時視為正確，而非彼此否定。[^1]

## Choline 的偵測能力要連 PSA 一起讀

原文 11C／18F-choline 對高風險分期與生化復發有敏感且特異的偵測表現，但陽性率隨 PSA 變化；根除性治療後 PSA <1.0–1.5 ng/mL 仍有低偵測率的缺口。多參數 MRI 與 choline 改善局部及遠端復發偵測，仍不代表所有低 PSA 都能定位。[^1]

## PSMA：先看典型位置，再防非專一攝取

原稿 PSMA 是攝護腺癌高表現膜醣蛋白，PET 可找傳統 CT／骨掃描未顯示的小病灶；骨盆淋巴結與骨轉移是典型分布，也要熟悉不典型復發位置。局部床、骨盆節點與遠端復發的區別，可影響救援放療範圍或全身治療討論。[^2]

你可能會想，只要亮就是轉移。原稿提醒唾液腺、腎、脾、腸道、尿路有生理活性，良性病灶也可攝取，需對照解剖、PSA 動力學與必要病理。PSMA 表現並非攝護腺癌專一。原文亦稱低 PSA 區間 PSMA 較敏感，但具體比較條件仍待核對。[^2]

## 待核對：版本、復發定義與來源缺漏

原稿來源1仍為 RadioGraphics 2017;37:0000-0000，需補題名卷頁；「高 PSA 病人於低 PSA 值」文字範圍不清。生化復發不能只以任何 PSA 上升概括，須依治療方式與定義；「PSMA 現行主力」引用 2019 文章未等於本次更新。PSMA/choline 生理攝取並列、低 PSA 效能及是否直接改變治療，需依示蹤劑與研究分別核對。

## 回顧

先分原發、復發與去勢抗性情境，再結合 PSA 和示蹤劑特性。看到攝取位置後，還要確認它是否符合病程與解剖，才有足夠資訊討論下一步。

## 原有參考來源（原樣保留）

[^1]: 2019 交換考詳解；Radiographics. 2017;37:0000-0000（2018 交換考題詳解 p.346 亦引用同篇）。
[^2]: 據 PubMed — Barbosa FG, Queiroz MA, Nunes RF, et al. *Revisiting Prostate Cancer Recurrence with PSMA PET: Atlas of Typical and Atypical Patterns of Spread*. **RadioGraphics** 2019;39(1):186–212. DOI:10.1148/rg.2019180079（PubMed 30620699，accessed 2026-07-05；Tier 1 期刊）。PSMA 為攝護腺癌高表現膜醣蛋白，PSMA PET 偵測小病灶能力優於傳統 CT/骨掃描;復發擴散以骨盆淋巴結與骨轉移等典型型態最常見，讀片者亦須辨識不典型復發部位。

## 原有題目（原樣保留）

> [!question]- About PET imaging in prostate cancer, which one is correct? (2018-432)
> **All of the above（D）**——FDG因多數攝護腺腫瘤葡萄糖代謝低而受限(A對)、FDG於轉移性去勢抗性攝護腺癌骨骼病灶反應評估與預後仍有角色(B對)、11C/18F-choline對高風險分期與生化復發敏感且特異(C對),三者皆正確。[^1]

## 考題

```dataview
list from #交換 where contains(concepts, "pet-prostate-cancer")
```
