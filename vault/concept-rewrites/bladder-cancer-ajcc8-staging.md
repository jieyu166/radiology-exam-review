---
source_concept: bladder-cancer-ajcc8-staging
source_sha256: a3515fc1152fecee99bde4e9fd18831103662bffb289bf402bfeacb0386f4741
publish: false
review_status: needs-physician-review
---

原筆記：[[concepts/bladder-cancer-ajcc8-staging]]

> [!warning] 教學式改寫草稿・待醫師覆核
> 原文引用與考題保留；本輪重新查證範圍另列於文末。未逐項重新核實的原主張不可視為已驗證。

# 膀胱癌T分期：先跨肌層，再看穿壁後侵犯哪裡

先問 **是否侵犯muscularis propria（逼尿肌）**，這是原稿NMIBC與MIBC的分界。接著問是否超出膀胱、侵犯什麼構造；不要將「有攝護腺病灶」直接當成同一種T4a路徑。[^1]

## 由內往外建立分期位置

| 原AJCC8整理 | 侵犯深度 |
| --- | --- |
| Ta／Tis | 非侵襲性病灶 |
| T1 | 固有層；原文稱黏膜下固有層 |
| T2a／T2b | 逼尿肌內半／外半 |
| T3a／T3b | 膀胱周圍脂肪，顯微／肉眼可見 |
| T4a | 膀胱外直接蔓延至攝護腺基質、儲精囊、子宮或陰道 |
| T4b | 骨盆壁或腹壁 |

此為原分期摘要，不是每個病理子分期都可單靠MRI分清；T3a的顯微條件尤其不能省略。[^1][^2]

## T4a題目為什麼強調directly？

2022-412已指定extravesical tumor直接進入prostatic stroma，因此原答案T4a。若走的是尿道內途徑，原稿提醒依尿道／攝護腺尿道分期規則處理；**路徑不同，不能只看目的地相同就套同一答案**。[^1][^2]

MRI上原稿找連續腫瘤訊號穿越膀胱壁進入攝護腺基質／儲精囊、正常界面消失；界面改變本身的特異性及術後影響未在本輪重查，不將單一界面不清當充分證據。[^1]

## VI-RADS回答肌層侵犯機率

原稿VI-RADS為5分，結合mpMRI；品質良好時DWI主導、DCE輔助。T2WI低訊號肌層帶不中斷、見stalk或內層增厚，原整理指向較低肌層侵犯可能。這裡重點是 **可能性評估**，並非影像替代病理的宣告。完整序列整合規則未在原稿展開，本篇不補造。[^1]

## 將影像角色與原治療敘述分開

原稿尿路上皮癌約占90%；侵犯深度影響治療與預後，局部MIBC常列新輔助化療後根治膀胱切除。這是原概括，未更新當前所有保膀胱或全身治療選擇。[^1]

原文又稱初次TURBT約半數有殘存／低估風險、MRI可「克服」取樣不足，並稱T4a／b決定可切除性。這些原主張保留待核對：殘存與understaging分母不一定相同，影像輔助不能改寫成保證解決取樣問題，可切除性也不宜只剩單一T字母。[^1]

新增來源：無。原AJCC8與VI-RADS來源沿用；原題與腳註原樣保留，正文先分深度、路徑與影像機率。


### 原筆記參考來源（原樣保留）

[^1]: **Tier 1** 據 PubMed，Fávero Prietto Dos Santos J, Ghezzi CLA, Pedrollo IM, et al. *Practical Guide to VI-RADS: MRI Protocols, Lesion Characterization, and Pitfalls*. RadioGraphics 2024;44(3):e230149. [DOI](https://doi.org/10.1148/rg.230149)（實際查證 accessed 2026-07-06）：膀胱癌以逼尿肌（muscularis propria）侵犯與否區分 NMIBC 與 MIBC；VI-RADS 以 5 分制評估肌肉侵犯，DWI 為主導、DCE 為輔；肌層低訊號未中斷、見蒂或內層增厚提示低度肌肉侵犯。文中並回顧 T 分期架構。
[^2]: *Bladder cancer (staging)*. Radiopaedia.org（實際查證 accessed 2026-07-06）：膀胱癌 TNM 中 T4a 為腫瘤侵犯攝護腺基質、儲精囊、子宮或陰道（經膀胱外直接蔓延）；T4b 為侵犯骨盆壁或腹壁。


## 題目
> [!question]- In urinary bladder staging system (AJCC 8th ed.), if an extravesical tumor invades directly into prostatic stroma, what is the T stage? (2022-412)
> **D. T4a（關鍵）**——AJCC 8th 中，腫瘤經膀胱外直接蔓延侵入攝護腺基質（或儲精囊、子宮、陰道）＝T4a；侵犯骨盆壁／腹壁才是 T4b。[^1][^2] → [[bladder-cancer-ajcc8-staging]]

## 考題
```dataview
list from #交換 where contains(concepts, "bladder-cancer-ajcc8-staging")
```
