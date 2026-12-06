---
name: ADC / DWI in Musculoskeletal Imaging
subspecialty:
  - MSK
source_concept: "[[concepts/adc-msk-imaging]]"
source_sha256: b197e613f0168b358d49f451bc7318daf30a1cabfe0f8ff074577e01e4f19f83
publish: false
review_status: needs-physician-review
---

# ADC / DWI in Musculoskeletal Imaging

原始筆記：[[concepts/adc-msk-imaging]]

> [!warning] 教學式改寫草稿・待醫師覆核
> 本文沿用原稿引用，未逐項重新查證。來源中的查閱日期與「已讀」紀錄屬原稿紀錄，不代表本輪查證。原稿疑義另列；題目與圖片保留原樣。



## 看到低 ADC，先問拿它和誰比較

ADC 是 apparent diffusion coefficient，用來量化水分子的擴散；DWI 是取得擴散資訊的功能性 MR 序列。這篇的重點是 **比較對象**：軟組織腫塊與正常脂肪骨髓不是同一個背景，因此不能把「惡性＝低 ADC」直接搬到所有 MSK 病灶。先分組織背景，再看內容物，最後用 DCE 協助術後復發評估。[^1]

## 第一步：骨髓與軟組織的參照值不同

| 情境 | 原稿保留的 ADC 趨勢 | 判讀時要記住什麼 |
| --- | --- | --- |
| 高細胞性軟組織惡性病灶 | 較低 ADC | 原稿以水分子運動受限連結高細胞密度 |
| Ganglion／paralabral cyst 等液性腫塊 | 高 ADC | 大量液體與高細胞實質腫塊的背景不同 |
| Myxoid 基質 | ADC 升高 | 黏液性與非黏液性腫瘤需分開判讀 |
| Hematoma | 可低 ADC | 低值不等於一定是高細胞惡性腫瘤 |
| 惡性／高細胞骨病灶，相對正常脂肪骨髓 | ADC 反而較高 | 原稿的正常脂肪骨髓 ADC 極低，參照點已改變 |

原稿用「骨與軟組織反向陷阱」提醒考試：真正要記的是比較背景變了，不是所有骨病灶都能靠 ADC 單獨分良惡性。Myxoid 腫瘤可與其他腫瘤的 ADC 重疊，這一群單用 ADC 區分良惡性尤其不可靠。[^1]

## 第二步：先確認 ADC 數字是否受技術影響

原稿將 DWI 放在可併入常規非增強 protocol、增加掃描時間有限的功能性序列。ADC map 以多個 b 值計算，數值會受 b 值選擇影響。解讀前要檢查磁感受性、eddy current、化學位移、脂肪抑制不全與 ROI 放置，避免把技術造成的差異都解釋成細胞密度。[^1][^2]

## 第三步：術後肉瘤，將擴散與強化的時間一起看

DCE-MRI 是動態對比強化，可定量或半定量評估病灶血流動力學。原稿以 **早期、快速動脈期強化，加上較低 ADC** 作為復發 soft-tissue sarcoma（STS）的功能性線索。[^2]

鑑別術後變化時，先避免「結節樣就一定復發」的錯誤：原稿明確指出發炎／纖維化**可以**呈結節或腫塊樣。它也記錄瘢痕／纖維化 ADC 可低，血腫 ADC 亦可低，因此低 ADC 本身不足以完成這個比較。[^2]

原稿進一步寫瘢痕缺乏早期動脈強化、血腫無強化，並引述 DCE 特異度 **>95%**、優於單獨 ADC。這些描述應放在所引術後研究情境中閱讀，不能無條件外推到所有病灶。[^2]

## 醫師待核對：原稿的「排除」與絕對敘述

- 原稿寫「手術床完全無液體訊號為排除復發的良好徵象」，考點又簡化成「無液訊號排除復發」。需核對原研究的序列、液體樣訊號定義與陰性預測條件，不能只憑「沒有液體」便排除所有復發。[^2]
- 「瘢痕缺乏早期強化」「血腫無強化」與 **DCE >95%** 的研究範圍、樣本與例外未在原稿展開；保留原主張及數字，待來源核對。[^2]
- 原稿以「低 ADC＝高細胞、高 ADC＝低細胞／含水」直接畫等號，但同篇已列血腫、纖維化、黏液與脂肪骨髓等混淆。正文改以原稿已有的「趨勢＋例外」組織，原等號式說法留此待核對，避免看成一對一因果。[^1][^2]

## 回顧

依序確認 **參照組織、液體／黏液／血液內容、技術品質，再看 DCE 時間曲線**。考題中的兩個陷阱是「惡性骨病灶必低於脂肪骨髓」及「術後發炎／纖維化絕不呈腫塊」，原稿均判為錯誤。

## 原稿考點提醒（保留原文）

> [!note] 考點一：關於 ADC values 何者「錯誤」?
> 「**惡性骨病灶 ADC 通常『低於』正常脂肪骨髓**」錯誤——骨內惡性/高細胞病灶 ADC『高於』脂肪骨髓。軟組織液性高 ADC、myxoid 升 ADC、血腫低 ADC 皆正確。[^1]

> [!note] 考點二：關於 recurrent soft tissue sarcoma 何者「錯誤」?
> 「**術後發炎與纖維化『絕不』呈結節或腫塊樣外觀**」錯誤——可呈結節/腫塊。手術床無液訊號排除復發、復發早期 DCE 強化、復發低 ADC 皆正確。[^2]

### 參考來源（原定義保留）

[^1]: **Tier 1** Subhawong TK, Jacobs MA, Fayad LM. *Diffusion-weighted MR imaging for characterizing musculoskeletal lesions*. RadioGraphics 2014;34(5):1163-1177（據 PubMed，DOI [10.1148/rg.345140190](https://doi.org/10.1148/rg.345140190)；實際查證 accessed 2026-07-04）——RadioGraphics 回顧：ADC 反映細胞密度（低 ADC＝高細胞），軟組織液性病灶 ADC 高、myxoid 升 ADC、血腫低 ADC；正常脂肪骨髓 ADC 極低，故骨內惡性/高細胞病灶 ADC 反高於脂肪骨髓；判讀須排除技術性偽影。原「官方 2017 詳解」弱來源已由本次 DOI Tier 1 查核升級。
[^2]: **Tier 1** Del Grande F, Subhawong T, Weber K, Aro M, Mugera C, Fayad LM. *Detection of soft-tissue sarcoma recurrence: added value of functional MR imaging techniques at 3.0 T*. Radiology 2014;271(2):499-511（據 PubMed，DOI [10.1148/radiol.13130844](https://doi.org/10.1148/radiol.13130844)；實際查證 accessed 2026-07-04）——Radiology 研究：加入功能性序列（DCE、DW/ADC）可提升術後偵測軟組織肉瘤復發之特異度（DCE >95%）；復發呈早期動脈期強化＋較低 ADC，術後瘢痕 ADC 低且可呈結節樣但無早期強化，手術床無液訊號為排除復發之徵象。原「官方 2017 詳解」弱來源已由本次 DOI Tier 1 查核升級。

## 題目
> [!question]- 關於 ADC values 何者「錯誤」? (2017-228)
> 「**惡性骨病灶 ADC 通常低於正常脂肪骨髓**」錯誤——骨內惡性/高細胞病灶 ADC『高於』脂肪骨髓（反向）。軟組織液性 ADC 高、myxoid 升 ADC、血腫低 ADC 皆正確。[^1]

> [!question]- 關於 recurrent soft tissue sarcoma 何者「錯誤」? (2017-229)
> 「**術後發炎與纖維化絕不（never）呈結節或腫塊樣外觀**」錯誤——可呈結節/腫塊。手術床無液訊號排除復發、復發早期 DCE 強化、復發低 ADC 皆正確。[^2]

## 考題
```dataview
list from #交換 where contains(concepts, "adc-msk-imaging")
```
