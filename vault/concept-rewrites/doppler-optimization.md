---
source_concept: doppler-optimization
source_sha256: 65e064020b0c017a95629b2a84a10164d0b6615dd62029e9d6222fdfa2c4bee5
publish: false
review_status: needs-physician-review
name: Doppler Sensitivity Optimization
subspecialty:
  - US
  - Physics
---

# Doppler Sensitivity Optimization

原始概念：[[concepts/doppler-optimization]]

> [!warning] 教學改寫草稿・待醫師覆核
> 本次沿用原稿引用，未逐項重新查證。下方來源文字所載的既往查證日期屬原稿記錄，不代表本次重新讀過來源。只借用先建立問題、再逐步解釋的教學方法，不將醫學內容歸於李宏毅。

## 先分開頻移量、接收到的訊號，和畫面上的顯示

F = 2f₀(v/c)cosθ：f₀ 是發射頻率、v 是血流速、c 是聲速、θ 是聲束與流向夾角。0° 的 cosθ 最大、90° 為零；減小夾角增加頻移，不是讓血液真的流更快。原題問哪項不能增敏，答案為增大 Doppler 角度。[^1][^2]

## 第一步：四個旋鈕各自改變不同環節

| 調整 | 原稿效果 | 代價／限制 |
|---|---|---|
| Gain 增加 | 放大接收訊號 | 過高有 color noise、假的 spectral broadening |
| Power output 增加 | 發射能量與訊號增加 | 受 MI／TI 限制 |
| PRF／scale 降低 | 利慢流顯示 | 過低有 aliasing；快流需提高 |
| 夾角縮小 | cosθ 增加、頻移增加 | 需正確識別真正流向 |

原稿以「四項增敏」整理原題，但 gain 並不是增加真正血流或發射功率。[^1][^2][^3][^4]

## 第二步：沒有訊號前，先確認沒有把它濾掉

Wall filter 太高會移除低速訊號，睪丸／卵巢灌流或靜脈慢流可能被誤讀為無血流。Baseline、frame rate、velocity range、angle correction、gate size／position 都需按病人與目標調整；取樣位置與大小不同，取得的波形也不同。[^4]

## 第三步：用設定解釋可疑波形，再決定是否病變

原稿提醒操作者參數分別影響 color 與 spectral 成分，未最佳化可造成假象並影響治療。若畫面混疊，先看 scale；若雜訊填滿，檢查 gain；若慢流消失，檢查 filter 及角度。這些對應來自前表，不是用單一旋鈕處理所有問題。[^3][^4]

## 待核對：角度不是速度本身，60° 也不是絕對分界

原稿稱 0°「速度最大且最真」，應分清頻移與實際速度；<60° 準確、>60° 誤差 20–30% 的數字需核對角度估計誤差與測量條件。原檔另有一個非內容控制字元，本草稿不複製該雜碼，題塊完整保留。[^1][^2]

## 原有考點（原樣保留）

原考點保留供比對；若與上方待核對區相關，仍待醫師與原始來源覆核。

> [!note] 考點：何者「不」能提升都卜勒敏感度？
> 「**增大 Doppler 角度**」——角度應**減小**（趨 0°，cosθ↑）才增強訊號，>60° 不可靠。其餘（增 gain、增 power、降 scale）皆可提升。[^1][^2]

## 原有參考來源（原樣保留）

[^1]: *Doppler shift*. Radiopaedia.org（實際查證 accessed 2026-06-17）：頻移公式 **F = 2f₀(v/c)cosθ**，θ 為聲束與血流軸夾角。
[^2]: *Doppler angle correction*. Radiopaedia.org（實際查證 accessed 2026-06-17）：**0° 時速度最大且最真**；角度修正在 **<60°** 準確，**>60°** 計算速度誤差達 **20–30%**。
[^3]: gain、power output、PRF(scale) 為都卜勒操作參數的標準超音波物理教學（提升敏感度＝增 gain/power、降 PRF；過低 PRF 致 aliasing）。
[^4]: **Tier 1** Kruskal JB, Newman PA, Sammons LG, Kane RA. *Optimizing Doppler and color flow US: application to hepatic sonography*. RadioGraphics 2004;24(3):657-75（據 PubMed，DOI [10.1148/rg.243035139](https://doi.org/10.1148/rg.243035139)；Review；實際查證 accessed 2026-07-04）——都卜勒 US 有一系列**操作者相依技術參數（baseline、frame rate、wall filter、gain、velocity range、angle correction、gate size/position）需個別最佳化**；這些參數各自獨立影響 color 與 spectral 成分，**未妥善調整將產生假象或誤判、常影響病人治療**；掌握之則可最佳化並提升 Doppler US 效用。佐證本卡「gain/power/PRF/angle 等操作以提升敏感度」之物理基礎。原「Radiopaedia/教學」弱來源已由本次 RadioGraphics DOI Tier 1 查核升級。

## 原有題目（原樣保留）

> [!question]- 下列何者「不」能提升都卜勒超音波敏感度？
> **增大 Doppler 角度**（應減小趨 0°）。增 gain、增 power output、降 scale(PRF) 皆可提升。[^1]

## 考題

```dataview
list from #交換 where contains(concepts, "doppler-optimization")
```
