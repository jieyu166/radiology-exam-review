---
source_concept: digital-radiography-detectors
source_sha256: 5de4b951febed2756fe3761bab2af4ee8ed61fd8e3562e8d561c022a1e736c5b
publish: false
review_status: needs-physician-review
name: Digital Radiography Detectors (Direct vs Indirect)
subspecialty:
  - Physics
---

# Digital Radiography Detectors (Direct vs Indirect)

原始概念：[[concepts/digital-radiography-detectors]]

> [!warning] 教學改寫草稿・待醫師覆核
> 本次沿用原稿引用，未逐項重新查證。下方來源文字所載的既往查證日期屬原稿記錄，不代表本次重新讀過來源。只借用先建立問題、再逐步解釋的教學方法，不將醫學內容歸於李宏毅。

## 直接與間接，問的是中間有沒有先變成可見光

兩種平板最後都讀出電荷，差別在轉換路徑。Direct 是 X 光 → 電荷；indirect 是 X 光 → 可見光 → 電荷。原稿稱兩步與三步，是在數這條路徑的節點，真正需要記的是中間那一道可見光。[^1][^2]

## 第一步：沿訊號方向安排材料

| 類別 | 轉換層 | 後續讀出 |
|---|---|---|
| Direct conversion | 非晶硒 a-Se photoconductor，直接產生電荷 | TFT 陣列 |
| Indirect conversion | CsI／Gd₂O₂S scintillator 先發可見光，再由 a-Si photodiode 轉電荷 | TFT 陣列；原稿 CCD 系統也屬需光中介的間接系統 |

TFT 是讀出環節，不能只因看到 TFT 就判定直接或間接。CsI 的針狀結構限制光的橫向散射，所以間接系統仍能維持較佳細節。[^1][^2]

## 第二步：用轉換路徑檢查原題四種說法

「CCD 直接被 X 光照」不符合原題所指間接系統；「X 光轉可見光」描述的是間接路徑第一段；「X 光直接被讀取」不夠精確。2016-146 的 D「X 光直接轉成電荷」才對應 a-Se direct conversion。[^1][^2]

## 回顧：Direct conversion 不等於 DR 的全部

DR 包含直接與間接平板，CR 則以影像板讀取。原 2007 綜述比較 DQE、空間解析度及流程，原稿總結 DR 較 CR 有 DQE 與工作效率優勢；應保留其系統比較背景，實際表現仍依設備。判讀題目時先追能量轉換，不要把「digital」與「direct」當成同義字。[^2]

## 原有考點（原樣保留）

原考點保留供比對；若與上方待核對區相關，仍待醫師與原始來源覆核。

> [!note] 考點：直接數位偵測器的正確描述?
> **X 光光子直接轉換成電荷**（非晶硒 a-Se 光導體）後讀出。間接型才需閃爍體先轉成可見光。[^1]

## 原有參考來源（原樣保留）

[^1]: *Flat panel detector*. Radiopaedia.org（實際查證 accessed 2026-06-17）：**direct** flat panel detector＝**photoconductor layer of amorphous selenium (a-Se)** + TFT;**indirect**＝scintillator（X 光先轉可見光）+ photodiode;「X-rays converted into electrical charges, either directly or indirectly」。
[^2]: **Tier 1** Körner M, Weber CH, Wirth S, et al. *Advances in digital radiography: physical principles and system overview*. RadioGraphics 2007;27(3):675-86（據 PubMed，DOI [10.1148/rg.273065075](https://doi.org/10.1148/rg.273065075)；Review；實際查證 accessed 2026-07-04）——數位放射之物理原理與系統概觀：**間接轉換平板＝閃爍體（CsI/Gd₂O₂S）先將 X 光轉可見光、再由 a-Si photodiode+TFT 陣列讀出；直接轉換平板＝a-Se 光導體將 X 光直接轉為電荷、由 TFT 讀出**；並比較 CR 與 DR 之 DQE、空間解析度與工作流程。佐證 direct（a-Se 直接轉電荷）vs indirect（閃爍體先轉光）之核心區別。原「Radiopaedia」弱來源已由本次 RadioGraphics DOI Tier 1 查核升級。

## 考題

```dataview
list from #交換 where contains(concepts, "digital-radiography-detectors")
```
