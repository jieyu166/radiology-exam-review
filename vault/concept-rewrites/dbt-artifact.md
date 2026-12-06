---
source_concept: dbt-artifact
source_sha256: a01a6f0afab14884b2d78e42e89732dcfba1dc209b7045f9c27c46082a522e6e
publish: false
review_status: needs-physician-review
name: Digital Breast Tomosynthesis (DBT) Artifacts
subspecialty:
  - Breast
  - Physics
---

# Digital Breast Tomosynthesis (DBT) Artifacts

原始概念：[[concepts/dbt-artifact]]

> [!warning] 教學改寫草稿・待醫師覆核
> 本次沿用原稿引用，未逐項重新查證。下方來源文字所載的既往查證日期屬原稿記錄，不代表本次重新讀過來源。只借用先建立問題、再逐步解釋的教學方法，不將醫學內容歸於李宏毅。

## 最難察覺的假影，可能正被另一種模糊藏住

DBT 以有限角度取樣重建切面，原本就有 out-of-plane blurring。原題問因此較不容易被看出的假影，答案是 motion；不是運動沒有影響，而是影像本身的模糊會掩蓋它。[^1]

## 第一步：先把四種假影按來源分類

| 假影 | 原稿可見表現與來源 |
|---|---|
| Blurring-ripple | 金屬或緻密鈣化等高對比物體，在相鄰 z 切面殘留漣漪；有限角度與重建造成 |
| Truncation | 有限角度／偵測器邊界，使視野邊緣組織資訊被截斷 |
| 表淺解析度下降 | 皮膚及皮下組織重建後較難清楚呈現 |
| Motion | 動作模糊不易從固有 out-of-plane blurring 中辨認 |

不完整取樣是前兩種的重要物理背景。辨認漣漪及截斷，能減少把假影當成新病灶或邊緣異常的偽陽性。[^1][^2]

## 第二步：取樣幾何與管球運動都有取捨

原稿描述 sweep angle 較寬有助 z 軸分離，利於腫塊與結構扭曲；投影張數較多有助平面取樣及微鈣化表現。Continuous tube motion 可縮短取像時間，但有 focal spot blurring，step-and-shoot 較少此問題。這些是理解設備與重建的方向，仍需看其他固定條件。[^1]

## 回顧：不容易看到，仍要評估是否可診斷

可疑動作模糊須回看影像品質，必要時重照；原稿同時要求定期 QC 與 ALARA，不以重照取代品管。記憶順序是有限角度造成原生模糊，再問運動是否被它遮住。[^1][^2]

## 待核對：投影張數與解析度不能無條件畫等號

原稿「角度越寬 z 越好、張數越多 x-y 越好」需交代劑量、取樣角度、重建與管球運動條件。「Motion 最少察覺」是原題引用的辨識困難，不代表其最少發生。[^1][^2]

## 原有考點（原樣保留）

原考點保留供比對；若與上方待核對區相關，仍待醫師與原始來源覆核。

> [!note] 考點：DBT 的下列偽影中，哪一項因 out-of-plane blurring 的遮蔽效應而「很少被察覺」？
> **Motion artifacts**。RadioGraphics 明載「Motion artifacts are difficult to recognize because of inherent out-of-plane blurring」；其餘 blurring-ripple、truncation、loss of skin and superficial tissue resolution 相對可辨識。[^1]

## 原有參考來源（原樣保留）

[^1]: Tirada N, et al. Digital Breast Tomosynthesis: Physics, Artifacts, and Quality Control Considerations. RadioGraphics. 2019;39(2):413-426. 據 PubMed，[DOI](https://doi.org/10.1148/rg.2019180046)（原文：「Motion artifacts are difficult to recognize because of inherent out-of-plane blurring」）。
[^2]: Sujlana PS, et al. Digital breast tomosynthesis: Image acquisition principles and artifacts. Clin Imaging. 2018;55:188-195. 據 PubMed，[DOI](https://doi.org/10.1016/j.clinimag.2018.07.013)（DBT 有限角度取樣造成之偽影物理與辨識）。

## 原有題目（原樣保留）

> [!question]- Regarding DBT artifacts, which one is rarely appreciated because of the masking effect of out-of-plane blurring? (2019-388)
> 正確答案 **D**：Motion Artifacts。[^1]

## 考題

```dataview
list from #交換 where contains(concepts, "dbt-artifact")
```
