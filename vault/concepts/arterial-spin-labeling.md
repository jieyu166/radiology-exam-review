---
concepts:
  - arterial-spin-labeling
name: Arterial Spin Labeling (ASL) MR Perfusion
subspecialty:
  - Physics
  - NR
aliases:
  - arterial spin labeling
  - arterial spin labelling
  - ASL
  - ASL perfusion
  - PCASL
  - 動脈自旋標記
dateRev: 2026-12-05
---

# arterial-spin-labeling

**ASL＝用 RF 脈衝把流入的動脈血水分子做磁性標記，當作內生性、可自由擴散的示蹤劑來量測腦血流（CBF），完全不需注射顯影劑。判讀分水嶺：CBF 定量最大的誤差來源是「動脈通過時間（arterial transit time）」——血液從標記面流到成像切面所需的時間；所以要設定標記後延遲（PASL 的 TI、CASL/PCASL 的 PLD），遇到側支循環或血流緩慢（如中風）時 CBF 可能嚴重失準。**

## Summary
- **原理**：取「標記影像」與「控制影像」，兩者靜態組織訊號相同、只差流入血液的磁化；兩者相減後剩下的訊號與 CBF 成正比。[^1][^2]
- **不需顯影劑**：非侵入、無游離輻射，適合兒童、腎功能不良、懷孕與需要多次追蹤的病人。[^1]
- **技術分類**：依標記方式分 PASL、CASL、PCASL、VS-ASL；Radiopaedia 引用的建議為 PCASL（標記效率較佳、SNR 較高）。[^1][^2]
- **主要誤差來源**：動脈通過時間；其變異是 CBF 定量最大的潛在誤差之一，CASL 對其敏感度比 PASL 小。[^2]
- **SNR 低**：標記血液訊號只占組織總訊號約 0.5–1.5%，所以建議 3T 搭配背景抑制與 3D 讀出。[^1][^2]

## 放射科醫師影像判讀重點
- **延遲時間**：在標記與擷取之間加延遲（PASL 稱 TI、CASL 稱 PLD），讓標記血液到達微血管；Radiopaedia 引用的建議為 3T PCASL 標記時間 1800 ms、70 歲以下成人 PLD 1800 ms。[^1][^2]
- **多重 PLD**：可用來估計動脈通過時間；QUIPSS II、Q2TIPS 等序列則是為了降低對通過時間的敏感度而設計。[^1][^2]
- **中風與側支循環**：血流延遲時 CBF 可能被嚴重低估；VS-ASL 理論上對通過延遲不敏感。延遲很嚴重時，ASL 的 CBF 圖反而較接近 DSC 的 MTT 或 TTP 圖。[^2]
- **場強**：高場強提高 SNR，且 T1 變長讓標記累積更多；代價是磁場不均勻的敏感度與能量沉積增加。[^2]
- **檢查順序**：ASL 要在打釓之前做，釓會縮短 T1，使標記與控制影像可量測的訊號都下降。[^1]
- **腫瘤**：腦腫瘤灌注傳統多用 DSC 的 rCBV（與腫瘤分級相關），ASL 提供不需顯影劑的 CBF 定量作為替代。[^2]
- **臨床應用**：腦血管疾病、神經腫瘤、癲癇發作期／發作間期、偏癱型偏頭痛、神經發炎、失智。[^1]
- 其他灌注技術見 [[dce-mri-perfusion]]。

## 臨床重點（5 句）
- 不用顯影劑，是腎功能不良、懷孕或兒童需要評估腦灌注時的選擇。[^1]
- 不涉及游離輻射，可多次重複追蹤同一病人的灌注變化。[^1]
- 有症狀的內頸動脈阻塞病人，多重 TI 的 ASL CBF 與 H₂¹⁵O PET 顯著相關，但 ASL 會稍微高估 CBF（Bokkers 等研究，經 Petcharunpaisan 2010 引述）。[^2]
- 灌注下降是所有缺血性中風的共同機轉，也是再中風的預測因子；急性中風常用灌注－擴散不匹配概念評估。[^2]
- 若病人同一次檢查還需要打釓，ASL 要排在注射之前完成。[^1]

### 參考來源
[^1]: Radiopaedia: *Arterial spin labeling MR perfusion*, last revised 21 Apr 2026（實際查證 accessed 2026-12-05）：不需顯影劑、內生性示蹤劑、適合兒童／腎功能不良／懷孕；PASL/CASL/PCASL/VS-ASL，建議 PCASL；3T PCASL 標記 1800 ms、<70 歲 PLD 1800 ms；多重 PLD 可估計通過時間；訊號約 0.5–1.5%、建議 3T＋背景抑制＋3D 讀出；須在打釓前擷取；臨床應用清單。
[^2]: Petcharunpaisan S, Ramalho J, Castillo M. Arterial spin labeling in neuroimaging. World J Radiol 2010;2(10):384-98. DOI 10.4329/wjr.v2.i10.384（全文已讀，PMC2999014 開放取用，accessed 2026-12-05）：CBF 定量的主要誤差來源是動脈通過時間；TI/PLD 延遲；QUIPSS II、Q2TIPS；CASL 對通過時間敏感度較 PASL 小；VS-ASL 對延遲不敏感；高場強 SNR 增加、T1 變長；SNR 低（0.5–1.5%）；與 PET 相關但稍高估。

## 題目
> [!question]- ASL 中，哪個因素最顯著影響 CBF 定量的準確度？(2024-116)
> 標記血液從標記面到成像切面的通過時間：Petcharunpaisan 2010 明確指出動脈通過時間是 CBF 定量的主要誤差來源，因此需設定 TI／PLD 並依病人調整。高場強有利但不是主要誤差來源；RF 脈衝頻率不是主因；ASL 不使用顯影劑。[^2]

## 考題
```dataview
list from #交換 where contains(concepts, "arterial-spin-labeling")
```
