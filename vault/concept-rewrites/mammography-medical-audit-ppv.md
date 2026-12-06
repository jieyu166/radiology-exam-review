---
source_concept: mammography-medical-audit-ppv
source_sha256: ef58166a42d5a23318f0b3aa3aa3f95da81517de783ab9b88bb608ed87cbe0c2
publish: false
review_status: needs-physician-review
name: Mammography Medical Audit — PPV1/PPV2/PPV3
subspecialty:
  - Breast
---

# Mammography Medical Audit — PPV1/PPV2/PPV3

原始概念：[[concepts/mammography-medical-audit-ppv]]

> [!warning] 教學改寫草稿・待醫師覆核
> 本次沿用原稿引用，未逐項重新查證。下方來源文字所載的既往查證日期屬原稿記錄，不代表本次重新讀過來源。只借用先建立問題、再逐步解釋的教學方法，不將醫學內容歸於李宏毅。

## 先圈分母，PPV1、2、3 才不會混用

本文沿用 ACR BI-RADS 5th ed. 2013 稽核框架。三個 PPV 都描述陽性結果中的癌症比例，但分母依序是篩檢陽性、建議切片、實際切片。先寫清楚處於哪一步，再計算；不是同一批人換三個名稱。[^2]

| 指標 | 原分母與結果 |
|---|---|
| PPV1 | 篩檢陽性判讀 0／3／4／5 中，一年內確診乳癌比例 |
| PPV2 | 建議組織診斷／外科會診 4／5 中，一年內確診乳癌比例 |
| PPV3 | 實際切片 4／5 中確診乳癌比例，亦 Biopsy Yield of Malignancy／Positive Biopsy Rate |

原 FDA 要求收集 PPV3 的敘述屬法規背景，本次未核新版本。PPV2 更直接反映醫師建議，PPV3 還受實際接受切片影響；原常見 PPV3≥PPV2≥PPV1 是漏斗結果的傾向，不是每個樣本必然成立的數學定理。[^2]

## Category 3 先看是 screening 還是 diagnostic

原 screening 給 3 算陽性，偽陽性計 FP1、進 PPV1 分母；diagnostic 給 3 則陰性／probably benign、短期追蹤而非切片。2022-429 B 漏掉 screening 3，所以原判錯；這是稽核歸屬，不是在鼓勵每次 screening 都直接給 3。[^2]

## Recall 與 CDR 要另外定義

原 CDR 是惡性數÷篩檢總數，通常每 1,000 例。原純篩檢 recall／AIR 則以 category 0÷總數，排除 4／5；2021-337 因將 0／4／5 相加選 C 為錯。此處與 PPV1 所列篩檢陽性不同，需保留原題情境而非當全部 audit 通用同義詞。[^4]

## 研究 benchmark 與分類風險是不同尺度

原 BCSC 2017：PPV1 4.4%、PPV2 25.6%、PPV3 28.6%；recall／AIR 11.6%、CDR 5.1／1,000、敏感度 86.9%、特異度 88.9%。原另稱 ACR 可接受 recall 5–12%、CDR≥2.5／1,000、PPV2 20–40%；前者研究表現，後者所引建議範圍，不能混用。[^5][^6]

BI-RADS 原分類風險另為：2＝0%；3≤2%；4>2% 至 <95%，細分 4A>2–≤10%、4B>10–≤50%、4C>50–<95%；5≥95%。這是類別對應風險，非剛剛整個篩檢流程的 PPV。[^1][^3]

## 待核對：Recall/AIR 的定義衝突與法規版本

原 PPV1 以 ACR 0／3／4／5 為準，也保留部分教學簡化只 0；原又將 recall 與 AIR 等同且限定只 0，需回完整 ACR 章節確認特定純篩檢情境，不可由診斷通常才給 4／5 推導所有情況排除。原 FDA 要求與台灣衛福部乳攝 QA 規範需查當前法規；[^6] RadioGraphics／AJR 系列缺完整書目，benchmark 不應直接作目前硬性門檻。

## 回顧

先固定 screening／diagnostic 與分母，再算 PPV、recall、CDR；原題分類與不同來源定義不一致時，把差異寫在數字旁。[^2][^4]

## 原有參考來源（原樣保留）

[^1]: *Breast Imaging-Reporting and Data System (BI-RADS)*. Radiopaedia.org（實際查證 accessed 2026-07-06）：BI-RADS 評估分類對應的乳癌 PPV（2:0%、3:≤2%、4:>2%至<95%含 4A/4B/4C 細分、5:≥95%）。
[^2]: **Tier 1** American College of Radiology. *ACR BI-RADS Atlas, 5th edition (2013) — Follow-up and Outcome Monitoring / Auditing your Practice*（一手 PDF，實際查證 accessed 2026-07-06）：PPV 有三種定義——PPV1（abnormal findings at screening）分母為所有篩檢陽性判讀「usually BI-RADS categories 0, 3, 4, and 5」；PPV2（biopsy recommended）分母為建議組織診斷之 category 4、5；PPV3（biopsy performed）分母為實際切片之 category 4、5，即 Biopsy Yield of Malignancy／Positive Biopsy Rate（PBR），為 FDA 法規所要求。
[^3]: **Tier 1** 同 ACR BI-RADS Atlas 5th ed.（2013）assessment categories 章節：各評估分類對應之乳癌陽性預測值。
[^4]: **Tier 1** American College of Radiology. *ACR BI-RADS Atlas, 5th edition (2013) — Follow-up and Outcome Monitoring / Auditing your Practice*（一手 PDF，實際查證 accessed 2026-07-10）：**Recall rate（abnormal interpretation rate）**＝篩檢時給定 BI-RADS category 0（需再評估）之比例（純篩檢情境分子為 category 0，不含 4、5）；**CDR（cancer detection rate）**＝偵測之惡性數 ÷ 總篩檢數。與 2021-337 官方詳解一致（recall＝category 0 ÷ 總檢查數；CDR＝惡性總數 ÷ 總檢查數）。
[^5]: **Tier 1（PMC 全文）** Lehman CD, Arao RF, Sprague BL, et al. *National Performance Benchmarks for Modern Screening Digital Mammography: Update from the BCSC*. Radiology 2017;283(1):49-58（DOI 10.1148/radiol.2016161174，PMC5375631，PMID 27918707；PMC 全文 accessed 2026-07-12）——PPV1 4.4%、PPV2 25.6%、PPV3 28.6%（PPV3≥PPV2≥PPV1）、recall/AIR 11.6%、CDR 5.1/1000、sensitivity 86.9%、specificity 88.9%。
[^6]: **Tier 1** Linver MN, et al. *The Mammography Audit: A Primer for the MQSA*（RadioGraphics/AJR 系列;accessed 2026-07-12）——PPV1＝篩檢異常判讀、PPV2＝建議切片、PPV3＝實際切片;ACR 可接受範圍 recall 5–12%、CDR≥2.5/1000、PPV2 20–40%。

## 原有題目（原樣保留）

> [!question]- What is the following about Medial Audit is INCORRECT? (2022-429)
> **B（不正確）** 選項 B 稱「PPV1 ... includes recommendation of BI-RADS Category 0, 4, 5」——漏掉了 **category 3**。依 ACR BI-RADS 2013 醫學稽核定義，PPV1（abnormal findings at screening）的分母為所有篩檢陽性判讀，即 **BI-RADS category 0、3、4、5**（篩檢時給定的 category 3 亦算陽性，其偽陽性計入 FP1）。故 B 敘述不完整而錯誤。A（台灣衛福部規範乳攝品保）、C（PPV2＝建議切片之 category 4、5）、D（PPV3＝實際切片之 category 4、5，即陽性切片率）皆正確。[^2] → [[mammography-medical-audit-ppv]]

> [!question]- 關於 Mammography audit, 以下何者為非？ (2021-337)
> **C（為非／錯誤）**——Screening 的 **recall rate** ＝（**BI-RADS category 0**）÷（總檢查數），**只含 category 0**；選項 C 稱「(category 0,4,5 之和)÷(總檢查數)」多納入 4、5，故錯（4、5 屬 CDR/PPV 相關，且通常於診斷性檢查後才給定）。A（screening 的 category 3 屬陽性判讀）正確；B（diagnostic 的 category 3 屬陰性判讀）正確；D（PPV2＝真陽性數 ÷ 建議切片數）正確。[^2][^4] → [[mammography-medical-audit-ppv]]

原題／原註記的舊式 wikilink 依原樣保留；改寫正文請使用 [[concepts/mammography-medical-audit-ppv]]、[[concepts/mammography-medical-audit-ppv]] 回到原始概念，避免同名草稿造成歧義。

## 考題

```dataview
list from #交換 where contains(concepts, "mammography-medical-audit-ppv")
```
