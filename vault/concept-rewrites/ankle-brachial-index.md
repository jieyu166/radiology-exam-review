---
source_concept: ankle-brachial-index
source_sha256: 94709996b08624cb405c4af0df318a7d3a7bb27dc9b15c90496f20765cc6c851
publish: false
review_status: needs-physician-review
---

原筆記：[[concepts/ankle-brachial-index]]

> [!warning] 教學式改寫草稿・待醫師覆核
> 原文引用與考題保留；本輪重新查證範圍另列於文末。未逐項重新核實的原主張不可視為已驗證。

# ABI：先算對比值，再判斷血管是否可壓縮

ABI是踝部與肱動脈收縮壓的比值。原題最重要的分母是**左右肱動脈壓較高者**，不是兩側相加。先確認量測，再讀門檻，最後辨認鈣化造成的假性高值。[^1][^2]

## 量測問題與公式分開讀

原稿方法是平躺休息後，以壓脈帶與Doppler量雙側肱動脈、踝部足背及後脛動脈收縮壓；每肢分母都取較高的肱動脈壓。原式分子僅寫ankle SBP，未說明兩條踝動脈如何選取；本輪不自行補出未核對的完整protocol，先把這項列為需回AHA原聲明的缺口。[^2]

## 同稿有兩套邊界，不能混合

| 類別 | 原考題簡表[^1] | 原AHA 2012整理[^2] |
| --- | --- | --- |
| PAD／異常 | <0.9 | ≤0.90 |
| 臨界 | 未列 | 0.91–0.99 |
| 正常 | 1.0–1.3 | 1.00–1.40 |
| 不可壓縮提示 | >1.3 | >1.40或不能壓迫 |

本篇以較完整的原AHA整理呈現判讀脈絡，仍保留舊表供比較；數字未在本輪重新核讀聲明或最新指引，不把兩套界值混成一張「已更新」表。

## 高值不必然代表血流很好

原稿糖尿病與CKD的中膜鈣化／Mönckeberg、血管僵硬可能使壓脈帶難以壓縮，ABI假性正常或升高而低估PAD。此時原文改以TBI評估；本篇未新增趾壓／TBI門檻。[^2]

原稿稱≤0.90對血管攝影狹窄有高特異性，但ABI本質是生理量測，並不直接標出狹窄位置。後續可按臨床問題用Doppler、CTA或MRA定位，並結合病史及波形。[^2]

## 把ABI放回臨床，而非只讀成正常／異常

原稿列ABI為常用、非侵入且低成本的一線工具；低ABI除下肢缺血，也與全身粥狀硬化及心血管事件風險相關。風險背景包含年齡、吸菸、糖尿病、高血壓與高血脂；早期可無症狀，典型有間歇性跛行，嚴重者靜止痛或組織缺損。[^2]

危險因子控制、運動、抗血小板與嚴重缺血時重建，是原文治療摘要，未於本輪依最新PAD指引核對適用病人，不據此直接選藥或決定介入。[^2]

## 回顧與覆核重點

先看分母有沒有取較高肱動脈壓，再確認使用哪套門檻；血管不可壓縮時，不將高ABI當成排除PAD。分子量測選擇、0.90與1.3／1.4差異、現行治療是待核對重點。原Dataview與引用完整保留；新增來源：無。


### 原筆記參考來源（原樣保留）

[^1]: 2019 交換考詳解。
[^2]: **Tier 1** Aboyans V, Criqui MH, Abraham P, et al. *Measurement and interpretation of the ankle-brachial index: a scientific statement from the American Heart Association*. Circulation 2012;126(24):2890-909（據 PubMed，DOI [10.1161/CIR.0b013e318276fbcb](https://doi.org/10.1161/CIR.0b013e318276fbcb)；Practice Guideline, Review；實際查證 accessed 2026-07-04）——AHA 官方聲明明訂 ABI 量測法(分母取較高肱動脈壓)與判讀分界(≤0.90=PAD、>1.40=不可壓縮鈣化)，直接佐證本卡考點。原「官方詳解」弱來源已由本次 DOI Tier 1 查核升級。


> [!question]- 相關考題
> ```dataview
> TABLE WITHOUT ID file.link AS "概念卡", concepts AS "概念"
> FROM "vault/cards"
> WHERE contains(concepts, "ankle-brachial-index")
> ```
