---
source_concept: cytotoxic-lesions-corpus-callosum
source_sha256: 1631065b48c5658f220155dca7703d27efc675ea920c4a83cbf4d29d2991d9bc
publish: false
review_status: needs-physician-review
name: Cytotoxic Lesions of the Corpus Callosum (CLOCCs)
subspecialty:
  - Neuro
---

# Cytotoxic Lesions of the Corpus Callosum (CLOCCs)

原始概念：[[concepts/cytotoxic-lesions-corpus-callosum]]

> [!warning] 教學改寫草稿・待醫師覆核
> 本次沿用原稿引用，未逐項重新查證。下方來源文字所載的既往查證日期屬原稿記錄，不代表本次重新讀過來源。只借用先建立問題、再逐步解釋的教學方法，不將醫學內容歸於李宏毅。

## 壓部 DWI 亮，不要立刻把它命名為梗塞

CLOCCs 是多種病程伴隨的胼胝體細胞毒性病灶，不是單一疾病。先確認 DWI 高與 ADC 低的真擴散受限，再看形狀、分布及臨床誘因；「可能可逆」需靠病程與追蹤，不能在第一張 MRI 就證實。[^1]

## 第一步：確認典型影像組合

典型在 splenium 中央，邊界清楚、圓或卵圓；T2／FLAIR 高、T1 等至低訊號，通常沒有增強、出血或占位效應。原稿列兩型：局限中央圓形 MERS／RESLES 型，以及對稱延伸至體部或深部白質的較廣病灶。[^1]

## 第二步：影像之後，回頭找誘因

| 原稿病因群 | 例子 |
|---|---|
| 藥物／毒素 | 抗癲癇藥驟停或調整、抗腫瘤藥及部分毒素 |
| 感染 | 病毒或細菌性腦膜腦炎 |
| 代謝／全身 | 肝性腦病、低血糖、低鈉、高山症、Kawasaki disease |
| 外傷／出血 | DAI、較大量 SAH；原稿說 SAH 關聯非血管痙攣 |

原文以 intramyelinic／cytotoxic edema、壓部緻密軸突、少突膠質及細胞激素／水通道分布理解共同影像，不將每個原因都化約成完全相同機轉。[^1]

## 第三步：用分布、增強與追蹤比較 DDx

| 鑑別 | 原稿比較點 |
|---|---|
| 急性缺血 | 血管分布，不一定限中央，常不可逆 |
| Lymphoma／glioma | 可增強、占位、持續存在 |
| MS／ADEM | 多發、分布不同、可增強 |
| Marchiafava–Bignami | 酒精背景、胼胝體壞死，可留缺損 |

原稿描述追蹤 ADC 可恢復、病灶消退且不留軟化／gliosis；若持續或壞死，需重新考慮上述診斷。臨床意識、癲癇或行為症狀可隨誘因處理緩解，原文多數預後良好，但仍取決於背景疾病。[^1]

## 待核對：可逆性與時間不是名稱保證

原稿分別寫數天至數週、數週至數月消退，需核對病因及追蹤定義。「不可逆就不是 CLOCCs」、藥物驟停「最經典」及 SAH「非痙攣」皆需保留適用範圍；影像所見不能單獨證明所有病例必然可逆。[^1]

## 原有參考來源（原樣保留）

[^1]: Cytotoxic Lesions of the Corpus Callosum That Show Restricted Diffusion: Mechanisms, Causes, and Manifestations. *RadioGraphics* 2017;37(2):562-576.

## 考題

```dataview
TABLE WITHOUT ID
  file.link AS 題目,
  answer AS 答案
FROM "vault/cards"
WHERE contains(concepts, [[cytotoxic-lesions-corpus-callosum]])
SORT file.name ASC
```
