---
source_concept: "[[concepts/mediastinal-pleural-mri]]"
source_sha256: 4270a70822ee98ec985910386e320be86bdea26b74de57f85243909896dba409
name: Mediastinal and Pleural MRI
subspecialty:
  - CH
publish: false
review_status: needs-physician-review
---

# Mediastinal and Pleural MRI

原始筆記：[[concepts/mediastinal-pleural-mri]]

> [!info] 教學式改寫草稿・待醫師覆核
> 本文沿用原稿引用與考題，未逐項重新查證；下列來源中的既有「accessed／實際查證」日期屬原稿紀錄，不代表本輪已開啟。此次僅重整與忠實改寫，不新增醫學來源。

## MRI先確認成分，再確認是否真的強化

這篇先用ITMIG的prevascular、visceral、paravertebral定位，再看液體／血液／蛋白與軟組織，最後利用chemical shift判斷胸腺。原稿以MRI補充CT的組織特徵，而不是只換另一種方式量腫塊。[^1]

## 早期沒亮，不代表沒有緩慢強化

原考題強調縱膈軟組織的延遲相：只看early arterial可能漏掉慢慢強化的組織。單純囊性外觀原描述薄壁、均質T2高、無內部強化；nodular、circumferential、septate、diffuse或heterogeneous強化，則需重新評估囊性腫瘤或壞死性實質病灶。原稿「任何強化就非良性囊腫」過於絕對的部分留待核對。[^1]

需要取樣時，原稿以強化與diffusion restriction協助找具活性的區域。血栓內強化原提示tumor thrombus，可能影響分期和策略；不能把單一強化表現不加條件等同病理確診。[^1]

## 胸腺看的是反相位減少多少訊號

正常／增生胸腺可含間質脂肪，在opposed-phase比in-phase訊號下降。SII把這個下降比例寫成：

`SII = [(SI_in − SI_op) / SI_in] × 100%`

先看有沒有下降，再理解這個數字；它協助區分含微觀脂肪的胸腺與腫瘤，原稿沒有提供可通用的cutoff。Chemical shift的目的在減少不必要手術，但仍須綜合年齡、形態與其他序列。回顧時說清位置、成分、強化、擴散與chemical shift，各自回答不同問題。[^1]

## 待核對區

- 原唯一來源標題為ITMIG分腔綜述，其對延遲時相、所有囊腫強化、取樣與血栓的逐項支持待實讀。

- 原稿「任何強化即非良性囊腫」「強化血栓即腫瘤血栓」屬絕對說法，需核對壁／內部成分、技術與例外；原note與答案保留。

## 原稿考點（保留原文）

> [!note] 考點：關於縱膈/胸膜 MRI，下列哪一敘述為「錯誤」？
> 「Early arterial phase images are critical for detection of enhancement of mediastinal soft-tissue lesions」為錯誤 —— 縱膈軟組織強化偵測重延遲相，非早期動脈相。其餘（囊腫強化即非良性、強化+擴散受限引導切片、血栓內強化＝腫瘤性血栓、SII 用於胸腺增生）皆正確。 [^1]

### 參考來源
[^1]: Carter BW. International Thymic Malignancy Interest Group Model of Mediastinal Compartments. Radiol Clin North Am. 2021;59(2):149-153（據 PubMed；[DOI](https://doi.org/10.1016/j.rcl.2020.11.007)）。縱膈橫斷影像分腔、MR 對囊性/實質與胸腺病灶鑑別、chemical shift/SII 應用。

> [!question]- 關於縱膈腔/胸膜 MRI，下列哪一項敘述為錯誤（非正確描述）？ (2019-312)
> 答案：A.「Early arterial phase images are critical for detection of enhancement of mediastinal soft-tissue lesions」為錯誤敘述（應重延遲相）。B/C/D/E 皆為正確描述。 [^1]

## 考題
```dataview
list from #交換 where contains(concepts, "mediastinal-pleural-mri")
```
