---
source_concept: breast-bpe
source_sha256: c3cce0dd494c90fcfe2f843452b506b2e6f783bb4e45e1854b851830c61e4914
publish: false
review_status: needs-physician-review
---

原筆記：[[concepts/breast-bpe]]

> [!warning] 教學式改寫草稿・待醫師覆核
> 原文引用與考題保留；本輪重新查證範圍另列於文末。未逐項重新核實的原主張不可視為已驗證。

# BPE：看正常背景強化，不是把背景當病灶

Background parenchymal enhancement是乳房MRI正常纖維腺體注射顯影劑後的強化。原稿以血流與荷爾蒙活性解釋其變化；它與「有多少纖維腺體／乳房密度」是不同概念，報告應分開描述。[^1]

## 先描述程度，再連結荷爾蒙背景

原四級 **minimal／mild／moderate／marked**。原文另稱依強化實質占纖維腺體體積比例判定，但又說屬定性評估、有觀察者差異；具體Atlas定義未在本輪核對，不自行補百分比切點。[^1]

原影響因子：停經前可能隨月經波動，停經後通常較低；HRT可能升高，tamoxifen等抗荷爾蒙治療可能降低。這是原來源整理，未用單個BPE分數反推出荷爾蒙濃度。[^1]

## 背景與局部異常要分開辨認

原marked BPE可能遮蔽小強化病灶、增加偽陽性；原文以對稱瀰漫逐步強化對比惡性局部快進快出。**這種二分是原教學概括，不是全部BPE與癌必然不同的動力曲線規則**。停經後仍明顯強化或用荷爾蒙者，需連背景狀態評估。[^1]

原偏高BPE與乳癌風險有流行病學相關，作背景風險參考；相關性並不等同當下已診斷癌或已證實因果。[^1]

## 排程：原Day7–20不能直接稱「第二週」

原稿多次說Day7–20為最低／最佳，又括號第二週。兩段時間並非同義，且「安排某段週期必定降低BPE並改善偵測」需要研究條件。

本輪實讀Dontchos研究摘要：高風險停經前女性244人、320次篩檢MRI、9癌，依週期phase或week比較，BPE及檢查表現未見顯著差異。作者認為指定週期無法可靠保證較低BPE或更好表現。**這不是證明荷爾蒙完全無影響，而是限制原文無條件最佳時機說法**；不能從篩檢研究自行推導所有診斷性MRI排程。[^rw1]

原Day7–20與第二週建議完整保留於上方疑義段。原2018回顧書目仍待直接核對，未在本輪冒稱讀過。原Dataview原樣保留。

### 本輪新增查證範圍

[^rw1]: Dontchos BN, et al. Influence of Menstrual Cycle Timing on Screening Breast MRI Background Parenchymal Enhancement and Diagnostic Performance in Premenopausal Women. J Breast Imaging. 2019;1:205–211. DOI:10.1093/jbi/wbz022. [PubMed PMID31538142](https://pubmed.ncbi.nlm.nih.gov/31538142/)，2026-09-09實讀摘要；僅補高風險停經前篩檢研究的排程限制，未更新全面MRI排程指引。


### 原筆記參考來源（原樣保留）

[^1]: RadioGraphics 2018;38:983-996；Hormonal Effects on Breast Density and BPE.


## 考題
> [!question]- 相關考題
> ```dataview
> TABLE WITHOUT ID file.link AS "概念卡", concepts AS "概念"
> FROM "concepts"
> WHERE contains(concepts, "breast-bpe")
> ```
