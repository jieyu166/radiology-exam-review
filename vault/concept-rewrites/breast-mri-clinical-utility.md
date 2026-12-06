---
source_concept: breast-mri-clinical-utility
source_sha256: 794162496e6bd16ca2d5154a8b96b0b48d6f06653fd809ae57055a5b15f9bd5b
publish: false
review_status: needs-physician-review
---

原筆記：[[concepts/breast-mri-clinical-utility]]

> [!warning] 教學式改寫草稿・待醫師覆核
> 原文引用與考題保留；本輪重新查證範圍另列於文末。未逐項重新核實的原主張不可視為已驗證。

# 問題釐清MRI：先說清楚它要解決哪一種不確定

MRI陰性是否有用，要看原問題。**單投影持續的非鈣化發現，與可疑鈣化，不應套同一個陰性結果解讀**。這是原2016來源／2018考題的核心。[^1]

## 單投影持續所見：MRI可作輔助

原情境是加照後仍在單一投影持續、US沒有對應的發現；MRI可進一步評估。若陽性，提高懷疑並考慮組織診斷；若陰性／良性，原文稱可支持該不明確發現不具臨床顯著性的可能。**「支持可能」不是保證所有其他檢查不必做**。[^1]

## 鈣化：陰性MRI不應自行推翻既有處置

原文對可能良性／不確定鈣化稱MRI「無幫助」，理由是相關惡性的陰性預測值不足。較精確的教學範圍是：**不能只因MRI陰性，就取消原本應依乳攝評估的追蹤或取樣**。不能把這段延伸成MRI對任何伴鈣化癌症的所有用途都無價值。[^1]

原下半部以DCIS可能不強化／不明顯解釋此限制，但沒有另列專屬來源；本篇保留原機轉說明為待核對，不新增敏感度或NPV數字。也不能將原「mass／NME的NPV較高」當無條件排除癌的普遍法則。

## 回顧時先問三件事

原問題是什麼影像發現？MRI能否回應該問題？陰性結果是否足以改變原計畫？原題的錯誤敘述是把MRI對鈣化處置寫成有幫助，原參考與Dataview照錄。

新增來源：無。原正／陰性解讀、單投影US無對應情境與鈣化例外完整保留；未聲稱這份2016教學涵蓋當前所有problem-solving MRI證據。


### 原筆記參考來源（原樣保留）

[^1]: *Breast MR Imaging for Equivocal Mammographic Findings: Help or Hindrance?* RadioGraphics 2016;36:page 944（2018 交換考題詳解 p.63 引用；Tier 1）。乳房 MRI 對可能良性/無法確定鈣化之處置無幫助（陰性預測值不足）；對單一投照角度持續可見發現（尤其無 US 對應）可作輔助評估；MRI 陽性應提高臨床懷疑，陰性/良性強化不明確發現非顯著之可能性（但鈣化情境例外）。


## 考題
```dataview
list from #交換 where contains(concepts, "breast-mri-clinical-utility")
```
