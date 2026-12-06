---
source_concept: adrenal-incidentaloma-washout
source_sha256: cb51b803b1af4dc8c868b5163b216fba4626f15486c12c39c642c90944aa663d
publish: false
review_status: needs-physician-review
---

原筆記：[[concepts/adrenal-incidentaloma-washout]]

> [!warning] 教學式改寫草稿・待醫師覆核
> 原文引用與考題保留；本輪重新查證範圍另列於文末。未逐項重新核實的原主張不可視為已驗證。

# 腎上腺 washout：先看公式需要哪些影像

這篇先解決原稿內部的矛盾：開頭寫「unenhanced＋15 分鐘兩個時間點即可」，但 **APW 的分子與分母都需要強化期數值**。因此依同稿公式，不能只有非增強與延遲就計算 APW。閱讀路線是先認輸入值，再看時間與門檻，最後看假陽性。[^1][^4]

## APW 與 RPW 差別在需要什麼資料

| 方法 | 原稿公式 | 需要的影像 | 原稿門檻 |
| --- | --- | --- | --- |
| APW | (portal − delayed) / (portal − unenhanced) ×100% | 非增強、強化與延遲，共三時相 | ≥60% |
| RPW | (portal − delayed) / portal ×100% | 強化與延遲，沒有非增強亦可算 | ≥40% |

原 Summary 設計為 noncontrast→60–90 秒門脈期→15 分鐘延遲；後文寫門脈期 60–70 秒。兩者原樣保留其範圍，不額外指定新 protocol。原[^1] 的「非增強＋延遲」不完整說法在此明列，原腳註仍保留供查原題。[^1][^2][^4]

## 不是每顆病灶都先做 washout

原稿先測非增強密度：在適當實質 ROI、避開鈣化／壞死／出血，≤10 HU 支持 lipid-rich adenoma；>10 HU 的未定性病灶再討論其他方法。原文另限定 10–43 HU 區間，這個上限及「特異度近 100%、無需再注射」的適用條件仍待逐項核對。影像定性不等於已完成荷爾蒙評估。[^1][^2]

## 時間點要與使用的門檻一致

原稿考點是 15 分鐘而非 5 分鐘；但 2021-305 原題又承認部分中心使用 10 分鐘。原文還稱 5 或 10 分鐘會系統性低估、造成誤判。這些說法不能合併成「只有一種時間協定存在」；需核對各 protocol 的驗證條件與門檻，原題答案照原樣保留。[^1][^2][^3][^4]

## 達標後，仍要問是不是模仿者

原稿列 pheochromocytoma、ACC 與 hypervascular metastasis 可有高 washout；所以百分比達標不等於排除惡性或 pheo。>4 cm、不規則邊緣、異質或間隔增大，是原文要求再評估的線索。[^2][^3][^5]

原比較研究的 45 顆腫塊中，CT washout 敏感度 95%、CSI MRI 81%，兩者特異度 100%；它支持的是該研究族群的比較，不能單憑這組數據斷言 CT 在所有未定性偶發瘤永遠優先。研究全文與病例選擇未於本輪核實。[^2]

## 偶然發現之後，功能和惡性風險要分開問

原稿列腹部 CT 偶發瘤盛行率約 3–7%、隨年齡增加，多為非功能良性。評估方向包括 cortisol、aldosterone、pheo 相關功能，以及原發／轉移惡性。影像 <4 cm、富脂、低 HU 傾向良性；大或未定性病灶需再評估，但原文也提醒處置不能只看大小。[^2]

「小而良性者通常影像加生化追蹤」「功能性或疑惡性考慮切除」是原管理主張，本輪未以新版指引核對。原[^2] 是 2016 年影像比較研究，不足直接當作現行完整管理規範。更完整原腺瘤筆記見 [[concepts/adrenal-adenoma]]。

## 讀完的自我檢查

算 APW 前確認三個數值都有；算 RPW 前確認有強化與延遲；讀出門檻後，再看時間、病灶均質性與臨床背景。原稿錯漏沒有被刪掉，已集中標示：兩時相說法、時間協定差異、10–43 HU、研究效能與處置來源。

本輪新增來源：無。原腳註、考題與歷史查證紀錄完整保留。


### 原筆記參考來源（原樣保留）

[^1]: 2019 交換考詳解；Dahnert Radiology Review Manual 7th ed.：adrenal washout protocol 標準為 unenhanced + 15-min delayed，absolute washout ≥60%、relative washout ≥40% 提示 adenoma。
[^2]: **Tier 1** Warda MHA, Shehata SM, Zaiton F. *Chemical-shift MRI versus washout CT for characterizing adrenal incidentalomas*. Clin Imaging 2016;40(4):780-7（據 PubMed，DOI [10.1016/j.clinimag.2016.02.006](https://doi.org/10.1016/j.clinimag.2016.02.006)；實際查證 accessed 2026-07-04）——直接比較 washout CT 與 chemical-shift MRI 特徵化 adrenal adenoma，佐證 washout CT 敏感度（95%）高於 MRI（81%）、特異度皆 100%，且 lipid-rich adenoma 於 unenhanced 低 HU 即可診斷、lipid-poor 者靠 washout 判定的考點。原「官方/Dahnert」弱來源已由本次 DOI Tier 1 查核升級。
[^3]: **Tier 1** Nandra G, Duxbury O, Patel P, et al. *Technical and Interpretive Pitfalls in Adrenal Imaging.* RadioGraphics 2020;40(4):1041-1060（DOI [10.1148/rg.2020190080](https://doi.org/10.1148/rg.2020190080)，PMID 32609593；摘要 accessed 2026-07-12）——延遲相取錯時間會系統性影響 washout；washout 高不等於良性（pheo、ACC、hypervascular metastasis 可偽陽）。
[^4]: **Tier 1** *Adrenal Imaging with MDCT: Evidence-based Protocol Optimization.* RadioGraphics 2009（DOI [10.1148/rg.295095026](https://doi.org/10.1148/rg.295095026)；snippet accessed 2026-07-12）——三時相（non-enhanced → 60–90 秒 portal venous → 15 分鐘延遲）；APW ≥60%／RPW ≥40%。
[^5]: **Radiopaedia（snippet/403）** *Adrenal washout*. Radiopaedia.org, rID 34779, DOI 10.53347/rID-34779（搜尋摘要 accessed 2026-07-12）。


## 題目
> [!question]- Which one of the following is false regarding the adrenal dynamic CT exam? (2021-305)
> **A**——標準腎上腺 dynamic CT 為非顯影＋強化期（約 60–90 秒）＋15 分鐘延遲，而非「30 分鐘延遲」。B 部分中心採 10 分鐘延遲但可能降低敏感度、C dynamic 期用於計算 washout 評估腺瘤、D 線上有 washout 計算器皆正確。

## 考題
```dataview
list from #交換 where contains(concepts, "adrenal-incidentaloma-washout")
```
