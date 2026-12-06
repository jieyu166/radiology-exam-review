---
source_concept: ceus-microbubble-agents
source_sha256: 7678b08326e1fd0b3d5cc344ed3294a5e2800ecace5f02b1fe54082bbdd080f1
publish: false
review_status: needs-physician-review
---

原筆記：[[concepts/ceus-microbubble-agents]]

> [!warning] 教學式改寫草稿・待醫師覆核
> 原文引用與考題保留；本輪重新查證範圍另列於文末。未逐項重新核實的原主張不可視為已驗證。

# CEUS 微泡：先理解氣體與外殼，再看成像和限制

本篇先回答微泡如何維持，再看頻率與低 MI 成像，最後區分靜脈與腔內用途。原題的關鍵是 **low-solubility gas**，不是 high-solubility gas；相關肝臟分類見 [[concepts/li-rads-ceus]]。[^1][^3]

## 一、組成決定這個對比劑如何工作

原稿的微泡由低溶解度氣體，如 sulfur hexafluoride 或 perfluorocarbon，加生物相容性殼構成，磷脂質是其典型例子。低溶解度有助氣泡持續；不是所有產品都由同一種殼或氣體組成，也與 agitated saline 心臟對比方式不同。[^1][^3]

原稿記直徑約 **1–8 μm**、比超音波波長小，並強調靜脈微泡的血管內訊號，與 CT／MRI 對比劑間質分布不同。這是原稿的動態血池框架，不擴充成所有產品、所有後期相都只有同一機轉。[^1][^2]

## 二、頻率決定散射，不等於影像只受頻率影響

原題問小散射體 reflectivity 依賴什麼，答案為 **frequency**。原稿用理想 Rayleigh 散射強度 ∝f⁴ 說明頻率依賴，又補微泡有共振；應保留這兩者的模型差別，**不能把實際有外殼、共振與非線性反應的微泡，在所有頻率與聲壓下一律套 f⁴**。[^2]

Frame rate、depth、contrast resolution 不是原題選定的微粒反射性答案，但不能因此宣稱它們對實際取得影像完全沒有影響。原稿「無關」的句子需限定在題目比較對象。[^2]

## 三、為何原稿要求 low MI？

原稿採低 mechanical index 的對比特異性成像，以微泡非線性訊號辨認增強，減少高 MI 過早破壞；這與一般 Doppler 血流訊號的方式不同。觀察 wash-in／wash-out 時要保留注射後時間；原稿記有效增強約數分鐘、以 **~5 分鐘**為例，必要時可重新給藥，但產品與協定條件仍需核對，不能把五分鐘當所有產品固定期限。[^1]

## 四、靜脈與腔內是不同使用情境

| 原稿用途 | 觀察重點 |
|---|---|
| IV CEUS | 即時血管內灌流、動脈至延遲期變化 |
| 腔內 CEUS | 原稿列稀釋微泡進腎盂、膽道、膿瘍腔、瘻管，觀察連通／滲漏並輔助介入 |

這些是文獻用途，並非所有產品均已核准全部給藥途徑；本輪不新增稀釋比例、劑量或操作指示。[^1]

## 五、「非腎毒性」仍應保留產品前提

原稿稱不經腎排泄、不具腎毒性，可用於腎功能不全，並以氣體經肺、外殼經肝代謝作概述。殼的處理途徑與產品組成需逐項核對；**腎毒性低的概念不等於完全沒有其他安全性考量**，不能把原句「不需考量對比劑腎病變」改成無條件安全保證。[^1]

## 回到兩題

2018-377 選 A 錯在 high-solubility；2021-321 選 A frequency。各自記住組成與物理問題，別把反射率、影像品質及藥物安全混成同一套結論。

### 本輪查證範圍

未新增來源。原 RadioGraphics 書目頁碼為 0001–0013、物理腳註缺精確篇章，需核對；Rayleigh 模型外推、各產品持續時間／分布／殼代謝與腔內適用範圍仍待來源覆核。


### 原筆記參考來源（原樣保留）

[^1]: *Contrast-enhanced US–guided Interventions: Improving Success Rate and Avoiding Complications Using US Contrast Agents*. RadioGraphics 2017;37:0001-0013（2018 交換考題詳解 p.287 引用；Tier 1 期刊）。UCA微泡由低溶解度填充氣體(如sulfur hexafluoride)外包生物相容性磷脂質殼組成；不具腎毒性；IV後增強持續約數分鐘；可注入生理/病理腔隙(腎盂/膽道/膿瘍腔)。
[^2]: 官方 2021 詳解；超音波散射物理通則＋微泡後向散射頻率相依（WebSearch 交叉核實，accessed 2026-07-10）——微泡直徑約 1–8 μm、遠小於超音波波長，屬次波長（Rayleigh）散射體；散射體之反射率/後向散射強烈**取決於超音波頻率**（理想 Rayleigh 散射強度 ∝ f⁴），微泡另具共振頻率使頻率相依更顯著（散射並非對所有頻率均一）；反射率與 frame rate、imaging depth、contrast resolution 無直接關係，故本題答案為 frequency。文獻佐證：*Ultrasound Microbubble Contrast Agents: Fundamentals*（UNC BME 教材）及微泡共振/散射相關 PMC 文獻。
[^3]: **Radiopaedia（公開）**：Morgan M, Campos A, Bell D, et al. *Microbubbles*. Radiopaedia.org, rID 36952, DOI [10.53347/rID-36952](https://doi.org/10.53347/rID-36952)（accessed 2026-07-10）。微泡為對比增強超音波所用之靜脈內對比劑，由氣體核心外包殼組成；與心臟超音波常用之攪動生理食鹽水（agitated saline）對比劑不同，佐證概念之微泡對比劑組成與 CEUS 用途。


## 題目
> [!question]- Which of the followings about contrast-enhanced ultrasonography is wrong? (2018-377)
> **The contrast agent are microbubbles, composed by high-solubility gas surrounded by phospholipid shells（A）**——實際上為低溶解度氣體(sulfur hexafluoride)外包磷脂質殼。[^1]

> [!question]- When using contrast agents, the reflectivity of small particles is dependent on the: (2021-321)
> **A（frequency）**——微泡屬遠小於波長的次波長（Rayleigh）散射體，其反射率/後向散射取決於超音波頻率（∝ f⁴，並受微泡共振頻率影響）；與 B frame rate、C imaging depth、D contrast resolution 無直接關係。[^2]

## 考題
```dataview
list from #交換 where contains(concepts, "ceus-microbubble-agents")
```
