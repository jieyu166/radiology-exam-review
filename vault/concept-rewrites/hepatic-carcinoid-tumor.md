---
source_concept: hepatic-carcinoid-tumor
source_sha256: cea4f38cfd5a15fea5f28baec67f6c939a4463368f1de431b9b3c6d1e4384db2
publish: false
review_status: needs-physician-review
name: Hepatic Carcinoid Tumor (Primary & Metastatic)
subspecialty:
  - ABD
---

# Hepatic Carcinoid Tumor (Primary & Metastatic)

原始概念：[[concepts/hepatic-carcinoid-tumor]]

> [!warning] 教學改寫草稿・待醫師覆核
> 本次沿用原稿引用，未逐項重新查證。下方來源文字所載的既往查證日期屬原稿記錄，不代表本次重新讀過來源。只借用先建立問題、再逐步解釋的教學方法，不將醫學內容歸於李宏毅。

## 先排除肝轉移，再考慮罕見原發

原發性 hepatic carcinoid 極罕見，但肝是類癌常見轉移器官。看見肝富血管病灶，先回查胃腸胰等原發來源，才能討論 primary hepatic neuroendocrine tumor；「長在肝」不等於「起源於肝」。[^1][^2]

## 影像與病理分級的原研究關係

原 29 例研究描述肝動脈供血、中至明顯動脈期增強，多 T1 低、T2 高；囊變區 DWI 可環狀高訊號，實性部分明顯增強。這些特徵與 HCC 或富血管轉移可能重疊。[^2]

| 原分級 | 該研究的形態描述 |
| --- | --- |
| G1 | 多單發實性結節，動脈期增強、rapid wash-in |
| G2 | 單發或多發，可壞死、結節或周邊環狀增強 |
| G3 | 多發、壞死出血、包膜完整性下降；ADC 隨分級下降 |

表格是研究關聯，不是單看壞死或 ADC 就能指派病理級別。[^2]

## 鑑別先回到背景與更常見疾病

HCC 可有肝硬化、AFP 與典型 washout；另比 hypervascular metastases、FNH、adenoma。原稿要求排除胃腸胰原發，並以病理和生長抑素受體影像協助確認，尤其多發富血管肝病灶更應先考慮轉移。[^1][^2]

原考點稱原發肝類癌女性較多、整體預後較 HCC 好，因此 2018-217 的「比 HCC 差」為 D 錯誤選項；原病理分級仍影響行為、預後與處置，不能只靠病名作個人預測。[^1][^2]

## 待核對：carcinoid 與歷史 G1–G3 分組

原稿混用 carcinoid、primary hepatic NET 與 G3，其病理分類版本、是否包含 NEC 須回研究確認。女性好發與「優於 HCC」的比較族群、分期也未呈現，不能無條件套用。[^2] 原標 get_article_metadata 查證，影像細節是否實讀全文未明；本次保留原資訊與限制，未宣稱新證據已核實。

## 回顧

富血管肝病灶先找更常見的轉移來源，再以組織學與整體評估判斷罕見原發；影像分級相關特徵僅協助，不取代病理。[^1][^2]

## 原有考點（原樣保留）

原考點保留供比對；若與上方待核對區相關，仍待醫師與原始來源覆核。

> [!note] 考點
> 原發性肝臟類癌預後「較HCC佳」（非較差）；本病極罕見、肝臟卻是類癌轉移最常見部位、女性好發，皆為正確描述。[^1]

## 原有參考來源（原樣保留）

[^1]: *RadioGraphics* 2017;37:516-536（2018 交換考題詳解 p.112 引用；Tier 1 影像期刊）。原發性肝臟類癌極罕見；肝臟為類癌轉移最常見部位；女性好發於原發性肝臟類癌；原發性肝臟類癌預後優於肝細胞癌。
[^2]: 據 PubMed，Wang LX, Liu K, Lin GW, Jiang T. Primary hepatic neuroendocrine tumors: comparing CT and MRI features with pathology. *Cancer Imaging* 2015;15(1):13. PMID 26272674；[DOI](https://doi.org/10.1186/s40644-015-0046-0)（accessed 2026-07-04，經 get_article_metadata 查證）。29 例原發性肝臟神經內分泌瘤：血供來自肝動脈、動脈期強化；G1 單發實性結節伴 rapid wash-in，G2 可多發、伴壞死及結節/邊緣環狀強化，G3 多發、內部壞死及出血、包膜完整性下降、ADC 隨分級下降；病灶多 T1 低、T2 高訊號。

## 原有題目（原樣保留）

> [!question]- Which of the followings about hepatic carcinoid tumors is wrong? (2018-217)
> **原發性肝臟類癌預後較HCC差（D）**——實際上預後較HCC佳，此敘述錯誤。原發性肝臟類癌極罕見(A)、肝臟為類癌轉移最常見部位(B)、女性好發(C)皆為正確描述。[^1]

## 考題

```dataview
list from #交換 where contains(concepts, "hepatic-carcinoid-tumor")
```
