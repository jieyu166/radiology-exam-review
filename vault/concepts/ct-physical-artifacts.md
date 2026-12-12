---
concepts:
  - ct-physical-artifacts
name: CT physics-based artifacts
subspecialty:
  - Physics
aliases:
  - CT artifacts
  - beam hardening
  - partial volume artifact
  - photon starvation
  - ring artifact
  - cupping artifact
  - streak artifact
  - CT 物理性假影
  - 射束硬化
  - 光子不足
dateRev: 2026-12-12
---

# ct-physical-artifacts

**CT 的「假影」是重建出的 CT 值與真實衰減係數之間的系統性差異；先看形態（條紋 streak、陰影 shading、環 ring、扭曲 distortion）再回推原因。** 判讀分水嶺：兩個緻密物體之間的暗帶（如後顱窩兩側岩骨間）＝beam hardening；肩膀等高衰減處水平條紋、雜訊大＝photon starvation；中心附近的同心環＝偵檢器校正不良（第三代掃描器）；偏離中心的高密度物體部分進入射束寬度造成陰影＝partial volume artifact；陰影或條紋隨病人動作出現＝motion。Streak 是「外觀描述」，不是單一原因。

> 與 [[cardiac-ct-artifacts]] 的分工：本卡講 CT 通用的物理、病人與機器來源假影；心臟 CT 的專屬假影見該卡。

## Summary
- **定義**：CT 假影指重建影像的 CT 值與物體真實衰減係數之間的任何系統性差異；因為影像由約百萬個獨立偵檢器量測重建，任一量測誤差都會反映到影像。[^1]
- **形態分類**：streaking（通常來自單一量測的不一致）、shading（一群通道或視角逐漸偏離真值）、rings（個別偵檢器校正誤差）、distortion（螺旋重建所致）。[^1]
- **四大來源**：physics-based（物理過程）、patient-based（動作、金屬）、scanner-based（機器缺陷）、helical 與 multisection 重建造成的假影。[^1]
- **Beam hardening**：多色 X 光束通過物體時低能光子被優先吸收，平均能量上升；產生 cupping（均質圓柱中央 CT 值偏低的杯狀剖面）以及緻密物體之間的暗帶／條紋；骨區與含對比劑的掃描都可發生。[^1][^2]
- **Beam hardening 的修正**：濾片（預先硬化、bowtie 濾片）、校正（calibration correction，以不同大小 phantom）、軟體疊代校正；操作端可避開骨區、傾斜 gantry、選對 scan FOV。[^1][^2]
- **Partial volume**：另一種機轉是偏離中心的緻密物體部分進入射束寬度，不同視角時有時「看得到」有時「看不到」，產生陰影；與單純的 partial volume averaging（體素內平均）不同；用薄層採集避免。[^1][^3]
- **Photon starvation**：高衰減區（如肩膀，射束水平時）光子不足，投影資料雜訊大，重建放大雜訊形成水平條紋；以管電流調變（mA modulation）、adaptive filtration 與疊代重建減輕。[^1][^4]
- **Ring artifact**：第三代掃描器中某個偵檢器校正失準，在每個角度都給出一致錯誤讀值，形成圓環；中心偵檢器異常會使影像中心出現暗斑；處理為重新校正或修理偵檢器，並選對 scan FOV。[^1][^5]
- **動作與金屬**：動作造成 misregistration（陰影或條紋）；金屬使投影超出可處理範圍，造成嚴重條紋並常混合 beam hardening、partial volume 與 aliasing。[^1]
- **STATdx 對 beam hardening 的描述與本題一致**：多色 X 光束的低能光子被濾除而產生 beam hardening，表現為「緻密物體（例如骨）之間的暗帶」；金屬造成部分投影資料缺失，重建後形成典型「starburst」或條紋，輕者為陰影、重者為高強度條紋與 photon starvation 區。[^7]
- **金屬材質與減少金屬假影**：材質衰減越低假影越少，排序為 plastic（最少）< titanium < tantalum < stainless steel < cobalt chrome（最多）；採集端用高 kVp（建議 140 kV）、高 mAs、窄準直與薄層，但兒童與重複檢查要謹慎；另可用投影式 MAR 演算法（抑制 photon starvation 所致假影）與 dual-energy 的高 keV 虛擬單能影像（抑制 beam hardening，代價是碘對比增強下降）。[^7]

## 放射科醫師影像判讀重點
### 各假影的辨識與對策
| 假影 | 外觀 | 機轉 | 典型位置／情境 | 對策 |
| --- | --- | --- | --- | --- |
| Beam hardening（條紋型） | 兩個緻密物體間的暗帶／條紋；沿單一高衰減物體長軸亦可出現[^1][^2] | 射束在不同管球位置被「硬化」程度不同[^1] | 後顱窩（岩骨間）、含高濃度對比劑的胸部掃描[^1][^2] | 疊代 BH 校正、提高管電壓、dual-energy、金屬假影軟體[^1][^2] |
| Cupping | 均質物體中央偏暗、周邊偏亮的 CT 值剖面[^1][^2] | 中央射線路徑最長，硬化最多[^1] | 主要見於 phantom；臨床因內建校正少見；校正過度可能出現 capping[^1][^2] | 濾片與 calibration[^1] |
| Partial volume（假影型） | 陰影（shading）[^1] | 偏心緻密物體部分進入射束寬度，視角間不一致[^1] | 解剖在 z 軸急速改變處，如後顱窩[^1] | 薄層採集再相加以控雜訊[^1] |
| Partial volume averaging | 單一體素內平均，可能誤認為病灶或充盈缺損[^3] | 體素內含差異很大的組織[^3] | CTA 可能誤認為 PE 充盈缺損；建議薄層（1–1.5 mm）[^3] | 薄層重建[^3] |
| Photon starvation | 水平條紋、雜訊大[^1][^4] | 高衰減方向光子不足，重建放大雜訊[^1][^4] | 肩膀、金屬植入物後方[^1][^4] | mA modulation、adaptive filtration、疊代重建[^1][^4] |
| Ring | 以旋轉中心為圓心的環；中心偵檢器異常為暗斑[^1][^5] | 偵檢器校正失準（第三代機）[^1][^5] | 近 isocenter，多張切面同位置；顱部 CT 常見[^5] | 重新校正、修理或更換偵檢器；選對 scan FOV[^1][^5] |
| Metal（金屬） | starburst／條紋、周邊 bloom；輕者陰影[^7][^1] | 投影資料缺失，混合 beam hardening、partial volume、photon starvation[^7][^1] | 骨科植入物、手術夾、牙科填充物[^7][^1] | 高 kVp（140 kV）、高 mAs、窄準直、薄層；MAR 演算法；DECT 高 keV 單能影像[^7] |
| Motion | 陰影或條紋、可模擬疾病（如主動脈剝離）[^1] | 視角間資料不一致[^1] | 兒童、呼吸、心臟[^1] | 固定／鎮靜、短掃描時間、閉氣、overscan、心電圖閘控[^1] |

### 陷阱與報告要點
> [!warning] 「Streak」是外觀，不是病因
> Streak 可來自 beam hardening、photon starvation、金屬、動作、incomplete projections（如手臂在 FOV 外）等多種機轉。判讀時先看位置與背景（兩個緻密物體間→beam hardening；肩膀水平條紋→photon starvation；金屬旁→金屬假影）。[^1][^2][^4]

> [!note] 防止假影也要顧到劑量
> 單純拉高全程管電流可解決 photon starvation，但會讓經過較薄部位的光束多給劑量；因此用 mA modulation 與 adaptive filtration 取代全程提高。[^1]

> [!note] 金屬假影的「薄層 vs 厚層」看似矛盾
> STATdx 同時列出「窄準直、薄層採集」與「以較厚切片、較低 kernel 與 extended CT scale 檢視」來減少金屬假影；前者是採集參數，後者是重建／顯示參數，兩者並列不衝突。RadioGraphics 的建議同樣是薄層採集。[^7][^1]

## 臨床重點（5 句）
1. CT 假影可模擬病變，嚴重時使影像無法診斷；例如 CTA 的 partial volume averaging 可造成類似肺栓塞的充盈缺損，建議薄層重建確認。[^3][^6]
2. 病人端可預防的假影要靠術前準備：移除可移除的金屬（首飾等）、固定位置、兒童必要時鎮靜、讓病人閉氣；手臂要抬離 FOV 以免 incomplete projections 假影。[^1]
3. 無法移除的金屬（牙科填充物、人工關節、手術夾）可用 gantry 傾斜排除金屬進入掃描範圍，否則提高 kV 與使用薄層可減輕；金屬假影軟體可去除遠處條紋，但金屬與組織界面的細節仍會流失。[^1]
4. 偵檢器環狀假影表示需要重新校正或維修；若看到環形陰影，要告知臨床醫師這是假影，以免誤認為病變。[^5]
5. 較新的疊代重建與疊代式金屬假影減少演算法可降低 photon starvation 的雜訊與 beam hardening，但低劑量協定中雜訊增加是劑量與影像品質之間的取捨。[^2][^4]

### 參考來源
[^1]: **Tier 1** Barrett JF, Keat N. Artifacts in CT: Recognition and Avoidance. RadioGraphics 2004;24(6):1679-1691. DOI 10.1148/rg.246045065（pubs.rsna.org 全文全篇已讀；實際查證 accessed 2026-12-12）：假影定義、形態與四大來源、beam hardening／partial volume／photon starvation／ring／motion／金屬的機轉與對策。
[^2]: **Tier 2** Murphy A. Beam hardening. Radiopaedia, rID-48590, DOI 10.53347/rID-48590（頁面全文已讀，實際查證 accessed 2026-12-12；最後修訂日期頁面未取得）：條紋與 cupping 兩型、提高管電壓、dual-energy、金屬假影演算法。
[^3]: **Tier 2** Garg V. Partial volume averaging (CT artifact). Radiopaedia, rID-30337, DOI 10.53347/rID-30337（頁面全文已讀，實際查證 accessed 2026-12-12；最後修訂日期頁面未取得）：體素內平均、CTA 誤判 PE、薄層建議。
[^4]: **Tier 2** shah s, Campos A, Iqbal S, et al. Photon starvation. Radiopaedia, rID-57896, DOI 10.53347/rID-57896（頁面全文已讀，實際查證 accessed 2026-12-12；最後修訂日期頁面未取得）：機轉與 mA modulation、adaptive filtration、疊代重建。
[^5]: **Tier 2** Dawes L, Ismail M, Murphy A, et al. Ring artifact. Radiopaedia, rID-1988, DOI 10.53347/rID-1988（頁面全文已讀，實際查證 accessed 2026-12-12；最後修訂日期頁面未取得）：成因、近 isocenter、顱部常見、處置。
[^6]: **Tier 2** Puyó Vera D. CT artifacts. Radiopaedia, rID-25638, DOI 10.53347/rID-25638（頁面全文已讀，實際查證 accessed 2026-12-12；最後修訂日期頁面未取得）：CT 假影分類（patient-based／physics-based／hardware-based／helical 與 multichannel）與可模擬病變。
[^7]: **Tier 1** Ross JS. Metal Artifact. STATdx（Spine／Diagnosis／Hardware）, Last updated 02/25/25（app.statdx.com 頁面全文已讀，實際查證 accessed 2026-12-12；STATdx 無 CT 物理假影總論 topic，此為最接近的 Dx topic）：beam hardening 為緻密物體間暗帶、金屬 starburst／條紋與 bloom、材質排序、高 kVp／MAR／DECT 等減少金屬假影的方法。

## 題目
> [!question]- 兩側岩骨之間的黑色帶狀假影，最可能的成因是？
> 射束硬化（beam hardening）：高密度骨使低能光子被優先吸收、平均能量升高，緻密物體之間出現暗帶；以疊代 beam hardening 校正減輕。不是 photon starvation（肩膀等高衰減區的水平條紋）、偵檢器校正失準（環狀）或病人晃動。[^1][^2]

> [!question]- 下列 beam hardening、partial volume、streak、ring 哪一個「不是」CT 假影？
> 全部都是 CT 假影，沒有錯誤選項（答案為「以上皆非」）。Beam hardening 與 partial volume 屬物理性，ring 屬偵檢器（scanner-based），streak 則是多種成因共有的外觀。[^1][^6]

> [!question]- 脊椎金屬植入物旁的 CT 條紋假影可用哪些方法減少？哪種金屬假影最少？
> 高 kVp（約 140 kV）、高 mAs、窄準直與薄層採集，投影式 MAR 演算法，或 dual-energy 高 keV 單能影像；材質上 plastic 最少、titanium 次之，cobalt chrome 最多。[^7]

> [!question]- Ring artifact 的成因與處置？
> 第三代掃描器中某個偵檢器校正失準，每個角度都給出一致錯誤讀值而形成圓環；需重新校正或修理偵檢器。[^1][^5]

## 考題
```dataview
list from #交換 where contains(concepts, "ct-physical-artifacts")
```
