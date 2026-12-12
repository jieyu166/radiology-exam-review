---
concepts:
  - ct-3d-postprocessing
name: CT 3D post-processing
subspecialty:
  - Physics
aliases:
  - CT 3D postprocessing
  - MPR
  - MIP
  - MinIP
  - volume rendering
  - VR
  - SSD
  - CPR
  - jellyfish angiography
  - CT 三維後處理
dateRev: 2026-12-12
---

# ct-3d-postprocessing

**CT 後處理的關鍵是「每個像素到底從那條射線上的體素挑了什麼」：MIP 只取最大值、MinIP 只取最小值、SSD 只取分割後的外表面（不到 10% 資料）、VR 則把整段體積依不透明度加權合成；CPR 與 MPR 則是重新切片而非投影。判讀分水嶺：要看血管腔內的裝置、鈣化或支架與管壁的空間關係，用能保留深度與半透明資訊的 volume rendering（含 jellyfish 這類 blood pool inversion）；要看低密度氣道／膽胰管用 MinIP；要沿彎曲血管量測用 CPR；MIP 與 SSD 會被高密度結構遮住或只呈現表面。**

## Summary
- **三大 3D 演算法的差別在體素選取與加權**：SSD、MIP 與 volume rendering 都是沿「由視點穿過資料的射線」為每個像素決定顯示什麼；差異只在如何選取與加權體素。[^1]
- **SSD**：先以閾值等方式分割，再把推導出的表面用多邊形與虛擬光源著色；深度提示最清楚，但表面只用到可用資料的不到約 10%，也不適合沒有清楚表面的結構。[^1]
- **MIP**：沿射線取最大體素值，適合 CT／MR 血管造影；鈣化等高密度會蓋過管腔內對比劑，缺少深度提示使 3D 關係難判斷，且斜走小血管可出現「串珠狀」偽影。[^1][^2]
- **MinIP**：與 MIP 相反，只投影每條射線上最低衰減值，因此只呈現最低密度結構；適用胸部 CT 的毛玻璃、馬賽克灌注、牽引性支氣管擴張、囊性肺病，以及膽道與胰管（低密度，尤其胰期與門脈期）。[^3]
- **Volume rendering**：把整個資料集沿射線的各體素貢獻加總成合成像素，保留動態範圍，可同時顯示血管、軟組織與臟器，對血管與臟器關係、通暢度、血栓與鈣化的呈現較佳，但需要較強運算且不同實作品質有差異。[^1]
- **CPR**：沿手動或自動描出的彎曲結構中心線重新切片，把血管、膽道、胰管、腸道或泌尿道等「彎曲管狀結構」拉成一張平面 2D 影像，用來看管狀結構本身，不是 3D 空間呈現。[^4]
- **血管內裝置的評估（本題核心）**：傳統 contrast pooling（CP）重建常把血管內裝置遮住；jellyfish angiography 是半透明 blood pool inversion 的 3D 重建，10 例 PDA／CoA 的術後比較中優於 CP，改善腔內裝置可視化。[^5]
- **重建品質與偽影**：階梯（stair step）偽影在寬準直、不重疊重建的 MPR／3D 影像邊緣出現，薄層多排資料可近乎消除；螺旋資料的 MPR／3D 也可出現「斑馬」條紋偽影（圖例為 MIP）。[^6]

## 放射科醫師影像判讀重點
### 各技術的比較
| 技術 | 體素如何被使用 | 強項 | 弱點／陷阱 | 典型用途 |
| --- | --- | --- | --- | --- |
| MPR（多平面重組） | 任意平面重新切片（非投影）[^1][^6] | 薄層資料可得銳利邊緣；與軸位互補[^6] | 寬準直＋不重疊重建產生 stair step；螺旋資料可有 zebra 偽影[^6] | 一般多方向觀察 |
| MIP | 每條射線取最大值[^2] | 血管造影、鈣化／對比劑結構、肺結節[^2][^1] | 高密度（鈣化）遮蔽管腔對比劑；無深度提示；串珠偽影；背景雜訊升高使實質器官中血管較難見[^1] | CTA／MRA、肺結節與肺血管[^1][^2] |
| MinIP | 每條射線取最小值[^3] | 低密度結構[^3] | 只呈現最低密度，其他結構不顯示[^3] | 氣道／肺實質低密度病變、膽胰管[^3] |
| SSD | 分割後只畫外表面[^7][^1] | 深度提示最清楚、速度快、可做表面量測[^1] | 只用不到約 10% 資料，看不到皮質下細節與管腔內[^1] | 骨科、顱縫、手術規劃[^7][^1] |
| Volume rendering | 整個體積依不透明度加權合成[^1][^8] | 保留動態範圍；血管與臟器關係同時顯示；可半透明[^1] | 運算量大、實作差異；定量時可有觀察者間差異[^1] | 解剖視覺化、手術規劃、教學[^8][^1] |
| CPR | 沿中心線重新切片[^4] | 彎曲管狀結構拉直成 2D[^4] | 依賴中心線描繪；不呈現周邊整體空間關係[^4] | 冠狀動脈、膽道、胰管、腸道、泌尿道[^4] |

### 陷阱與報告要點
> [!warning] 評估腔內裝置時，不要只看 MIP 或 SSD
> MIP 只顯示射線上最高強度（鈣化會蓋過對比劑）、缺少深度提示；SSD 呈現的是外表面而非管腔內部；兩者都不擅長呈現「裝置與血管壁的空間關係」。Volume rendering 保留整體資料並可半透明，而 jellyfish angiography（blood pool inversion）正是為了克服 contrast pooling 遮蔽血管內裝置而發展的方法。[^1][^5][^7]

> [!note] 後處理不能取代軸位薄層
> 3D 影像是把軸位切片整合成較易理解的形式；文獻也指出部分研究發現標準軸位或多平面影像比早期的 MIP、SSD 更準確。重建影像若看到異常，要回到原始軸位薄層確認，並留意偽影（串珠、stair step、zebra）不要誤判成病變。[^1][^6]

## 臨床重點（5 句）
1. 先天性心臟病（如 PDA、CoA）的 CT 常用 contrast pooling 重建，但血管內裝置常被遮蔽；jellyfish angiography 在 10 例回溯研究中，放射科住院醫師與小兒心臟科醫師都評為術後病例的裝置評估較佳。[^5]
2. 在該研究中，4 例為介入治療前、6 例為介入治療後；JFA 的優勢集中在術後病例（PDA 診斷、裝置評估、整體滿意度；小兒心臟科醫師則在 PDA 與 CoA 術後皆較佳），結論是有助於血管內治療的評估。[^5]
3. 3D volume rendering 可以讓一次螺旋 CT 檢查提供原本需要兩項以上檢查才能回答的資訊，並以類似導管血管攝影的圖像協助臨床醫師理解。[^1]
4. 胸部 CT 的 MinIP 對毛玻璃、馬賽克灌注與囊性肺病的偵測與定量有幫助，在胰膽管疾病的評估中也可用於低密度的膽道與胰管。[^3]
5. 表面著色或 volume rendering 常用於骨科與手術規劃、解剖視覺化與教學；CPR 則常用於冠狀動脈、膽道與胰管等彎曲結構的長軸評估。[^7][^8][^4]

### 參考來源
[^1]: **Tier 1** Calhoun PS, Kuszyk BS, Heath DG, Carley JC, Fishman EK. Three-dimensional Volume Rendering of Spiral CT Data: Theory and Method. RadioGraphics 1999;19(3):745-764. DOI 10.1148/radiographics.19.3.g99ma14745（pubs.rsna.org 全文，已讀摘要、Introduction、3D Rendering Techniques（SSD／MIP／VR）、History、Implementation 開頭至 Acquisition 段；全文約 9 萬字，後半未讀；實際查證 accessed 2026-12-12）：支撐 SSD、MIP、VR 的演算法差異、各自優缺點與 MIP 串珠偽影。
[^2]: **Tier 2** Di Muzio B. Maximum intensity projection. Radiopaedia 參考文章（頁面全文開頭段已讀，實際查證 accessed 2026-12-12；rID 與修訂日期未取得）：MIP 取最大 HU、偏重骨與含對比劑結構、其他低衰減結構顯示不佳；主要用於肺結節與血管。
[^3]: **Tier 2** Di Muzio B, Hacking C, Murphy A, et al. Minimum intensity projection (MinIP). Radiopaedia 參考文章（頁面全文已讀，實際查證 accessed 2026-12-12；rID 與修訂日期未取得）：MinIP 演算法、胸部 CT 與膽胰管適應症。
[^4]: **Tier 2** Priya S, Ahmed H. Curved planar reconstruction. Radiopaedia 參考文章（頁面全文已讀，實際查證 accessed 2026-12-12；rID 與修訂日期未取得）：CPR 作法與應用。
[^5]: **Tier 1** Chuang PH, Lin MT, Huang SC, Chen YS, Wu MH, Chen SJ. Computed tomography jellyfish angiography in pediatric endovascular interventions. J Formos Med Assoc 2023;122(5):427-431. DOI 10.1016/j.jfma.2022.12.014（僅讀 PubMed 摘要，PMID 36609102；全文未讀；實際查證 accessed 2026-12-12）：JFA 定義與 10 例 PDA／CoA 比較結果。
[^6]: **Tier 1** Barrett JF, Keat N. Artifacts in CT: Recognition and Avoidance. RadioGraphics 2004;24(6):1679-1691. DOI 10.1148/rg.246045065（pubs.rsna.org 全文已讀，「Multiplanar and Three-dimensional Reformation」節；實際查證 accessed 2026-12-12）：stair step 與 zebra 偽影。
[^7]: **Tier 2** Priya S. Surface shaded display. Radiopaedia 參考文章（頁面全文已讀，實際查證 accessed 2026-12-12；rID 與修訂日期未取得）：SSD 的分割與表面渲染步驟及應用。
[^8]: **Tier 2** Moore C. Volume rendering. Radiopaedia 參考文章（頁面全文已讀，實際查證 accessed 2026-12-12；rID 與修訂日期未取得）：VR 定義與應用（解剖視覺化、手術規劃、教學）。

## 題目
> [!question]- 心血管畸形患者導管介入後，要評估血管栓子（vascular plug）等腔內裝置與其下方血管的關係，最適合哪種後處理？
> Jellyfish（半透明 blood pool inversion）3D volume rendering；因為傳統 contrast pooling 重建會遮蔽腔內裝置，JFA 改善了術後裝置的可視化。MIP 只顯示最高強度且缺深度提示、SSD 只呈現外表面、CPR 只是沿中心線展開成 2D。[^5][^1][^7][^4]

> [!question]- MIP 與 MinIP 各自適合看什麼，MIP 的主要陷阱是什麼？
> MIP 適合含對比劑的血管與高密度結構；MinIP 適合低密度結構（肺的毛玻璃／囊性病變、膽胰管）。MIP 的陷阱是鈣化等高密度結構會蓋過管腔內對比劑，且缺少深度提示。[^2][^3][^1]

## 考題
```dataview
list from #交換 where contains(concepts, "ct-3d-postprocessing")
```
