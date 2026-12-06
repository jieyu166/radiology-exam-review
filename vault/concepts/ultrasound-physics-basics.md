---
concepts:
  - ultrasound-physics-basics
name: Ultrasound Physics — Basics
subspecialty:
  - US
  - Physics
aliases:
  - ultrasound physics
  - sound velocity tissue
  - lateral resolution
  - 超音波物理基礎
dateRev: 2026-07-10
---

# ultrasound-physics-basics

> [!info] Summary 圖・待醫師覆核
> ![[summary-graphics/images/remaining-other-ultrasound-physics-basics-v1.png]]
> [[summary-graphics/images/remaining-other-ultrasound-physics-basics-v1.png|開啟原尺寸圖片]] · [[summary-graphics/briefs/remaining-other-ultrasound-physics-basics|圖稿與覆核紀錄]]
> 教學示意，待醫師覆核。

**超音波傳導速率：空氣最慢、骨頭最快（軟組織約 1540 m/s）;診斷頻率 1-20 MHz;高頻＝解析度佳但穿透淺（不能看深部）;調整 focal zone 可改善 lateral resolution。** 判讀分水嶺：**速率 空氣(~330)<軟組織(~1540)<骨(~4080 m/s);高頻探頭穿透淺、適合表淺構造,低頻穿透深;聚焦區（focal zone）為波束最窄處→lateral resolution 最佳,可調聚焦深度對準目標。**

## Summary
- **傳導速率**：**空氣最慢（~330 m/s）< 軟組織（~1540 m/s）< 骨頭最快（~4080 m/s）**。[^1]
- **診斷頻率**：**1-20 MHz**。[^1]
- **頻率-穿透-解析度取捨**：**高頻＝軸向解析度佳但穿透淺**（觀測表淺構造）;**低頻＝穿透深但解析度差**。故「高頻探頭觀測深部組織」為錯。[^1]
- **Focal zone 與 lateral resolution**：波束在聚焦區最窄 → **lateral resolution 最佳**;**調整 focal zone（聚焦深度）對準病灶可改善側向解析度**。[^1]
- **成像基本面（Hangiandreou）**：現代 US 為 **pulse-echo + B-mode 顯示**；基本要素＝超音波物理、與組織交互作用、脈衝形成、波束掃描、回音偵測與訊號處理；新技術（**tissue harmonic imaging、spatial compound imaging、extended FOV、coded pulse excitation、電子聚焦、3D/4D**）改善影像品質。[^5]
- **Time gain compensation (TGC)**：TGC 用以補償**組織對聲波之衰減(attenuation)**——聲波隨深度增加而衰減，若無TGC校正，原始回音影像將呈**淺層較亮、深層較暗**之假象；TGC沿深度逐漸增益(gain)，使**同等回音特性之組織於不同深度呈現相同亮度**。TGC**不是**用來補償掃描所需時間、不同組織間聲速差異、或影像顯示延遲時間。[^2]
- **改善不佳(suboptimal)超音波影像之常用方法**：調整**探頭焦點(focal point)位置**、**改變探頭角度(angle)**、必要時**移動病人(moving the patient)**姿勢以改善聲窗，皆為有效方法；**單純將整體增益(overall gain)調至最大**通常**最不能**改善影像品質——過度增益反使影像過曝、雜訊增加、對比下降，無法解決根本的聲窗/衰減問題。[^3]
- **提升影像解析度最有效方法**：**提高探頭頻率(increasing the frequency)**可縮短波長、提升軸向與側向解析度，是提升解析度最直接有效的方法；惟需犧牲穿透深度（trade-off）。增加深度、降低頻率、將目標移至螢幕下方皆**不會**改善解析度。[^4]
- **灰階影像最佳化：output power vs gain（2021-103 核心）**：**發射功率(output/acoustic power)決定發射脈波的強度——脈波越強→回音越強→影像越亮**（故「發射脈波越強影像越暗」為錯）；此與**接收端 gain**（放大回音、不改變病人接收的聲能）不同。**overall gain 與 power output 類似，通常以最大值百分比或分貝(dB)顯示**。[^5][^6]
- **多重聚焦與 frame rate 取捨**：**multiple-level focusing（多層聚焦）改善側向解析度，但代價是 frame rate 下降**（每條掃描線需多次發射以聚焦不同深度）；表淺構造仍以高頻探頭掃描。[^5]
- **生物效應兩大機轉：thermal vs mechanical**：組織衰減的聲能大多轉成熱，可使組織升溫最多約 1.5°C（胎兒等敏感組織長時間暴露需留意）；機械效應最常見為 **cavitation（空穴作用）**——聲場中的小氣泡振盪，可能長大或崩解，對鄰近組織釋放極高能量。[^7]
- **TI 與 MI**：**TI**＝換能器輸出功率／使組織升溫 1°C 所需功率，聚焦不變時與輸出功率成正比[^7][^9]；**MI** 估計 cavitation 相關生物效應，**MI ∝ 峰值負壓（Pr）/√f**，降低輸出或把焦點移遠可降低 MI；FDA 規定 MI <1.9；BMUS 指引：**MI >0.7 且使用含氣微球對比劑時即有 cavitation 風險**，且隨 MI 升高而增加。[^8]
- **微泡對比劑與腎絲球微血管出血**：超音波對比劑的含氣微泡（gas bodies）在診斷範圍的峰值負壓下會失穩破壞，成為 acoustic cavitation 的核心[^11]；大鼠實驗中診斷超音波＋對比劑造成 **glomerular capillary hemorrhage**（閾值約 1.5 MPa）並出現血尿[^10]，之後纖維蛋白凝塊阻塞腎小管、發炎浸潤，4 週可見間質纖維化。[^11]

## 放射科醫師影像判讀重點
- **頻率-穿透-解析度取捨（操作判讀核心）**：高頻＝軸向解析度佳但穿透淺（適表淺構造）；低頻＝穿透深但解析度差；「高頻探頭觀測深部組織」為錯誤操作。[^1]
- **提升解析度最有效手段**：**提高探頭頻率**縮短波長、同時提升軸向與側向解析度，是最直接方法，惟犧牲穿透深度；增深、降頻、將目標移至螢幕下方皆無助益。[^4]
- **Focal zone 與側向解析度**：波束於聚焦區最窄→lateral resolution 最佳；**調整 focal zone 對準病灶**可改善側向解析度；探頭孔徑（直徑）增大亦使聚焦區側向解析度提升。[^1][^2]
- **TGC 判讀**：TGC 補償聲波隨深度之**衰減（attenuation）**，使等回音組織於不同深度呈相同亮度；**不是**補償掃描時間、組織間聲速差異或顯示延遲。[^2]
- **影像最佳化 vs pitfall**：調整焦點位置、改變探頭角度、必要時移動病人以改善聲窗皆有效；**單純把整體增益調至最大最不能改善**影像（過曝、雜訊增、對比降）。[^3]
- **成像基礎（B-mode）**：現代 US 為 pulse-echo＋B-mode 顯示；tissue harmonic imaging、spatial compound imaging、extended FOV、coded pulse excitation、電子聚焦、3D/4D 等新技術改善影像品質。[^5]

> [!note] 考點：關於超音波原理,何者「錯誤」?
> 「**高頻率探頭可用於觀測深部組織**」錯誤——高頻穿透淺、適合表淺。空氣最慢骨最快、診斷頻率 1-20 MHz、調 focal zone 改善 lateral resolution 皆正確。[^1]

## 聲學變數(Acoustic Variables)
- **四項聲學變數**：**壓力(pressure)**、**密度(density)**、**粒子振動/距離(particle vibration/distance)**、**溫度(temperature)**——此四者隨空間與時間變化，變化過大可致組織生物效應(bioeffects)。[^2]
- **非聲學變數**：**強度(intensity)並非**聲學變數之一——intensity為能量相關參數(功率/面積)，非直接的聲學變數。[^2]

## 週期與頻率關係
- **T = 1/f**：週期(period)與頻率(frequency)互為倒數；**頻率加倍 → 週期減半**。[^2]

## 探頭孔徑與側向解析度
- **探頭直徑(孔徑)增加 → 聚焦區側向解析度提升(increased)**——較大孔徑可產生更窄的聚焦波束，改善聚焦區最窄處之側向解析度。[^2]

> [!note] 考點三則
> 聲學變數為**壓力/密度/粒子振動距離/溫度**（非強度）；**T=1/f**（頻率加倍週期減半）；**探頭直徑增加→側向解析度提升**。[^2]

### 參考來源
[^1]: 官方 2017 詳解；Ultrasound: The Requisites, pp.3-5：聲速 空氣<軟組織(~1540 m/s)<骨;診斷頻率 1-20 MHz;高頻解析佳但穿透淺;focal zone 改善 lateral resolution。
[^2]: 官方2020詳解（TGC 題，題目未附明確引用文獻，依標準超音波物理教學）——TGC補償聲波隨深度之衰減，使等回音組織於不同深度呈現相同亮度，非補償掃描時間/組織間聲速差異/顯示延遲。並見官方2018詳解基礎超音波物理講義（2018 交換考題詳解 p.181-182 引用；Tier 2/3 講義）：四項聲學變數為壓力/密度/粒子振動距離/溫度(非強度)；週期與頻率互為倒數(T=1/f)；探頭直徑增加提升聚焦區側向解析度。
[^3]: 官方2020詳解（suboptimal 影像題，題目未附明確引用文獻，依標準超音波物理教學）——改善不佳超音波影像常用調整焦點位置、探頭角度、移動病人；單純調高整體增益至最大最不能改善影像品質。並見 *一般超音波診斷學* p.1-9（2018 交換考題詳解 p.250 引用；Tier 2/3 教科書）：超音波為人耳聽不到之聲音(頻率>20000赫茲)；超音波影像由回波組成；A mode顯示方式現已幾乎不用；軸向解析度＝區分沿音波前進方向兩反射點之能力（非側向/橫向解析度之定義）。
[^4]: 官方2020詳解（題目未附明確引用文獻，依標準超音波物理教學）——提高探頭頻率為提升影像解析度最有效方法，惟犧牲穿透深度。
[^5]: **Tier 1（正文全文已讀，accessed 2026-07-04；2026-07-10 再核 output power/focusing 段）** Hangiandreou NJ. *AAPM/RSNA physics tutorial for residents. Topics in US: B-mode US: basic concepts and new technology*. RadioGraphics 2003;23(4):1019-33（DOI [10.1148/rg.234035034](https://doi.org/10.1148/rg.234035034)；Review）——現代 US 基於 **pulse-echo + B-mode 顯示**；涵蓋 B-mode 成像基本面（超音波物理、組織交互作用、脈衝形成、波束掃描、回音偵測與訊號處理）、電子聚焦與新技術（tissue harmonic、spatial compound imaging、extended FOV、coded pulse excitation、3D/4D）。發射功率(output power)決定發射脈波強度→回音強度→亮度；多層聚焦提升側向解析但降低 frame rate 之取捨屬 B-mode 波束掃描標準原理。（「發射脈波越強影像越亮」細節另依標準 US 物理與本題官方詳解）
[^6]: **Radiopaedia（公開，accessed 2026-07-10）** Murphy A et al. *Time gain compensation*. rID 30427. https://doi.org/10.53347/rID-30427。TGC＝隨往返時間(深度)增加接收 gain 以補償衰減，使等回音組織於不同深度呈相同亮度；區分「接收端 gain（放大回音）」與「發射端 output power（決定入射聲能）」之概念。
[^7]: Radiopaedia: *Biological effects of ultrasound*, rID 55850, last revised 31 Mar 2020（實際查證 accessed 2026-12-06）：生物效應主要分 thermal 與 mechanical 兩類；衰減聲能多轉為熱，組織最多升溫約 1.5°C；TI＝換能器功率與使組織升溫 1°C 所需功率之比；機械效應最常見為 cavitation，由聲場中小氣泡振盪造成，氣泡可長大或崩解產生極高能量；MI 估計 cavitation 可能性，建議 <1.9。
[^8]: Radiopaedia: *Mechanical index*, rID 32610, last revised 25 Feb 2025（實際查證 accessed 2026-12-06）：MI 為 cavitation 指標（可廣義視為組織機械應力），MI＝常數×Pr/√f；降低 MI 可降輸出或焦點移遠；在 CEUS 中氣泡 cavitation 為所欲；FDA 規定 MI <1.9；BMUS 2009：產科／新生兒 MI 0.3–0.7 可能輕微傷害新生兒肺或腸，MI >0.7 且使用含氣微球對比劑時有 cavitation 風險。
[^9]: Radiopaedia: *Thermal index*, rID 32611, last revised 5 Jul 2024（實際查證 accessed 2026-12-06）：TI 衡量聲波吸收造成的組織加熱；取決於時間平均聲功率與組織、波束路徑假設；聚焦不變時 TI 與系統輸出功率直接相關，TI＝Wp/Wdeg（Wdeg＝使組織升溫 1°C 所需功率）。
[^10]: Miller DL, Dou C, Wiggins RC. Doppler mode pulse sequences mitigate glomerular capillary hemorrhage in contrast-aided diagnostic ultrasound of rat kidney. IEEE Trans Ultrason Ferroelectr Freq Control 2007;54(9):1802-1810. DOI 10.1109/tuffc.2007.464（PubMed 摘要，accessed 2026-12-06）：大鼠腎在對比劑破壞的診斷超音波下產生 glomerular capillary hemorrhage（GCH），閾值約 1.5 MPa，伴血尿；Doppler 模式脈衝序列較少 GCH。
[^11]: Miller DL, Dou C, Wiggins RC. Glomerular capillary hemorrhage induced in rats by diagnostic ultrasound with gas-body contrast agent produces intratubular obstruction. Ultrasound Med Biol 2009;35(5):869-877. DOI 10.1016/j.ultrasmedbio.2008.10.015（PMC2695589 全文前言＋摘要，accessed 2026-12-06）：GCH 由診斷超音波的 cavitation 引起，是對比劑相關的獨特腎元傷害；含氣微泡在診斷範圍峰值負壓下失穩，成為 acoustic cavitation 核心；後續纖維蛋白凝塊致腎小管阻塞、發炎浸潤，4 週出現間質纖維化。

## 題目
> [!question]- 關於超音波的原理,以下何者「錯誤」? (2017-214)
> 「**高頻率的探頭可使用於觀測深部組織**」錯誤——高頻穿透淺。聲波空氣最慢/骨最快、診斷頻率 1-20 MHz、調 focal zone 可改善 lateral resolution 皆正確。[^1]

> [!question]- The time gain compensation (TGC) control, compensates for? (2020-269)
> **Attenuation deficits（B）**——TGC補償聲波隨深度之衰減，使等回音組織於不同深度呈現相同亮度。非補償掃描所需時間、不同組織間聲速差異、或影像顯示延遲時間。[^2]

> [!question]- Which of the following is least likely to improve a suboptimal US image? (2020-270)
> **Turning the overall gain up to maximum（C）**最不可能改善——過度增益反使影像過曝、雜訊增加。調整焦點位置、改變探頭角度、移動病人皆為有效改善方法。[^3]

> [!question]- Which step will most improve image resolution? (2020-271)
> **Increasing the frequency（D）**——提高頻率縮短波長、提升軸向與側向解析度，惟犧牲穿透深度。增加深度、降低頻率、將目標移至螢幕下方皆不會改善解析度。[^4]

> [!question]- Which is not an acoustic variable? (2018-273)
> **Intensity（D）**——非四項聲學變數(壓力/密度/粒子振動距離/溫度)之一。[^2]

> [!question]- If the frequency of an US wave is doubled, what happens to the period? (2018-274)
> **Halved（B）**——T=1/f，頻率加倍週期減半。[^2]

> [!question]- If the transducer diameter increases, the lateral resolution at its smallest dimension is: (2018-275)
> **Increased（A）**——孔徑增加使聚焦區側向解析度提升。[^2]

> [!question]- 下列關於醫用超音波的基本物理何者有誤? (2018-339)
> **側向或橫向解析度是區分音波前進方向的兩個反射點的能力（D）**——此為**軸向解析度（axial resolution）**之定義（區分沿音波前進方向上的兩點）；側向/橫向解析度應為區分**垂直於音波前進方向**的兩個反射點之能力。超音波為人耳聽不到之聲音、頻率大於20000赫茲(A對)、超音波影像由回波組成(B對)、A mode顯示方式目前已幾乎不用(C對)皆為正確描述。[^3]

> [!question]- Which one of the following descriptions about grey-scale image optimization of ultrasonography is not true? (2021-103)
> **B（When the transmitted pulse is stronger, the resulting image is darker）錯**——發射功率(output power)決定發射脈波強度，**脈波越強→回音越強→影像越亮**（非更暗）。A 表淺構造用高頻探頭、C overall gain 如同 power output 以最大值%或分貝(dB)顯示、D 多層聚焦的代價是 frame rate 下降，皆為**正確**描述。[^5][^6]
> 註：官方標記本題疑與 2021-068 高度相似，但 2021-068 為「超音波偽影何者為非」（見 [[ultrasound-artifacts]]），本題為「灰階影像最佳化」，考點不同、**非重複題**。

> [!question]- 心臟超音波使用氣泡懸浮液顯影劑時，可能誘發腎絲球微血管出血、局部細胞壞死，最主要原因為何？(2024-409)
> **C（空穴作用，cavitation）**——含氣微泡在聲場中振盪、長大或崩解，屬機械性生物效應，大鼠實驗中造成 glomerular capillary hemorrhage（閾值約 1.5 MPa）；MI >0.7 且使用含氣微球對比劑即有 cavitation 風險。A 過敏為免疫反應、B 強回音只是微泡散射特性、D 熱效應最多升溫約 1.5°C，皆非主因。[^7][^8][^10][^11]

## 考題
```dataview
list from #交換 where contains(concepts, "ultrasound-physics-basics")
```
