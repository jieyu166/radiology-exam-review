---
concepts:
  - ct-iterative-reconstruction
name: Iterative Reconstruction (CT)
subspecialty:
  - Physics
aliases:
  - Iterative reconstruction
  - IR
  - Model-based iterative reconstruction
  - MBIR
  - Adaptive statistical iterative reconstruction
  - ASIR
  - 疊代式影像重組
dateRev: 2026-12-05
---

# ct-iterative-reconstruction

**疊代重組（IR）＝先假設一張影像、正投影成模擬原始資料、與實測資料比對後修正，反覆循環到差異低於預設值；核心價值是壓低 filtered back projection（FBP）的雜訊，因此可在不增加劑量下提升影像品質、或在維持品質下降低劑量。分水嶺：IR 的代價是「計算量大、重組時間長」，不是「提升處理效率」；高強度 IR 會讓影像出現 plastic／blotchy 的陌生質地。**

## Summary
- **定義**：IR 從一張初始影像（常由 FBP 產生）出發，正投影成人工原始資料，與實測原始資料比對產生更新影像，重複直到差異達預設值。[^1]
- **FBP 對照**：FBP 是以卷積濾波去除模糊的解析式重組法，曾是斷層影像的主要重組方法；它較不完美但快得多，因此長期是診斷性 CT 的標準。[^2][^3]
- **為何現在才普及**：IR 數學運算繁重、CT 資料量大，早期電腦能力不足而無法臨床使用；近年運算能力提升後才成為可行選項。[^1][^3]
- **統計式 vs 模型式**：統計式 IR 在資料項加入權重，降低高雜訊（統計不確定性高）資料的權重；模型式 IR（MBIR）進一步模擬光學、物理、掃描儀幾何與雜訊統計，能更有效降雜訊並維持劑量合理抑低。[^1][^3]
- **核醫先用**：IR 早已是 SPECT、PET 等核醫斷層的預設重組法，因其資料量較小、資料處理較單純。[^3]

## 放射科醫師實務重點
- **主要好處來自降雜訊**：IR 相較 FBP 改善客觀與主觀影像品質，也減少假影；可降低多少劑量取決於所用的廠牌演算法。[^3]
- **降劑量的機轉**：雜訊被 IR 壓低後，可設計較低劑量的掃描條件而維持診斷品質，劑量相關觀念見 [[alara-principle]]。[^1][^3]
- **影像質地改變**：IR 比例過高時影像呈「plastic」質感；第一代 IR 大幅降雜訊時可能過度平滑而呈 blotchy 外觀，也常被形容為 paint-brushed 或 over-smoothed，可用 noise power spectrum 客觀量化。[^3]
- **調和質地**：廠商以 IR 與 FBP 混合比例、或讓使用者選擇疊代強度來調整影像外觀。[^3]
- **重組時間**：Geyer 等人記載完整模型式 IR（Veo）每次檢查重組約 10–90 分鐘（約每秒 0.2–0.5 張影像），急診適應症須考慮這段延遲；但也有研究顯示 iDose4 不會明顯延遲重組。[^3]
- **與其他雜訊因子的取捨**：切片厚度、mAs、重組核心對雜訊與低對比偵測的影響見 [[ct-image-quality-parameters]]、[[ct-scan-parameters]]。

## 臨床重點（5 句）
- 全球 CT 檢查量增加、族群累積劑量上升，是 IR 重新受重視的推力之一。[^3]
- IR 降雜訊對超高解析度影像與肥胖病人這類原本雜訊大的情境特別有幫助。[^3]
- 定量應用要小心：IR 可能讓低劑量 CT 的肺氣腫定量更一致，但亦有研究顯示定量數值會受重組法影響。[^3]
- 各廠牌 IR（如 ASIR、Veo、iDose4、SAFIRE、IRIS）演算法多屬專利、細節未完全公開，跨機型比較劑量與影像品質時要留意。[^3]
- 急診或需即時判讀的檢查，選用計算量大的模型式 IR 前要評估重組延遲是否影響臨床流程。[^3]

### 參考來源
[^1]: Radiopaedia: *Iterative reconstruction (CT)*, last revised 15 Jun 2024（實際查證 accessed 2026-12-05）：IR 定義與三階段（input、重組迴圈、output）；早期受電腦能力限制；不增加劑量下克服 FBP 雜訊；model-based IR 納入光學、物理、掃描儀、雜訊統計，降雜訊並維持劑量合理抑低。
[^2]: Radiopaedia: *Filtered back projection*, last revised 21 May 2024（實際查證 accessed 2026-12-05）：FBP 為解析式重組法，以卷積濾波去除一般反投影的模糊，曾是斷層影像主要重組法。
[^3]: Geyer LL, Schoepf UJ, Meinel FG, et al. State of the Art: Iterative CT Reconstruction Techniques. Radiology 2015;276(2):339-357. doi:10.1148/radiol.2015132766（全文已讀，accessed 2026-12-05）：IR 因運算力進步才臨床可行，早已是 SPECT/PET 預設重組法；FBP 較不完美但快；統計式 IR 權重設計；好處主要來自降雜訊（品質、假影、劑量）；plastic／blotchy 質地與 NPS；Veo 重組 10–90 分鐘、iDose4 不明顯延遲；肥胖病人與超高解析度受益；肺氣腫定量結果不一。

## 題目
> [!question]- 關於疊代式影像重組，哪一項錯誤？(2024-188)
> 「提升影像處理的效率」錯誤：IR 需反覆正投影、比對、修正，計算量大，早期正是受電腦運算能力限制而無法使用，模型式 IR 重組甚至需 10–90 分鐘，缺點是耗時而非提升效率。[^1][^3] 提升影像品質正確（壓低 FBP 雜訊）[^1][^3]；提升量化分析與衰減校正正確性為依出題來源（The Essential Physics for Medical Imaging），本卡讀到的來源僅確認 IR 是 SPECT/PET 的預設重組法，未直接寫到衰減校正。[^3]

## 考題
```dataview
list from #交換 where contains(concepts, "ct-iterative-reconstruction")
```
