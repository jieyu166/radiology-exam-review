---
source_concept: breast-mri-focus-characterization
source_sha256: fb759356cee13b6c9a81cc59c6663e52907a6867bf7d163665734a2f33ebdddd
publish: false
review_status: needs-physician-review
---

原筆記：[[concepts/breast-mri-focus-characterization]]

> [!warning] 教學式改寫草稿・待醫師覆核
> 原文引用與考題保留；本輪重新查證範圍另列於文末。未逐項重新核實的原主張不可視為已驗證。

# Breast MRI：先確認是 focus，再判斷風險

讀這篇時先回答兩個問題：這個亮點是否小到無法描述形態？若是，哪些線索能改變它的疑慮程度？依序看 **T2 訊號、強化曲線、前次比較與檢查背景**，比記住單一良性徵象更容易掌握原稿的重點。[^1]

## 先釐清名稱：小，不等於已經定性

原稿以孤立、圓或卵圓、約 ≤4–5 mm 的點狀強化說明 focus；其關鍵是「太小，無法再依形態或內部特徵分類」。原腳註寫 ≤4 mm，正文寫 ≤4–5 mm，尺寸用語差異待核對。原稿也指出 focus 的惡性率低於 mass 或 NME，但這只是群體比較，不能直接判定眼前亮點良性。[^1]

若已能辨認邊緣、內部結構，原稿要求重新考慮 mass 分類；應先確認它確實符合該分類，不能只因看得到細節便自動改名。[^1]

## 四個問題，串起原稿的風險線索

| 判讀問題 | 原稿偏良性線索 | 原稿需要提高警覺的情境 |
|---|---|---|
| T2 是什麼訊號？ | T2 高訊號 | 高訊號也有 mucinous／colloid carcinoma 例外 |
| 後段怎麼強化？ | Persistent／Type I | Washout；停經後新現 solitary focus 若呈 plateau 也需注意 |
| 與前次相比？ | 穩定不變 | 新出現或增大 |
| 為什麼做這次檢查？ | 停經前是原稿列出的背景線索 | 停經後新出現；已知乳癌同側，尤其同象限 |

這些線索來自原稿同一來源，應合併理解，不能將其中一格當作充分條件。原稿把穩定性列為強力良性指標，但未在本篇交代足夠追蹤時間。[^1]

## 三個容易把意思讀反的地方

1. **T2 高訊號不等於良性。** 原稿列囊腫、淋巴結、脂肪壞死作為偏良性 T2 高訊號的例子，也列黏液／膠樣癌為惡性例外；這些是訊號的比較，不能因此把每個高訊號 focus 命名成上述病灶。[^1]
2. **超音波找不到，不等於沒有風險。** 無 US correlate 不能可靠地支持良性。[^1]
3. **No fatty hilum 不是這題的良性指標。** Fatty hilum 描述淋巴結結構。本篇原題問「何者不使 focus 更可能良性」，答案為 B；這不等於已證明「沒有脂肪門的 focus 必為惡性」。[^1]

## 數字應放回原來的情境

原稿把 washout、停經後新現、已知癌同側／同象限等可疑情境連到 BI-RADS 4，並記載 20–53% 惡性率；另把 baseline 或對側 solitary focus 的 BI-RADS 3 情境記為約 1–2%。這些範圍保留作來源待核對資料，**不是只要符合其中一項，就一律套用相同分級與機率**。[^1]

> [!warning] 原稿間的矛盾待醫師核對
> [[concepts/breast-mri-kinetics]] 將「無脂肪門」列為 focus 惡性線索，本篇則指出它不是 focus 的良性判斷依據。兩者不能靠本次文字改寫自動調和；應回到原章節確認是否把淋巴結與未定性 focus 混用。此處保留疑義，不新增惡性判準。

## 回看判讀順序

先確認是否真的是無法定性的 focus，再依四軸比較；最後檢查有沒有把「偏良性」讀成「排除癌」，或把群體機率套成單一徵象的機率。

### 本輪查證範圍

本篇只重組原稿與其既有引用，沒有新增醫學來源；2019 年 STATdx 內容、尺寸界線、分級適用條件及上述跨篇矛盾尚未在本輪重新逐項查證。


### 原筆記參考來源（原樣保留）

[^1]: *Focus (MR)* (Dx). STATdx, updated 04/25/19. Elsevier——focus＝**≤4 mm 孤立圓/卵圓點狀強化、太小無法定性、惡性率低於 mass/NME**；偏良性特徵組合＝**persistent kinetics、T2 hyperintensity、premenopausal、stability**；警訊（washout、停經後新現 solitary、與已知癌同側/同象限）→ BI-RADS 4（20-53% 惡性）；baseline/對側 solitary focus BI-RADS 3 約 1-2% 惡性；**無 US correlate 不可靠代表良性**。原「官方 2020 詳解／ACR BI-RADS Atlas 2013 p33」弱來源已由此一手來源查核佐證。


## 題目
> [!question]- On breast MRI, a focus is a dot of enhancement which is too small to be otherwise characterized. Which one of the following features does not make a focus more likely to be benign? (2020-388)
> **無脂肪門（No fatty hilum，B）**——fatty hilum 為淋巴結相關描述，非 focus 良性判斷依據。T2 高訊號、持續型動力學、與前次比穩定皆為 focus 偏良性特徵。[^1]

## 考題
```dataview
list from #交換 where contains(concepts, "breast-mri-focus-characterization")
```
