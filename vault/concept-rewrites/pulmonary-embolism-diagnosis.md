---
source_concept: "[[concepts/pulmonary-embolism-diagnosis]]"
source_sha256: 1472e4392762fe507fd038cdd2a9939a47b1ce4b6719357dfe8b76852420023d
name: Pulmonary Embolism Diagnosis
subspecialty:
  - CH
publish: false
review_status: needs-physician-review
---

# Pulmonary Embolism Diagnosis

原始筆記：[[concepts/pulmonary-embolism-diagnosis]]

> [!info] 教學式改寫草稿・待醫師覆核
> 本文沿用原稿引用與考題，未逐項重新查證；下列來源中的既有「accessed／實際查證」日期屬原稿紀錄，不代表本輪已開啟。此次僅重整與忠實改寫，不新增醫學來源。

## 先問有多懷疑PE，再選能回答問題的檢查

這篇依序走驗前機率、CTPA與右心負荷。Immobility、手術、外傷、malignancy、口服避孕藥與DVT是原風險線索；Wells／revised Geneva等工具把這些臨床資訊放進檢查前的判斷。[^1][^2]

## D-dimer與影像不是每人照同一順序

原非高機率者可先D-dimer，陰性在適當條件下排除PE、避免影像；機率非低或D-dimer陽性時，原以CTPA作第一線確診。原引2019 ESC／ERS路徑的細節、檢驗門檻與適用族群仍需醫師核對。[^2]

CTPA直接看肺動脈filling defects。急性central可有polo-mint／railway-track外觀，也可偏心與管壁成acute angle，完全阻塞可見血管擴張；慢性常貼壁成obtuse angle、管腔變窄及web／band。原敏感度83–100%、高specificity／NPV的範圍不能只用開頭「皆>90%」概括。[^1][^2]

## 找到血栓後，還有右心需要看

原軸位RV/LV>1.0提示RV enlargement，與早期死亡風險及分層相關，報告要描述。完整分層還整合sPESI、echo右心功能與心肌biomarkers，決定照護強度。Shock／hypotension的高風險情境需立即評估，原列考慮reperfusion／thrombolysis，並非只靠CT比值決定。[^2]

## 平片與V/Q各有位置，正常胸片不是排除證據

CXR可能正常或只有非特異atelectasis；Hampton hump是pleural-based wedge consolidation、與infarction相連，Westermark是局部oligemia，Fleischner sign是PA擴張。它們敏感度低，胸片主要也在找其他原因。[^1]

原在contrast禁忌如腎功能問題／過敏，或年輕、孕婦希望降低特定輻射負擔時列V/Q作替代，正常perfusion可支持排除。選哪個需個別條件，不能把所有腎功能不全都寫成CT禁忌。確診後原主要治療抗凝，療程依暫時誘因、持續風險／癌症調整。回顧時從機率到血管，再到右心及臨床強度，才完成原路徑。[^2]

## 待核對區

- 原開頭CTPA敏感度／特異度均>90%，正文卻列83–100%敏感度，需核對設備與研究母群。

- 原D-dimer排除、腎功能不全／孕期V/Q選擇及2019處置路徑不等於全族群無條件規則；未本輪更新指南。原Dataview查詢中的相對wikilink逐字保留。

### 參考來源
[^1]: Adam: Grainger & Allison's Diagnostic Radiology, 5th ed. Chapter 20.
[^2]: **Tier 1** Konstantinides SV, Meyer G, Becattini C, et al. *2019 ESC Guidelines for the diagnosis and management of acute pulmonary embolism developed in collaboration with the European Respiratory Society (ERS).* Eur Heart J 2020;41(4):543-603（據 PubMed，DOI [10.1093/eurheartj/ehz405](https://doi.org/10.1093/eurheartj/ehz405)；實際查證 accessed 2026-07-04）——ESC/ERS 急性肺栓塞診療指引，涵蓋驗前機率評分、D-dimer、CTPA/V-Q 診斷路徑、RV/LV 比等右心負荷評估與危險分層、抗凝與再灌流治療。原「教科書章節」單一弱來源已由本次 DOI Tier 1 指引查核升級。

## 考題
```dataview
TABLE WITHOUT ID
  file.link AS 題目,
  answer AS 答案
FROM "vault/cards"
WHERE contains(concepts, [[pulmonary-embolism-diagnosis]])
SORT file.name ASC
```
