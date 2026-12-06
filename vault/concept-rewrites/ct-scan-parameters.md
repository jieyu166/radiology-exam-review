---
source_concept: ct-scan-parameters
source_sha256: bae801d1f9434497bb5a74e1564769603a2fa42ec3a316b4c62c070e374441d4
publish: false
review_status: needs-physician-review
name: CT Scan Parameters — Pitch, Speed, Motion Artifact
subspecialty:
  - RP
---

# CT Scan Parameters — Pitch, Speed, Motion Artifact

原始概念：[[concepts/ct-scan-parameters]]

> [!warning] 教學改寫草稿・待醫師覆核
> 本次沿用原稿引用，未逐項重新查證。下方來源文字所載的既往查證日期屬原稿記錄，不代表本次重新讀過來源。只借用先建立問題、再逐步解釋的教學方法，不將醫學內容歸於李宏毅。

## 先看掃描模式，再問哪些參數真的在運作

Pitch = 每轉一圈床台移動距離／beam collimation，適用 helical。Axial 在單次擷取時床台不連續前進，因此原 GE console 題的 pitch／table speed 不適用；detector coverage 與 rotation time 則兩種模式都需設定。[^1][^2]

## 第一步：運動模糊要縮短擷取時間，但仍有光子限制

心臟、呼吸與腸蠕動可造成模糊或重影。原稿用縮短 rotation time、提高 helical pitch 加快掃描；但若沒有其他補償，每圈可用光子或沿 z 軸取樣可能減少，雜訊、插值假影可能增加。薄層與血管檢查尤其要兼顧速度與品質。[^1][^2][^3]

## 第二步：把 mAs 與 kVp 的目的分開

| 參數 | 原稿優勢 | 原稿限制 |
|---|---|---|
| 降 mAs | 劑量近似隨 mAs 降低 | 光子較少，雜訊上升 |
| Tube current modulation | 依病人衰減調 mA，維持品質並減少不必要輸出 | 需配合病人體型與品質目標 |
| 降 kVp | 原稿列可降劑量、提高碘對比／CNR，利血管檢查 | 大體型可能穿透不足、雜訊上升 |
| Iterative reconstruction | 低劑量下抑制雜訊、補回部分品質 | 不代表消除所有速度與取樣限制 |

原回顧也將掃描長度納入劑量調整面向。參數彼此相連，不能只看一個箭頭就預測全部結果。[^3]

## 第三步：輸出指標不是個別器官劑量

CTDIvol 與 DLP 是機器輸出相關指標，非直接的病人器官劑量。SSDE 加入病人體徑校正，是更貼近個別體型的估計，原稿建議用於最佳化比較；仍應稱估計值而非精確器官實測。[^3]

## 待核對：哪些條件保持不變？

原稿寫提高 pitch 一定降劑量／增雜訊、縮短 rotation time 一定減少每圈光子、降 kVp 一定提高 CNR；這些方向需註明 mA、effective mAs、自動曝光與重建條件。Axial 的「speed 不需調」是該 console 的床台速度語境，不能解讀成 rotation time 不用設定。[^1][^2][^3]

## 原有參考來源（原樣保留）

[^1]: 2019 交換考詳解；GE Lightspeed VCT 操作介面。
[^2]: 2019 交換考詳解；GE Lightspeed CT console。
[^3]: **Tier 1** Litmanovich DE, Tack DM, Shahrzad M, Bankier AA. *Dose reduction in cardiothoracic CT: review of currently available methods.* RadioGraphics 2014;34(6):1469-1489（據 PubMed，DOI [10.1148/rg.346140084](https://doi.org/10.1148/rg.346140084)；實際查證 accessed 2026-07-04）——系統整理影響 CT 劑量與影像品質的掃描參數：管電流調變、管電壓、pitch、旋轉時間、掃描長度、迭代重建與雜訊抑制，並說明 CTDIvol/DLP 為輸出量、SSDE 較能反映個別病人劑量；提供在維持影像品質下降劑量的實務取捨。原「官方詳解/GE console」弱來源已由本次 DOI Tier 1 查核升級。

## 考題

```dataview
list from #交換 where contains(concepts, "ct-scan-parameters")
```
