---
source_concept: fluoroscopy-radiation-safety
source_sha256: dbb02731e97df24f81e4c1210b813e2b16c7719df29d8585b6b64b7fdc9d7a33
publish: false
review_status: needs-physician-review
name: Fluoroscopy / C-arm Radiation Safety
subspecialty:
  - Physics
  - IR
---

# Fluoroscopy / C-arm Radiation Safety

原始概念：[[concepts/fluoroscopy-radiation-safety]]

> [!warning] 教學改寫草稿・待醫師覆核
> 本次沿用原稿引用，未逐項重新查證。下方來源文字所載的既往查證日期屬原稿記錄，不代表本次重新讀過來源。只借用先建立問題、再逐步解釋的教學方法，不將醫學內容歸於李宏毅。

## 先分開病人皮膚劑量與操作者散射暴露

透視防護先問曝光用了多久、每秒拍多少，再看射源—皮膚—接收器幾何，以及人員與病人的相對位置。這四層相互影響；原稿的水槍比喻只能提醒避開入射側，真正散射來源在病人，不能理解成散射全從 X 光管直接發出。[^1][^2]

## 少拍幀數，並善用已取得的影像

原稿以低 frame rate pulsed fluoroscopy 降低單位時間曝光，重點是降低每秒幀數，而非只切換為「脈衝」。單純脈衝可能提高 tube current 維持 SNR，所以要一起看每幀設定與所需畫面更新率。縮短總透視時間、last-image-hold 與 fluoro-loop 回放，則避免為同一資訊持續曝光。[^1][^2][^4][^6]

## 幾何分成兩段，才不會把方向記反

接收器／image intensifier 靠近病人，縮短 air gap；原引用示 10→1 cm 時病人劑量降至 78%。射源到皮膚距離則是另一段，原研究 51→65 cm 時劑量降至 62%。這兩個百分比是原條件下的例子，不是所有設備的固定換算。[^2][^4]

放大模式與較大照野的劑量影響須結合設備設定；原稿提醒避免不必要放大、大照野，並在放大時讓接收器靠近病人。適當準直減少照野與散射，但原文也指出過度準直在特定系統條件下可能反增劑量；不能把「越小越好」寫成無條件規則。DAP／air kerma–area product 則在原引用中對射源距離不變，與單點皮膚劑量不是同一量。[^1][^2][^4]

## 操作者：從入射側與距離規劃站位

原稿指出病人的 X 光入射側散射較多；將管球置於床下、接收器在上可降低人員暴露，側位投影時站接收器側。倒置到管球在上時頭頸暴露增加。遠離作為散射源的病人，原文用距離平方反比理解劑量下降；再搭配鉛衣、甲狀腺護蓋、含鉛眼鏡、懸吊鉛屏及床側鉛簾，落實 ALARA。[^1][^2]

## 濾片與 grid 的功能不同

Beam filtration 移除低能光子，原來源通常支持降低皮膚劑量。Anti-scatter grid 則在病人與接收器間攔截散射以提升對比，但需增加入射曝光維持 SNR，原題以 Bucky factor 解釋。小兒在適合條件下移除 grid，原稿報告可降半以上；1 歲兒由連續改 7.5 fps 並移 grid 的聯合例子降低 87%，不能把全部效益歸給單一動作。[^2][^3][^4][^6]

## 皮膚效應：保留劑量區間及時間

原摘要以 peak skin dose 分列：2–5 Gy 暫時紅斑與脫毛；5–10 Gy 持續紅斑／永久部分脫毛；10–15 Gy 乾／濕性脫屑與微血管擴張；>15 Gy 真皮壞死、可能需手術。原文寫明顯變化約一個月後顯現。這是來源表格摘要，並非每個人到該劑量便必然有同一反應。[^5]

## 待核對：原稿已有方向相反及設備依賴的敘述

原技術段寫「拉長 source-skin distance 反而增加皮膚劑量」，但 Summary、[^2] 與 [^4] 的數字都寫拉長可降低，須由醫師／物理師核對並修正原稿。放大與大視野、過度準直、低幀率效果均須明確限定設備與自動曝控條件；皮膚效應區間及時間也不宜作硬閾值。2018-352 官方 A（maximize filters）與通常濾片減劑量的原警示矛盾保留，未替官方改答案。[^7] 原已標 snippet／403、未讀全文，本次也未升級為已查證。

## 回顧

先減少不必要的時間與幀數，再分別調整射源—皮膚及皮膚—接收器距離。人員防護回到病人散射、站位、距離與屏蔽，題目答案疑義則和物理敘述分開保留。[^1][^2][^4]

## 原有考點（原樣保留）

原考點保留供比對；若與上方待核對區相關，仍待醫師與原始來源覆核。

> [!note] 考點：C 臂血管介入,何者可降低工作人員劑量?
> **降低透視 frame rate**。C 臂倒置時應站影像接收器側（非 X 光管側）、勿拉長 source-detector air gap、勿用過大視野。[^1]

> [!warning] 2018-352 官方答案標示為A，但物理上存疑
> 官方題目「下列何者『非』降低病人劑量」答案標示A（Maximize the use of filters）。惟增加濾片（beam filtration）通常『會』降低病人劑量，故A作為「非降低劑量」之答案於物理上有爭議；B（減少幾何放大）、C（盡量準直）、D（盡量降低攝影張數/frame rate）皆明確可降劑量。暫依官方標示記A，建議醫師對照原始考卷與Practical Neuroangiography p107確認。

## 原有參考來源（原樣保留）

[^1]: 透視輻射防護標準物理：Bushberg JT, et al. *The Essential Physics of Medical Imaging* 3rd ed., p.309（官方 2016 詳解所引）＋ ICRP/NCRP 職業劑量原則。本次以 Radiopaedia *Fluoroscopy* 確認基本構造,**操作者劑量細節以 Bushberg 為據**：脈衝/降 frame rate 減劑量;散射主要來自病人入射（X 光管）側 → 站影像接收器側;II 貼近病人（縮短 air gap）;放大/大視野增劑量;距離平方反比、準直、屏蔽。
[^2]: Bushberg JT et al. *The Essential Physics of Medical Imaging*, 3rd Ed., Lippincott Williams & Wilkins, 2011, p.309-310（2018 交換考題詳解 p.255 引用；Tier 2 教科書）。降低病人劑量：使用低畫面更新率之脈衝式透視（low frame rate pulsed fluoroscopy）；縮短X光管至病人皮膚距離會『增加』皮膚劑量（應拉長）；放大功能應『縮短』影像接收器與病人距離；X光濾片（beam filtration）應使用以減少低能量光子劑量（非避免）。
[^3]: *Practical Neuroangiography*, 2nd Edition, p.107（2018 交換考題詳解 p.262 引用；Tier 2 教科書）。血管攝影降低病人劑量方法含減少幾何放大、盡量準直、降低攝影張數(frame rate)、適當使用濾片。官方標示「Maximize the use of filters」為「非降低劑量」之答案，惟濾片通常降低病人劑量，此標示物理上存疑，待醫師確認。
[^4]: **Tier 1（全文）** Hernanz-Schulman M, Goske MJ, Bercha IH, Strauss KJ. *Pause and Pulse: Ten Steps That Help Manage Radiation Dose During Pediatric Fluoroscopy.* AJR Am J Roentgenol 2011;197(2):475-481（DOI [10.2214/AJR.10.6122](https://doi.org/10.2214/AJR.10.6122)；全文實讀 accessed 2026-07-12）——DAP/air kerma–area product 隨與射源距離不變；pulsed fluoroscopy 之減劑量來自「降低每秒幀數」而非脈衝本身（單純脈衝會拉高 tube current 維持 SNR）；小兒移除 anti-scatter grid 使病人劑量降半以上（連續→7.5 fps 併移 grid，1 歲兒降 87%）；拉長 source-skin distance（51→65 cm 降至 62%）、縮短 air gap（10→1 cm 降至 78%）皆降病人劑量；過度準直反增劑量。
[^5]: **Tier 1（全文 Table 1）** Balter S, Hopewell JW, Miller DL, Wagner LK, Zelefsky MJ. *Fluoroscopically Guided Interventional Procedures: A Review of Radiation Effects on Patients' Skin and Hair.* Radiology 2010;254(2):326-341（DOI [10.1148/radiol.2542082312](https://doi.org/10.1148/radiol.2542082312)，PMID 20093507；Table 1 全文實讀 accessed 2026-07-12）——皮膚確定性效應閾值（peak skin dose）：2–5 Gy 暫時性紅斑＋脫毛、5–10 Gy 持續紅斑/永久部分脫毛、10–15 Gy 乾/濕性脫屑＋微血管擴張、>15 Gy 真皮壞死需手術；明顯變化約於照後 1 個月顯現。
[^6]: **Tier 1（摘要）** Mahesh M. *Fluoroscopy: Patient Radiation Exposure Issues.* RadioGraphics 2001;21(4):1033-1045（DOI [10.1148/radiographics.21.4.g01jl271033](https://doi.org/10.1148/radiographics.21.4.g01jl271033)，PMID 11452079；摘要 accessed 2026-07-12）——降皮膚劑量技術含 intermittent exposure、grid removal、last image hold、dose spreading、beam filtration、pulsed fluoroscopy。
[^7]: **Radiopaedia（snippet/403，未實讀全文）** *Fluoroscopy*. Radiopaedia.org（rID 未取得，WebFetch 403；accessed 2026-07-12）——pulsed fluoroscopy 作減劑量、flat panel detector 漸取代 image intensifier。

## 原有題目（原樣保留）

> [!question]- 執行血管攝影診療時，下列何種機器設定可降低病人所接受到之劑量? (2018-344)
> **使用低畫面更新率之脈衝式透視攝影模式 (low frame rate pulsed fluoroscopy)（A）**——直接減少單位時間曝光。縮短X光管到病人皮膚距離會增加皮膚劑量(B錯)、放大時應縮短接收器與病人距離(C錯)、應使用X光濾片減低能光子劑量(D錯)。[^2]

> [!question]- Which of the followings is not reducing radiation exposure of the patient during angiography? (2018-352)
> **Maximize the use of filters（A，官方標示）**——⚠️惟增加濾片通常會降低病人劑量，此答案物理上存疑，見上方warning。Minimize geometric magnification(B)、collimate(C)、keep filming rates low(D)皆明確降低劑量。[^3]

> [!question]- 在執行小兒 Fluoroscopy 時，必須特別注意輻射劑量的控制。下列哪項措施無法減少暴露於病人的輻射劑量？ (2021-372)
> **A（使用 anti-scatter grids）**——鉛柵置於病人與偵測器之間以攔阻散射、提升影像對比，代價是必須提高入射劑量以維持 SNR（Bucky factor），因此反而『增加』病人劑量，無法減劑量。降低 pulsed fluoroscopy frame rate（B，少照少劑量）、檢查台盡量遠離射源（C，拉長 source 距離降入射皮膚劑量）、不使用 electronic magnification（D，放大會增劑量）皆能降低病人劑量。

> [!question]- While performing interventional radiology procedures, the x-ray tubes ___ the table have low operator doses, and it is recommended that operators stand at the ___ side for lateral projections. (2021-108)
> **C（under; image receptor）**——散射線主要來自病人入射（X 光管）側，故將 X 光管置於檢查床下方可降低操作者劑量；側位投影時操作者應站在影像接收器側，避開 X 光管側（該側散射強度大增）。

## 考題

```dataview
list from #交換 where contains(concepts, "fluoroscopy-radiation-safety")
```
