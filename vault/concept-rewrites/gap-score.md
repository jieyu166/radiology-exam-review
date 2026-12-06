---
source_concept: "[[concepts/gap-score]]"
source_sha256: 33b41dae241abc732b79c9eb6b5aa33a8d1432631bc298858ac9da50fd84ad8c
name: GAP Score (IPF/ILD Prognosis)
subspecialty:
  - CH
publish: false
review_status: needs-physician-review
---

# GAP Score (IPF/ILD Prognosis)

原始筆記：[[concepts/gap-score]]

> [!info] 教學式改寫草稿・待醫師覆核
> 本文沿用原稿引用與考題，未逐項重新查證；下列來源中的既有「accessed／實際查證」日期屬原稿紀錄，不代表本輪已開啟。此次僅重整與忠實改寫，不新增醫學來源。

## GAP是預後工具，不是IPF的影像診斷

這篇先拆解三個字母，再讀分期代表的風險，最後理解CT-GAP的補充角色。原GAP是簡便半定量點數工具，可門診分層與比較研究族群；它不證明病人有IPF。[^1]

## 第一步：三個字母其實含四個變數

G為Gender，原男性風險較高；A為Age，原年齡增加風險較高；P為Physiology，包含FVC%與DLCO%兩項肺功能，不是只有其中一項。原稿沒有完整換算點數表，因此此處不自行補計算規則。[^1]

## 第二步：Stage是族群風險分層

原stage I／II／III的一年死亡率約6%／16%／39%，兩年與三年亦依stage遞增。原derivation／validation c-index約68–71，原數字量尺未清楚說明；這些是模型表現與族群預測，不是個人必然結果。[^1]

## 第三步：DLCO取得困難時，再看CT-GAP的確切定義

原DLCO可因病人無法配合缺值，CT-GAP加入CT纖維化分級，原稱替代肺功能、於DLCO不可得或stage3後稍佳。但原來源2沒有具體文章與替代方式，不能把CT範圍自行換成DLCO分數。[^2]

原可與[[concepts/pulmonary-fibrosis-signs|traction bronchiectasis]]及纖維化範圍變化併用。回顧：GAP回答預後分層，影像回答結構與變化；先確認模型適用疾病與版本，再使用其數字。[^1][^2]

## 待核對區

- 原「缺一不完整」、CT-GAP替代肺功能及stage3後較佳均缺精確模型條款；原GAP為IPF模型，直接泛用所有ILD需驗證。原c-index68–71應核對量尺，不自行改數字。

## 原稿考點（保留原文）

> [!note] 考點
> **GAP＝Gender＋Age＋Physiology(FVC、DLCO)**,分 stage I–III 預測死亡率;CT-GAP 加 CT 纖維化評分。[^1]

### 參考來源
[^1]: Ley B et al. *A Multidimensional Index and Staging System for Idiopathic Pulmonary Fibrosis*（GAP model）. Ann Intern Med 2012;156(10):684-691（據 PubMed，DOI [10.7326/0003-4819-156-10-201205150-00004](https://doi.org/10.7326/0003-4819-156-10-201205150-00004)；PMID 22586007；實際查證 accessed 2026-07-05）：GAP＝Gender、Age、2 lung physiology variables（FVC、DLCO）;GAP index 為簡易點數評分，分 stage I/II/III，**1 年死亡率分別約 6%、16%、39%**；derivation/validation c-index 約 68–71。（**provenance**：本概念整合自演講筆記《Imaging for ILD》吳銘庭 2021-01-23。）
[^2]: CT-GAP 文獻（以 CT 纖維化分級納入 GAP）：於 DLCO 缺值或進展期預測稍佳;半定量預後工具。

## 考題
```dataview
list from #交換 where contains(concepts, "gap-score")
```
