---
source_concept: ceus-liver-nodule-patterns
source_sha256: ecea0b4142bf7f00f0f54cad7ffdea031cb0e7278a4bf54dbf010cbba247f6ee
publish: false
review_status: needs-physician-review
---

原筆記：[[concepts/ceus-liver-nodule-patterns]]

> [!warning] 教學式改寫草稿・待醫師覆核
> 原文引用與考題保留；本輪重新查證範圍另列於文末。未逐項重新核實的原主張不可視為已驗證。

# CEUS 肝結節：分開看 washout「何時開始」與「有多明顯」

原稿的主要情境是肝硬化／高風險病人的局部結節。先看動脈期強化方式，再追蹤相對背景肝臟是否洗出，最後結合時機、程度與病人條件；相關診斷見 [[concepts/hcc-imaging-diagnosis]]。[^1]

## 一、兩個 washout 問題不能合成一個

**時機**是早（原稿 <60 秒）或晚（≥60 秒）；**程度**是 mild／weak 或 marked。原稿以 HCC 常見 APHE＋晚且弱 washout，對照非 HCC 惡性常見較早、較明顯 washout。不要只用「有洗出」三個字就決定組織型。[^1]

| 原稿對象 | 動脈期 | 後續相對強化／washout |
|---|---|---|
| DN | 可 hypo、iso 或 hyper | 多 iso-enhancing、通常不洗出 |
| HCC | APHE 是典型組合的一部分 | 晚、弱 washout，呈相對低強化 |
| Cholangiocarcinoma／轉移等 | 原稿列 rim enhancement | 常較早（<60 秒）、明顯 washout，後期更低 |
| Hemangioma | 周邊不連續結節／球狀強化，向心填入；小型高流量可 flash-fill | 持續血池強化、原稿典型無 washout |

表中是典型方向，並非每個病灶都完整符合每格，rim、early、marked 各自的正式分類條件仍須核對使用的 CEUS LI-RADS 版本。[^1]

## 二、「回音低」在這裡指顯影後相對強化

原題寫 DN 等回音、HCC 低回音、膽管癌低回音；這裡是在比較顯影後病灶與背景的訊號，不能直接改成灰階 US 的固有回音特徵。血管瘤的 flash-filling 是早期充填過程，晚期則看是否維持強化；**flash-filling 本身不是晚期相的描述**。原題把它放進 delayed-phase 組合，需保留這個時相疑義。[^1]

## 三、為什麼不能直接套用 CT／MRI 的洗出？

原稿以 CEUS 微泡的血管內動態，對照 CT／MRI 對比劑可進入間質的特性，說明某些非肝細胞腫瘤在 CT／MRI 可持續／漸進強化，CEUS 卻洗出。這個比較有對比劑種類與時相條件，不能推成每一種 CT／MRI 對比劑都完全相同。[^1]

即時連續觀察可捕捉血管瘤的周邊結節與向心填入、或快速均質填入；這是原稿相較固定時點影像的優勢，但不能用它保證每次都能立即排除良性病灶、免除其他檢查。[^1]

## 四、演變模型與診斷前提要保留

原稿以 **RN→DN→HCC** 串起再生與腫瘤演變，並記洗出出現／變明顯與去分化相關，需結合大小與追蹤。這是教學概述，不能說每個 RN 都必然依此進展，或只要 DN 不洗出就排除早期 HCC。[^1]

原中文把 DN 稱「分化不良結節」，其原縮寫在 RN–DN–HCC 脈絡的正式中文對應仍待核對，不能把它與 poorly differentiated HCC 混為一談。原句「APHE＋晚弱 washout，不論背景肝狀態均高度提示 HCC」也超出本篇高風險情境；本輪保留疑義，不放寬非侵入性確診的適用族群。[^1]

## 回到原題

2020-264 原答案 D，四組皆正確，完整留存。閱讀時要加回兩個條件：晚期低訊號是**顯影後相對強化**，flash-filling 是**早期充填**。不能把這張典型表用成無條件的確診或免追蹤規則。

### 本輪查證範圍

未新增來源，原 STATdx 與轉引論文尚未在本輪完整重讀。DN 用語、背景族群、正式分類條件與原題時相不一致均待醫師／來源覆核。


### 原筆記參考來源（原樣保留）

[^1]: Wilson SR. *CEUS Liver: Focal Lesions in High-Risk Patients* (Dx). STATdx, updated 02/03/19. Elsevier——肝硬化 RN→DN→HCC；**APHE + 晚弱洗出＝高度提示 HCC**；**rim 強化 + 明顯快速洗出（<60 秒）＝非肝細胞惡性（膽管癌/轉移）**；DN 動脈期 hypo/iso/hyper、晚期多等強化；即時動態最能顯示 flash-filling 血管瘤等良性型態。與官方 2020 詳解原引 Wilson SR 等 *Integration of CEUS into a Multimodality Approach to Nodules in a Cirrhotic Liver: How I Do It*. Radiology 2017;282(2):317-331 為同一作者群、結論一致（該弱來源已由此一手來源查核取代）。


## 題目
> [!question]- 以超音波顯影劑觀察肝硬化病人的肝結節在晚期(delayed phase)時，以下何者組合正確？ (2020-264)
> **(1) 分化不良結節-等迴聲 (2) HCC-低迴聲 (3) 膽管癌-低迴聲 (4) 血管瘤-快速填入，四者皆正確（D）**。[^1]

## 考題
```dataview
list from #交換 where contains(concepts, "ceus-liver-nodule-patterns")
```
