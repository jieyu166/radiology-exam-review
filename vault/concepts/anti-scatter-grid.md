---
concepts:
  - anti-scatter-grid
name: Anti-scatter grid
subspecialty:
  - Physics
aliases:
  - grid
  - antiscatter grid
  - Bucky grid
  - grid ratio
  - Bucky factor
  - grid cutoff
  - 防散射濾線柵
  - 濾線柵
dateRev: 2026-12-12
---

# anti-scatter-grid

**濾線柵（anti-scatter grid）放在病人與偵檢器之間，用鉛條擋掉主要由 Compton 效應產生的散射線來提升對比；代價是需要更多入射曝露（Bucky factor），所以「用 grid」＝對比較好、病人劑量較高，不是減劑量。Grid ratio（鉛條高 / 鉛條間距）越高，吸收散射越多、對比越好，但病人劑量越高，也越容易發生 grid cutoff。** 判讀分水嶺：比較 12:1 與 8:1 → 12:1 對比較好、劑量較高、散射穿透較少；小兒透視要減劑量 → 可移除 grid，而不是加 grid。

## Summary
- **用途與位置**：grid 位在病人與偵檢器之間，以平行的高衰減條（如鉛）與低衰減間隔（碳纖維或有機間隔）組成，減少抵達偵檢器的散射線並提升對比；散射在較厚的病人與較大視野時增加，因此在這些情境更有用。[^1]
- **Grid ratio**：鉛條高度與間隔寬度之比；放射攝影常見 8–12；Radiopaedia 的對應是 5:1 用於 20–40 kVp（乳房攝影）、8:1 用於 70–90 kVp、12:1 用於 >90 kVp。比值越高散射消除越有效，但更貴且需要更高劑量。[^2][^1]
- **Bucky factor**：入射到 grid 的輻射 / 穿透的輻射，反映使用 grid 後為維持影像品質所需增加的曝露；隨 grid ratio 與 kVp 上升。Core Radiology 寫典型值 5–10（例：mAs 由 40 增加到 200），Radiopaedia 則寫 3–5；兩書數字不同，並列保留。[^2][^3][^4]
- **一次輻射通過率**：約 70% 的 primary 輻射穿過 grid（Core Radiology）；理想的 grid 應 100% 通過 primary 並擋掉全部散射。[^2][^1]
- **對比改善因子 K**：有 grid 的對比 / 無 grid 的對比，約 2–4；取決於 grid ratio 與鉛含量。[^1]
- **Grid cutoff**：grid 使用不當（尤其平行 grid 在短 SID）造成 primary 束被鉛條「切掉」，表現為整體光學密度降低或左右不均；平行 grid 發生 cutoff 的距離＝SID / grid ratio；交叉 grid 需把 primary 束對準中心與角度。[^5]
- **何時不用**：Core Radiology 寫四肢攝影不用 grid（骨的有效原子序高且不厚）；Radiopaedia 則寫一般用於解剖厚度 >10 cm（腹部、顱骨、脊椎、顯影劑檢查等）；小兒透視移除 grid 可降低劑量，代價是散射增加。[^2][^6][^1]
- **數位攝影的細節**：一項以成人與小兒 phantom 的研究指出，在數位攝影用 grid 時，不一定需要把曝露量補到 Bucky factor 所預測的程度；成人 phantom（10:1，80 kVp）Bucky factor 為 5.87，小兒 phantom（6:1，60 kVp）為 3.04；屬單一 phantom 實驗，作者表示需臨床影像驗證。[^7]
- **為什麼數位攝影不必照 Bucky factor 補劑量**：screen-film 的光學密度會隨 grid 吸收而下降，所以補劑量是必要的；數位攝影的影像亮度與劑量無關，關鍵改看 SNR。該研究以 SNR 改善因子（SIF）評估：成人 phantom（200 mm、80 kVp）SIF 1.54，小兒 phantom（100 mm、60 kVp）SIF 1.09；視覺評分顯示成人 phantom 降劑量 ≤36% 仍與無 grid 相當或較佳，小兒 phantom 在相同劑量下與無 grid 大致相當、降 11% 就變差。[^7]
- **Grid 線假影**：數位系統的 grid 線可因 aliasing 形成 moiré 圖樣，需要 grid 線移除處理；乳房攝影的往復式 grid 若在曝露中沒有移動（曝露時間很短或往復馬達故障），會看到 grid 線，grid 假影也可能被「校正」進增益校正檔而出現在之後每一張影像。[^7][^10]

## 放射科醫師影像判讀重點
### 12:1 與 8:1 grid 的比較（本題考點）
| 項目 | 12:1 相對於 8:1 | 依據 |
| --- | --- | --- |
| 散射吸收（到偵檢器的散射） | 較多被擋，散射穿透較少 | 比值越高散射消除越有效[^1] |
| 對比 | 較好 | 提高 grid ratio 提升對比改善因子[^1][^2] |
| 病人曝露 | 較高 | 更高 grid ratio 需要較高劑量；Bucky factor 隨 grid ratio 上升[^1][^3] |
| 對偏心／距離的容許度 | 較差（較易 cutoff；推論） | Radiopaedia 的平行 grid cutoff 距離公式＝SID / grid ratio，比值越大距離越短；「lateral decentering」的明確敘述本次未在已讀來源中找到，屬依公式的推論[^5] |

### 陷阱與報告要點
> [!warning] 「用 grid 能降低病人劑量」是錯的
> Grid 吸收散射並提升對比，但為維持影像品質需增加曝露（Bucky factor），故病人劑量增加；小兒透視要減劑量時反而是移除 grid（同時降低 frame rate、拉長 SSD、避免電子放大）。[^3][^6]

> [!note] 小兒透視的其他降劑量手段（2021-372 其餘選項）
> STATdx 的介入放射安全 topic 列出：用脈衝透視並採最低可行 frame rate（frame rate 越低劑量越低）、盡量拉大射源到病人的距離（升高檢查台）、病人盡量靠近偵檢器、限制放大（幾何與電子放大通常都增加劑量，電子放大增加的程度較幾何放大小）、準直；該 topic 未提到 grid。[^9]

> [!warning] 「用 grid 必增加劑量」有文獻分歧
> Core Radiology 與 Radiopaedia 以 Bucky factor 說明 grid 增加曝露，2021-372 的答案也以此為前提；但 Kawashima 2023 的 phantom 研究主張數位攝影用 grid 不必增加劑量，成人腹部甚至可降劑量。兩者並列：考試答案依前者，臨床協定可參考後者，但後者尚待臨床影像驗證。[^2][^3][^7]

> [!note] 辨識 grid cutoff
> 比較影像兩側的骨細節（如 AP 直立胸部兩側肩帶），若有差異且整體偏白，要想到 grid cutoff；問題幾乎只見於固定（stationary）grid，檯面與立架多用 oscillating grid。[^5]

## 臨床重點（5 句）
1. Grid 的取捨是「對比 vs 劑量」：使用 grid 提升對比，但要增加曝露，因此在兒童與較薄部位，需評估是否真的需要。[^1][^6]
2. 小兒透視時，移除 grid、降低脈衝透視 frame rate、拉長 source-to-skin 距離、增加濾過、避免放大模式都是降低劑量的方法；放大模式與 grid 則會增加劑量。[^6]
3. 散射線與被曝體積、病人厚度與 kV 皆有關；kV 升高散射增加（Compton 效應為主），因此高 kV 需要較高的 grid ratio。[^2][^1]
4. 乳房攝影使用低 kV 與較低比值的 grid，Core Radiology 寫 5:1、Bucky factor 約 2，Radiopaedia 則寫 4:1；兩書不同，並列保留。[^8][^1]
5. 數位攝影下，Bucky factor 預估的曝露補償可能高估；但該結論來自 phantom，臨床上仍應依檢查部位、病人大小與單位協定決定是否使用 grid。[^7]

### 參考來源
[^1]: **Tier 2** Goel A. Grids. Radiopaedia, rID-30312, DOI 10.53347/rID-30312（頁面全文已讀，實際查證 accessed 2026-12-12；最後修訂日期頁面未取得）：grid 構造、grid ratio 與 kVp 對應、Bucky factor、對比改善因子、類型與使用部位。
[^2]: **Tier 1** Core Radiology 2nd ed.「Ob, NM, Physics」冊, Physics 章「Scatter and grids」, 書頁標示 p.1205（本機教科書 PDF，pdftotext 已讀，實際查證 accessed 2026-12-12；版權年與出版社資訊 PDF 抽取文字中未取得）：grid ratio 8–12、Bucky factor、約 70% primary 通過、四肢不用 grid、kV 與散射。
[^3]: **Tier 2** Vajuhudeen Z. Bucky factor. Radiopaedia, rID-79871, DOI 10.53347/rID-79871（頁面全文已讀，實際查證 accessed 2026-12-12；最後修訂日期頁面未取得）：Bucky factor 反映使用 grid 所需增加的曝露，隨 kVp 與 grid ratio 改變。
[^4]: 同 [^1] 與 [^2]（Bucky factor 數值 3–5 與 5–10 的並列來源）。
[^5]: **Tier 2** Murphy A, Silverstone L, Glick Y, et al. Grid cut-off. Radiopaedia, rID-54189, DOI 10.53347/rID-54189（頁面全文已讀，實際查證 accessed 2026-12-12；最後修訂日期頁面未取得）：cutoff 成因、距離公式、辨識。
[^6]: **Tier 1** Core Radiology 2nd ed.「Ob, NM, Physics」冊, Physics 章「Effects of fluoroscopy techniques on dose」, 書頁標示 p.1209（本機教科書 PDF，已讀，accessed 2026-12-12）：移除 grid 降低劑量（小兒）、SSD、濾過、放大。
[^7]: **Tier 1** Kawashima H, Ichikawa K, Kitao A, et al. Radiation dose considerations in digital radiography with an anti-scatter grid: A study using adult and pediatric phantoms. J Appl Clin Med Phys 2023;24(9):e14081. DOI 10.1002/acm2.14081（PMID 37491809；PMC10476983 全文經 PubMed MCP 逐段讀完（Introduction 至 Conclusion）；實際查證 accessed 2026-12-12）：Bucky factor 與 SIF 實測、數位與 screen-film 的差異、降劑量的視覺評分、grid 線 aliasing／moiré 與研究限制。
[^8]: **Tier 1** Core Radiology 2nd ed.「Ob, NM, Physics」冊, Physics 章「Mammography image quality」段（5:1 grid、Bucky factor 約 2；本機教科書 PDF，已讀，書頁標示 accessed 2026-12-12 未逐頁核對）。
[^9]: **Tier 1** Davis C, Wible BC. Radiation Safety. STATdx（Interventional Radiology／Procedures／General Principles）, Last updated 06/28/22（app.statdx.com 頁面全文已讀，實際查證 accessed 2026-12-12；STATdx 無 grid 專題 topic）：透視降劑量方法（frame rate、射源距離、偵檢器距離、放大、準直）。
[^10]: **Tier 1** Berg WA, Andre MP, Winkler NS. Artifacts: Mammography and Tomosynthesis. STATdx（Breast／Special Topics／Artifacts）, Last updated 09/17/26（app.statdx.com 頁面中與 grid 有關的段落與圖說已讀，全文其餘段落未逐段讀；實際查證 accessed 2026-12-12）：Bucky 未移動造成 grid 線、grid 假影被校正進增益校正檔。

## 題目
> [!question]- 12:1 與 8:1 的 grid 相比，哪一項是正確的？
> 12:1 的對比較好；同時它吸收的散射較多（到偵檢器的散射較低）、病人曝露較高，也較容易發生 cutoff。[^1][^2][^3][^5]

> [!question]- 小兒透視時，使用 anti-scatter grid 能否降低病人劑量？
> 不能；grid 提升對比但需增加曝露，病人劑量上升。要降低劑量應降低脈衝透視 frame rate、拉遠檯面離射源（增加 SSD）、避免電子放大，並可移除 grid。[^3][^6]

> [!question]- 乳房攝影影像出現細密的斜向 grid 線，可能原因？
> 往復式 grid（Bucky）在曝露期間沒有移動，例如曝露時間很短或往復馬達故障；正常曝露時 grid 移動會把 grid 線模糊掉。[^10]

> [!question]- 什麼是 Bucky factor？
> 入射到 grid 的輻射與穿透輻射的比值，代表使用 grid 後為維持影像品質需增加的曝露倍數；隨 grid ratio 與 kVp 增加。典型值 Core Radiology 寫 5–10、Radiopaedia 寫 3–5。[^3][^2][^1]

## 考題
```dataview
list from #交換 where contains(concepts, "anti-scatter-grid")
```
