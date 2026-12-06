---
source_concept: color-vs-power-doppler
source_sha256: cf6a5dcd7e1c4c10ee35d22b228b0671daf890ff25dd3ee729b9efe1edbeab3c
publish: false
review_status: needs-physician-review
name: Color Doppler vs Power Doppler
subspecialty:
  - US
  - Physics
---

# Color Doppler vs Power Doppler

原始概念：[[concepts/color-vs-power-doppler]]

> [!warning] 教學改寫草稿・待醫師覆核
> 本次沿用原稿引用，未逐項重新查證。下方來源文字所載的既往查證日期屬原稿記錄，不代表本次重新讀過來源。只借用先建立問題、再逐步解釋的教學方法，不將醫學內容歸於李宏毅。

## 先問你要看的是「有沒有訊號」，還是「流向與相對流速」

Color 與 power Doppler 不只是換顏色。Color 編碼平均頻移的估計；power 編碼 integrated Doppler power，原稿也用振幅描述。要找慢、小流量訊號時偏向 power，要辨認方向及相對速度時偏向 color。[^1][^3]

## 第一步：把編碼方式與顯示結果接起來

| 問題 | Color Doppler | 傳統 Power Doppler |
|---|---|---|
| 編碼 | 平均頻移，與速度及角度相關 | 訊號 power／振幅 |
| 提供什麼 | 方向與相對流速資訊 | 訊號存在與強弱，原稿不提供流向 |
| 慢流 | 可偵測，但原稿列 power 更敏感 | 對慢流、小血管及低量訊號較敏感 |
| 高流速假影 | 可 aliasing | 原稿列不 aliasing |
| 運動干擾 | 相對較少 | 容易 flash artifact |

原始研究以擴大動態範圍解釋 power 的敏感度優勢，並稱其「相對」角度無關。原稿多處將此縮寫成完全角度無關，兩種語氣不能不加區別。[^1][^2][^3]

## 第二步：依檢查問題選模式，然後調參數

原稿列器官灌注、早期睪丸扭轉的殘餘血流、小血管與腫瘤新生血管，作 power 的慢流應用；狹窄、分流方向及動靜脈判別則需要 color 的方向／流速資訊。模式不是設定的終點，frequency、gain、wall filter 與 scale／PRF 都需調整，尤其在區分慢流血管通暢或血栓時。[^1][^2]

呼吸、搏動與探頭移動可造成 power 的 flash，故需穩定探頭及適當設定。沒有調整慢流條件前，不能只由缺少彩色訊號推定沒有血流。[^2]

## 第三步：假影不全是廢訊號，但必須認得它

Aliasing 可提示狹窄或 AVF 的高速噴流；粗糙強反射介面後的 twinkle 混色，有助辨認腎結石或其他結石晶體。原稿用不典型 spectral waveform 協助辨識 color／power 假影，提醒不要把每塊顏色都當成真血流。[^2]

## 回顧：考題把兩種編碼交換，就是關鍵錯誤

Color 用平均頻移，power 用訊號 power；不能反過來。原題另列兩者對快流同樣敏感、power 對慢流較敏感，以及 power 與血球密度／血流量相關，這些原題敘述保留供比對，但不將 power 值直接當定量流量。[^1][^3][^4]

## 待核對：相對角度依賴與來源存取限制

原正文及考題寫 power「不依賴角度」，原始研究摘要記錄則寫「相對角度無關」；應回到量測條件核對，不把優勢改寫成任意角度都不受影響。原稿以「不典型頻譜」查證假影，也不宜當所有訊號的一步完美判別法。[^2][^3]

原 [^4] 明確記錄 Radiopaedia 正文受同意牆阻擋、未實讀全文；本輪仍保留此限制，未將其升格為已讀來源。[^4]

## 原有考點（原樣保留）

原考點保留供比對；若與上方待核對區相關，仍待醫師與原始來源覆核。

> [!note] 考點：關於 color Doppler 與 power Doppler 之比較，何者錯誤？
> **「Power Doppler 對都卜勒角度依賴性增加」為錯誤**——Power Doppler 實際上『不依賴』角度（independent of angle），此為其優勢之一，使其對慢血流更敏感。其餘敘述（power Doppler 以振幅編碼、color Doppler 可判斷流向且較不受移動干擾、color Doppler 依平均頻移編碼）皆正確。[^1][^2]

## 原有參考來源（原樣保留）

[^1]: 官方 2020 詳解（題目所引，General and Vascular Ultrasound Case Review Series, 2nd ed., Middleton, p.90）——Power Doppler 以振幅編碼、不依賴角度、對慢血流敏感、以 flash artifact 為代價；Color Doppler 依平均頻移（與流速相關）、可判流向、較不受移動干擾。與 [^2] 一致。
[^2]: **Tier 1** Rubens DJ, Bhatt S, Nedelka S, Cullinan J. *Doppler artifacts and pitfalls*. Radiol Clin North Am 2006;44(6):805-835（據 PubMed，DOI [10.1016/j.rcl.2006.10.014](https://doi.org/10.1016/j.rcl.2006.10.014)，實際查證 accessed 2026-07-03）——需理解產生 Doppler 訊號之因素（血流/運動/假影）；**color 或 power Doppler 假影可由不典型頻譜波形查證**；**aliasing（快速偵測狹窄/AVF）與 twinkle artifact（辨識腎結石/晶體）為極有用之診斷假影**；須注意 **frequency、gain、filter、scale** 等技術參數，才能正確判斷血管通暢或血栓（尤其慢流血管）。原「官方詳解／Radiopaedia only」弱來源已由本次 Tier 1 綜述查核升級。
[^3]: **Tier 1（一手出處）** Rubin JM, Bude RO, Carson PL, Bree RL, Adler RS. *Power Doppler US: a potentially useful alternative to mean frequency-based color Doppler US.* Radiology 1994;190(3):853-856（DOI [10.1148/radiology.190.3.8115639](https://doi.org/10.1148/radiology.190.3.8115639)，PMID 8115639；PubMed 摘要實際查證 accessed 2026-07-12）——power Doppler「振幅／integrated Doppler power」對比 color Doppler「平均頻移估計」之**原始出處**：明列 power Doppler **不 aliasing、相對角度無關**、藉擴大動態範圍提升敏感度、對慢/小流量血流優於 color Doppler。
[^4]: **Radiopaedia**（rID/DOI 經搜尋確認；正文受 Terms-of-Use 同意牆，未實讀全文）Kitamura F, Agolah D, Haouimi A, et al. *Power Doppler*. Radiopaedia.org, rID 30430, DOI [10.53347/rID-30430](https://doi.org/10.53347/rID-30430)（accessed 2026-07-12）——振幅編碼、angle/direction independent、無 aliasing、慢流敏感、無方向、易 flash artifact。

## 原有題目（原樣保留）

> [!question]- Comparison of color Doppler with power Doppler, which of the following statement is wrong? (2020-419)
> **「Power Doppler 對都卜勒角度依賴性增加」為錯誤**——Power Doppler 實為不依賴角度（independent of angle）。[^1][^2]

> [!question]- Which of the following statements about the advantages of color and power Doppler is not true? (2022-416)
> **「Power Doppler is more affected by Doppler angle（能量都卜勒較受角度影響）」為錯誤**——能量都卜勒以訊號振幅編碼，**不依賴都卜勒角度（angle-independent）**、無 aliasing，這正是其對慢/低流敏感的原因。正確敘述：彩色都卜勒可判斷血流方向、可反映相對流速（依平均頻移編碼）；能量都卜勒與血流量（血球密度）相關。[^1][^2]

> [!question]- Which one of the following descriptions about Power and color doppler is not true? (2021-104)
> **A（color uses amount of signal; power uses frequency）**——敘述反了：color Doppler 以平均頻移（mean frequency shift）編碼、power Doppler 以訊號振幅（amount of signal/power）編碼。B（power 與 color 對快流同樣敏感，但 power 對慢流更敏感）、C（color 相對 power 的優勢在提供血流方向資訊）、D（power Doppler 有假影，如 flash artifact）皆正確。[^3][^4]

## 考題

```dataview
list from #交換 where contains(concepts, "color-vs-power-doppler")
```
