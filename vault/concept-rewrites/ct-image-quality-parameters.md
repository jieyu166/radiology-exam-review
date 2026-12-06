---
source_concept: ct-image-quality-parameters
source_sha256: ad03f65187099db805a79191f3abca4e472d5a0b246206e72b0dd7b102f3c06e
publish: false
review_status: needs-physician-review
name: CT Image Quality — Low Contrast, Noise & Spatial Resolution
subspecialty:
  - Physics
  - CT
---

# CT Image Quality — Low Contrast, Noise & Spatial Resolution

原始概念：[[concepts/ct-image-quality-parameters]]

> [!warning] 教學改寫草稿・待醫師覆核
> 本次沿用原稿引用，未逐項重新查證。下方來源文字所載的既往查證日期屬原稿記錄，不代表本次重新讀過來源。只借用先建立問題、再逐步解釋的教學方法，不將醫學內容歸於李宏毅。

## 先問目標：要辨認細小邊緣，還是很淡的病灶？

空間解析度與低對比偵測不是同一件事。原題比較降低 mAs、骨核心、增加重組切厚與縮小 FOV，選擇增厚切片，是因它能降低雜訊、提高 SNR；代價是細節與部分容積效應，不代表切片越厚永遠越好。[^1][^2]

## 第一步：把各參數對雜訊及細節的方向放一起

| 調整 | 原稿效果 | 取捨 |
|---|---|---|
| 增加 mAs | 光子較多，SNR 上升 | 與劑量增加相連 |
| 增加重組切厚 | 雜訊下降，低對比目標較容易辨識 | z 方向細節與 partial volume 受影響 |
| 改銳利 bone kernel | 保留高頻細節、空間解析度較好 | 雜訊較大，低對比偵測可變差 |
| 縮小 FOV | 原稿指橫向取樣／細節改善 | 不等於低對比改善；FOV 類型待核對 |

病人體型越大，原稿列 SNR 越低；所以看參數時也要看衰減背景。降低 mAs 與提高低對比偵測存在雜訊取捨，不能只看劑量下降。[^1]

## 第二步：為什麼厚切片也可能把病灶平均掉？

原 Catphan 500 與人眼評分研究指出，次切片物件只占切片一部分時，其對比會因 z 軸 partial volume 降低；減薄可保留物件對比，卻增加雜訊／所需劑量。在研究的非重疊切片條件下，最佳厚度約物件寬度的 3/4。這個結果用來理解平衡，不是所有臨床病灶的固定重建規格。[^2]

## 回顧：原題 C 是四個選項中合適的方向

增加重組切厚可提高 SNR；降 mAs 與骨核心增加雜訊，縮小 FOV 主要回答細節問題。因此原題選 C。判讀時先決定目標大小與對比，再選厚度及核心，不能只把影像看起來「銳利」等同更容易找低對比病灶。[^1][^2]

## 待核對：FOV 名稱及「唯一」的適用範圍

原稿將 scan FOV 與提高像素取樣密度混寫，需分清 acquisition／reconstruction FOV、matrix 等固定條件；「增加切厚唯一提高低對比」只針對原題選項。低對比偵測也受物件大小及部分容積影響，原文「凡降雜訊就改善」不宜當無條件公式。[^1][^2]

## 原有考點（原樣保留）

原考點保留供比對；若與上方待核對區相關，仍待醫師與原始來源覆核。

> [!note] 考點：何種方式調整掃描參數可能「提高」CT影像之低對比度？
> **增加重組切片厚度（slice thickness）（C）**——較厚切片減少雜訊、提升SNR，改善低對比度偵測。降低mAs(A)增加雜訊、使用bone algorithm(B)增加雜訊、縮小FOV(D)僅改善橫軸空間解析度，皆不改善低對比度。[^1]

## 原有參考來源（原樣保留）

[^1]: Bushberg JT et al. *The Essential Physics of Medical Imaging*, Lippincott Williams & Wilkins, 2011, p.366（2018 交換考題詳解 p.254 引用；Tier 2 教科書）。CT SNR受mAs（增加提升SNR）、切片厚度（增厚提升SNR）、病人體型（增大降SNR）影響；增加切片厚度提升SNR、改善低對比度（代價空間解析度）；高解析度銳利核心增加雜訊；縮小FOV改善橫軸空間解析度而非低對比度。
[^2]: **Tier 1** Monnin P, Sfameni N, Gianoli A, Ding S. *Optimal slice thickness for object detection with longitudinal partial volume effects in computed tomography*. J Appl Clin Med Phys 2016;18(1):251-259（據 PubMed，DOI [10.1002/acm2.12005](https://doi.org/10.1002/acm2.12005)；PMC5689876；實際查證 accessed 2026-07-05）——以 Catphan 500 phantom 與人眼觀察者評分,量化**切片厚度於軸向解析度與雜訊/劑量間之取捨**對低對比度次切片物件可見度（CNR）之影響：z 軸 partial volume effect 使次切片物件對比度依其佔切片比例下降,減薄切片可改善但增雜訊/劑量;非重疊切片下最佳切厚約為物件寬度之 3/4。佐證「增厚切片降雜訊/提 SNR 以改善低對比度、代價為空間解析度與 partial volume」之核心取捨。原僅 Bushberg 教科書弱來源已由本次 J Appl Clin Med Phys DOI Tier 1 查核升級。

## 原有題目（原樣保留）

> [!question]- 以下列何種方式調整掃描參數可能提高電腦斷層掃描影像之低對比度 (low contrast)? (2018-113)
> **增加重組切片厚度 (slice thickness)（C）**——較厚切片減少雜訊、提升SNR，改善低對比度偵測。[^1]

## 考題

```dataview
list from #交換 where contains(concepts, "ct-image-quality-parameters")
```
