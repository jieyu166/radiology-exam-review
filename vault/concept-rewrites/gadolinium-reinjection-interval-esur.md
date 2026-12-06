---
source_concept: gadolinium-reinjection-interval-esur
source_sha256: 8216815c8140046649e551b9783f337c56515079d7b0ece899c9518256548c87
publish: false
review_status: needs-physician-review
name: Gadolinium Re-injection Interval (ESUR / NSF risk)
subspecialty:
  - Physics
---

# Gadolinium Re-injection Interval (ESUR / NSF risk)

原始概念：[[concepts/gadolinium-reinjection-interval-esur]]

> [!warning] 教學改寫草稿・待醫師覆核
> 本次沿用原稿引用，未逐項重新查證。下方來源文字所載的既往查證日期屬原稿記錄，不代表本次重新讀過來源。只借用先建立問題、再逐步解釋的教學方法，不將醫學內容歸於李宏毅。

## 先找腎功能，再讀原指引的間隔

這篇是兩次 GBCA 注射間隔的考題筆記。原來源的學習路線先分腎功能，再看釓的廓清與 NSF 風險；不能把同一時間間隔套給所有人，也不能套到碘對比劑。[^1][^2]

## 原稿的兩個時間數字

| 原 ESUR 摘錄條件 | 原文所列間隔 |
| --- | --- |
| eGFR >30 mL/min/1.73 m² | 至少 4 小時 |
| eGFR <30 mL/min/1.73 m² 或透析 | 至少 7 天 |

原 2022-384 因指定低於 30，答案為 7 days／D。原選項匯入時曾合併成單一字串的警示也保留，不能用格式修復代替官方題目核對。[^1]

## 為何腎功能差要另立一組？

原稿以腎廓清慢、釓滯留較久及重複暴露解釋拉長間隔。NSF 幾乎僅見腎功能不全且與 GBCA 相關；原分組將 gadodiamide、gadopentetate、gadoversetamide 等 Group I linear 列高風險，macrocyclic／Group II 列極低風險。2008 年後預防指引使病例大幅下降，是原來源的歷史背景。[^2]

## 將時間表放回檢查必要性

原文對 eGFR <30 或 AKI 的流程是先評估可否非釓檢查，若確需增強 MRI，再選低風險製劑、最低有效劑量並盡量拉開重複檢查間隔。這裡保留原稿思路，不將「7 天」改成任何急迫情境都不可逾越的延誤規則。[^1][^2]

## 待核對：單位、邊界與指引版本

原題寫 eGFR「30 ml/sec」，與正文 mL/min/1.73 m² 不一致；原題保持原樣，醫師需核對正確單位。原表只寫 >30 與 <30，恰為 30 的分組未說明，不能自行填入。ESUR 網頁摘錄未列完整版本與急迫檢查例外，且 Group II 與 macrocyclic 不能視為完全相同分類；本次未重新讀最新版，故 4 小時／7 天只標為原題所依資料。

## 回顧

考題先看腎功能組別，再對應原文 4 小時或 7 天；臨床使用前還需核對適用版本、製劑、AKI 與檢查急迫性。[^1][^2]

## 原有參考來源（原樣保留）

[^1]: **Tier 1（官方指引原文已讀）** *ESUR Guidelines on Contrast Media — B. Renal adverse reactions*（esur-cm.org，實際查證 accessed 2026-07-05）：「There should be 4 hours between injections of gadolinium-based contrast agent」適用 eGFR ＞30 mL/min/1.73m²；「There should be 7 days between injections of gadolinium-based contrast agent」適用 eGFR ＜30 mL/min/1.73m² 或透析者。
[^2]: *Nephrogenic systemic fibrosis* 與 *Gadolinium contrast agents*. Radiopaedia.org（實際查證 accessed 2026-07-05）：NSF 幾乎僅見於腎功能不全病人且與 GBCA 使用相關；ACR 依 NSF 風險將 GBCA 分為 Group I（風險最高，多為線性製劑）／Group II（風險極低）／Group III；2008 年後施行預防性指引使 NSF 病例大幅下降。

## 原有題目（原樣保留）

> [!question]- 歐洲泌尿放射線醫學會指引建議，當病人 eGFR 小於30ml/sec 時，兩次環狀結構含釓對比劑注射應至少間隔多久時間? (2022-384)
> **7 天（D，關鍵）**——ESUR 指引：eGFR ＜30（或透析）者兩次 GBCA 注射間隔至少 7 天（對照 eGFR ＞30 者僅需 4 小時），以降低 NSF 風險。[^1]
> ⚠️ 匯入之選項退化為單一字串「2 hours 4 hours 3 days 7 days」，依 ESUR 原文正確答案為 **7 days（原題選項 D）**。

## 考題

```dataview
list from #交換 where contains(concepts, "gadolinium-reinjection-interval-esur")
```
