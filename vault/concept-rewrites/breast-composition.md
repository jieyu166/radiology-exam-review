---
source_concept: breast-composition
source_sha256: 5a1a709a76fbd1b8dd450b0ad82729ba57be0f7d1b08d2a6665641b02ea1e2ed
publish: false
review_status: needs-physician-review
---

原筆記：[[concepts/breast-composition]]

> [!warning] 教學式改寫草稿・待醫師覆核
> 原文引用與考題保留；本輪重新查證範圍另列於文末。未逐項重新核實的原主張不可視為已驗證。

# Breast composition：描述遮蔽背景，另評估病灶與風險

這篇原2013改版重點，是從前版百分比區間轉為a–d定性描述，重視病灶是否被纖維腺體遮住。不是把整張影像平均成百分比後，機械地對號入座。[^1][^2][^3]

| 分級 | 原描述 | 要傳達的事情 |
| --- | --- | --- |
| a | almost entirely fatty | 幾乎全脂肪 |
| b | scattered areas of fibroglandular density | 散在纖維腺體 |
| c | heterogeneously dense | 可能遮住小腫塊 |
| d | extremely dense | 降低乳攝敏感度 |

原四分位0–25%等不再作第5版報告規則。原例纖維腺體<50%，局部仍足以遮小腫塊可評c；原「看最緻密區」旨在提醒局部遮蔽，完整分級條件仍需原Atlas，不是任意取一點高密度就判d。[^1][^3]

## Dense有兩種意義

c＋d屬dense breast：一是遮蔽降低乳攝偵測，二是密度與乳癌風險相關。原d相對b約2倍、單研究2.11倍，是特定比較組的相對風險，不是個人罹癌率。[^4][^5]

定性分級有觀察者差異，尤其b／c交界；AI／自動評估原用以改善一致性，並非已保證無誤。局部不對稱緻密需另評asymmetry，不以「composition升級」消除病灶問題。[^3][^9]

## 密度與BPE不能互換

Density是乳攝纖維腺體／遮蔽背景；BPE是MRI或對比乳攝正常實質強化，分minimal／mild／moderate／marked。原提醒兩者可不平行，dense不必marked BPE，分開報告；可連[[concepts/breast-bpe]]比對。[^3][^10]

## 補充篩檢依風險與密度，而非只看一個字母

原選項MRI／AB-MRI、US（handheld／ABUS）、DBT：MRI原稱補充偵測最高，DENSE trial在extremely dense降低間隔癌；US提升CDR但假陽性／召回較多，無MRI時可作替代；DBT原說一般敏感度提升／召回降低，但dense額外增益不一致，不能等同所有補充篩檢。這些原研究比較的分母與「d獲益最大」泛化仍待重查。[^6][^7]

原[^6]DOI寫成`10.1016/j.jacr.2025.xxxxx`，是占位，不能當有效來源。本輪PubMed核對正式DOI並實讀ACR摘要：補充檢查依風險與密度；中度風險c／d的MRI／AB-MRI通常合適，高風險者不論密度MRI／AB-MRI通常合適。**不能把補充篩檢簡化成所有c／d一律同一檢查**。[^rw1]

## 告知與考題的適用範圍

原美國FDA/MQSA2024-09-10起dense／not dense告知，說明遮蔽和風險、可討論補充影像。這是原美國法規紀錄，非台灣法規；本輪未查其所有現行條文或修訂。[^8]

2022-247原OCR不完整、暫答案D，保留警示；2022-266原C是masking effect，並保留原對上皮來源、乳房體積非等同風險及間隔癌句意不精確的備註。新增查證僅下列ACR書目與摘要條件。

### 本輪新增查證範圍

[^rw1]: Expert Panel on Breast Imaging, et al. ACR Appropriateness Criteria® Supplemental Breast Cancer Screening Based on Breast Density: 2024 Update. J Am Coll Radiol. 2025;22(5S):S405–S423. DOI:10.1016/j.jacr.2025.02.023. [PubMed PMID40409891](https://pubmed.ncbi.nlm.nih.gov/40409891/)，2026-09-09實讀摘要；補正式書目與風險／密度分層，未重新讀DENSE全文或FDA規則。


### 原筆記參考來源（原樣保留）

[^1]: ACR BI-RADS Atlas 5th ed.（2013），Breast Composition：「a. almost entirely fatty;b. scattered areas of fibroglandular density;c. heterogeneously dense ... obscure small masses;d. extremely dense ... lowers the sensitivity」;「the **percentages estimates of dense tissue were replaced by** a description of subjectively estimated breast density」。
[^2]: *Breast density (classification)*. Radiopaedia.org（實際查證 accessed 2026-06-18）：a/b/c/d 定義;5th ed「percentages estimates ... were replaced by a description of subjectively estimated breast density」。
[^3]: ACR BI-RADS Atlas 5th ed. / The Radiology Assistant, *BI-RADS for Mammography and Ultrasound 2013*（開放全文已讀 accessed 2026-06-29，radiologyassistant.nl）：「use of percentages is discouraged, because ... more important to take into account the chance that a mass can be obscured ... than the percentage」;範例：纖維腺體 <50% 但上部夠緻密足以遮蔽小腫塊故定 **c**;BPE 屬 MRI 正常實質強化、與 density 為不同概念。
[^4]: McCormack VA, dos Santos Silva I 等及後續系統性回顧;*Mammographic breast density and the risk of breast cancer: a systematic review and meta-analysis*. PMC9530665（開放全文已讀 accessed 2026-06-29）：緻密度為獨立風險因子;extremely dense 相對 scattered（B）約 2 倍（~2.11×）乳癌風險。
[^5]: *Update on Breast Density, Risk Estimation, and Supplemental Screening*. AJR Am J Roentgenol（依摘要未讀全文 accessed 2026-06-29）DOI:10.2214/AJR.19.21994：dense breast（C/D）兼具遮蔽效應降低乳攝敏感度與獨立提高乳癌風險之雙重意義。
[^6]: ACR Appropriateness Criteria® *Supplemental Breast Cancer Screening Based on Breast Density: 2024 Update*. J Am Coll Radiol（依摘要未讀全文 accessed 2026-06-29）DOI:10.1016/j.jacr.2025.xxxxx（S1546-1440(25)00129-2）；acsearch.acr.org doc 3158166：MRI／AB-MRI 補充篩檢敏感度與 CDR 最高、extremely dense 獲益最大;US（含 ABUS）提升 CDR 但偽陽性高;DBT 增益不一致。
[^7]: DENSE trial（Bakker MF 等, *Supplemental MRI Screening for Women with Extremely Dense Breast Tissue*, N Engl J Med 2019）及後續 DENSE-2;與 ACR AC 2024 一致（依摘要未讀全文 accessed 2026-06-29）：extremely dense 補充 MRI 顯著降低間隔癌。
[^8]: U.S. FDA, *MQSA Final Rule — National Breast Density Reporting Standard*（開放全文已讀 accessed 2026-06-29，fda.gov / densebreast-info.org）：自 2024-09-10 起乳攝報告須以「dense／not dense」告知病人，說明緻密組織較難偵測癌、增加罹癌風險並提示可考慮補充影像。
[^9]: *Comparison of breast density assessments according to BI-RADS 4th and 5th editions and experience level*. PubMed 32733694;及 *Breast Density Evaluation ... AI Automated vs Human Visual Assessment*. PMC10146726（依摘要未讀全文 accessed 2026-06-29）：定性分級具觀察者間變異、受經驗影響，AI 自動化評估用以提升一致性。
[^10]: ACR BI-RADS Atlas 5th ed.（MRI）, BPE 分級 minimal/mild/moderate/marked;*From Variability to Standardization: ... Breast Density on Background Parenchymal Enhancement*（依摘要未讀全文 accessed 2026-06-29，medRxiv 2025.04.15.25325851）：BPE 為 MRI／對比乳攝上正常實質強化程度，與乳攝緻密度為不同概念、可不平行。


## 題目
> [!question]- According to BI-RADS fifth edition, which of the following statement is wrong? (2022-247)
> ⚠️ 選項文字 OCR 不完整，暫依來源答案 D；BI-RADS 2013 以 a–d 主觀描述取代百分比估計、強調遮蔽效應。[^2]

> [!question]- Which of the following about Mammographic Breast Density is CORRECT? (2022-266)
> **C**——緻密纖維腺體重疊遮蔽腫塊、降低乳攝敏感度即 masking effect；乳癌源自上皮而非脂肪、體積大非風險、間隔癌敘述不精確。[^2]

## 考題
```dataview
list from #交換 where contains(concepts, "breast-composition")
```
