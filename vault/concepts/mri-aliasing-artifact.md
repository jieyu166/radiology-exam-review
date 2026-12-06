---
concepts:
  - mri-aliasing-artifact
name: Aliasing on MRI (Wrap-around Artifact)
subspecialty:
  - Physics
aliases:
  - aliasing artifact
  - wrap-around artifact
  - phase wrap
  - fold-over artifact
  - MRI 反褶偽影
dateRev: 2026-12-06
---

# mri-aliasing-artifact

**反褶（aliasing／wrap-around）＝被掃描的身體部位大於 FOV 時，FOV 外的組織被投射到影像另一側。判讀分水嶺：對策都在「讓 FOV 外不產生訊號」或「讓取樣足以涵蓋整個部位」——加大 FOV、oversampling、飽和帶、交換相位／頻率方向、用表面線圈減少感興趣區外訊號；「換更大的接收線圈」反而收進更多 FOV 外訊號，不是對策。**

## Summary
- **定義**：反褶是常見 MRI 偽影，發生在 FOV 小於被成像部位時；FOV 邊緣以外的部分被投射到影像對側。[^1][^2]
- **成因**：根源在類比–數位轉換的取樣；取樣不足時高頻訊號與低頻訊號無法區分而成為「別名」。MRI 以頻率標記空間位置，影像周邊的較高頻訊號會疊到相對中央的部分。[^1]
- **方向**：Radiopaedia 指出相位與頻率兩軸都可能發生反褶。[^1]
- **與取樣間距的關係**：k-space 線距（Δky）加大等於 FOV 縮小；物體大於縮小後的 FOV 就產生空間反褶（違反 Nyquist 條件）。[^3]
- **3D 擷取**：3D 多了 kz 方向的 partition encoding，本質上是第二個相位編碼方向，同樣受取樣與 FOV 關係約束。[^3]

## 放射科醫師影像判讀重點
- **辨認**：影像一側邊緣出現「本來在 FOV 另一側」的解剖構造疊影（例如腦部 MRI FOV 24×18 cm 的 wrap-around 範例）。[^2]
- **對策清單（Radiopaedia）**：加大 FOV；在 FOV 外放 pre-saturation band；anti-aliasing 軟體；交換相位與頻率方向；用 surface coil 減少感興趣區外的訊號。[^1]
- **Oversampling**：頻率方向以兩倍速度取樣；相位方向須增加相位編碼步數，掃描時間變長。[^1]
- **維持掃描時間**：同時加大 FOV 與矩陣（相位編碼步數）並把 NEX 減半，可在時間不變下校正反褶。[^1]
- **平行成像（SENSE／GRAPPA）**：欠取樣本身就產生反褶影像，再靠線圈敏感度重建「展開」；重建出錯會留下 residual aliasing，表現為物體內外的鬼影，邊緣明亮時（如腹部 T1）可像一道亮脊橫越解剖，甚至被誤認為病灶內異常血管。[^3]
- **平行成像排除法**：先確認加速倍數與加速方向（相位、partition 或兩者），即可推算鬼影位置；降低加速倍數可去除 residual aliasing。雜訊放大（g-factor）則多集中在影像中央，因該處折疊像素多、線圈敏感度最相似。[^3]
- 其他常考 MRI 偽影見 [[chemical-shift-artifact]]、[[mri-flow-and-diffusion-artifacts]]。

## 臨床重點（5 句）
- 反褶偽影可能與病變混淆或降低檢查品質，判讀時須把它納入考量。[^2]
- 加大 FOV 可消除反褶，是最直接的處置。[^2]
- 相位方向的 oversampling 代價是掃描時間延長，需與 NEX、矩陣一起權衡。[^1]
- 平行成像能縮短閉氣時間、減少動作偽影，但加速倍數愈高，雜訊放大與 residual aliasing 愈明顯。[^3]
- 認得偽影來源後再調整擷取參數，才能消除或減少它對影像的影響。[^2]

### 參考來源
[^1]: Radiopaedia: *Aliasing on MRI*, last revised 20 May 2025（實際查證 accessed 2026-12-06）：FOV 小於成像部位時 FOV 外組織投射到對側；類比–數位轉換取樣不足成因；相位與頻率軸都可發生；oversampling（頻率方向兩倍取樣、相位方向增加步數延長時間）；加大 FOV＋矩陣並 NEX 減半維持時間；對策：加大 FOV、pre-saturation band、anti-aliasing 軟體、交換相位／頻率方向、surface coil 減少感興趣區外訊號。
[^2]: Krupa K, Bekiesińska-Figatowska M. Artifacts in magnetic resonance imaging. Pol J Radiol 2015;80:93-106. DOI 10.12659/PJR.892628（PMC4340093 全文相關段落已讀，accessed 2026-12-06）：反褶為 FOV 外構造被映射到影像對端；加大 FOV 可消除；腦部 FOV 24×18 cm wrap-around 範例；偽影可能被誤認為病變，須調整擷取參數。
[^3]: Deshmane A, Gulani V, Griswold MA, Seiberlich N. Parallel MR imaging. J Magn Reson Imaging 2012;36(1):55-72. DOI 10.1002/jmri.23639（PMC4459721 全文已讀，accessed 2026-12-06）：Δky 加大即 FOV 縮小、物體大於 FOV 產生反褶（Nyquist）；3D 的 partition encoding 為第二相位編碼方向；平行成像偽影分 residual aliasing 與雜訊放大；residual aliasing 為物體內外鬼影、亮邊時呈亮脊、可似異常血管；須知加速倍數與方向；雜訊放大集中影像中央；可縮短閉氣時間。

## 題目
> [!question]- 磁振造影中，哪一種方法不能解決反褶假影？(2024-411)
> 答案是「使用較大的接收線圈」：較大線圈會收進更多 FOV 外組織訊號；Radiopaedia 列的對策反而是用 surface coil 減少感興趣區外訊號。飽和脈衝、加大 FOV、oversampling 都是有效對策。[^1]

## 考題
```dataview
list from #交換 where contains(concepts, "mri-aliasing-artifact")
```
