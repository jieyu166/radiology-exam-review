---
source_concept: "[[concepts/cardiac-mri-function]]"
source_sha256: 3d5911c0fc44b0e8f05de0eb0b025c06c8ae2c2db586245bfd6a80442fd51762
name: Cardiac MRI — Ventricular Volumes & Function
subspecialty:
  - CV
publish: false
review_status: needs-physician-review
---

# Cardiac MRI — Ventricular Volumes & Function

原始筆記：[[concepts/cardiac-mri-function]]

> [!info] 教學式改寫草稿・待醫師覆核
> 本文沿用原稿引用與考題，未逐項重新查證；下列來源中的既有「accessed／實際查證」日期屬原稿紀錄，不代表本輪已開啟。此次僅重整與忠實改寫，不新增醫學來源。

## 先有完整心室，再計算功能

這篇從cine影像走到容積、EF與品質檢查。CMR短軸逐層加總是原稿的LV／RV功能參考標準，尤其適合形狀不規則的RV；原稿以echo的聲窗／幾何限制、CT輻射及較差時間解析、導管攝影的侵入性／幾何假設作對比。[^1]

## 第一步：取得會動的全心室

Cine balanced SSFP（TrueFISP／FIESTA／Balanced FFE）以T2/T1對比呈現亮血池、較暗心肌，方便辨認心內外膜與室壁運動。ECG門控分段擷取通常每週期25–30 phases。先以2／4-chamber長軸定位，再取垂直LV長軸的短軸stack，自二尖瓣環／心底至心尖；原稿例為8–12層、6–8 mm（含gap，定義待核對）。[^2]

## 第二步：把描線變成容積

在舒張末期與收縮末期逐層描心內膜：各層面積×（層厚＋層間距），加總成EDV與ESV。接著SV＝EDV−ESV，EF＝SV/EDV。再描心外膜可得心肌體積，乘1.05 g/mL成心肌質量。這是disc-summation／Simpson逐切面方法，避免把不規則心室硬套簡單形狀。[^2][^3]

乳頭肌與trabeculation必須一致歸血池或心肌，不能重複算。原稿指出歸血池使EDV／ESV較高、EF稍低；排除於血池使EF增加數個百分點，所引文獻約6%。追蹤若換了描線慣例，就可能把量測差異誤當功能改變。[^3][^4]

## 第三步：和相同定義的參考值比較

容積與心肌質量以BSA標準化，男女分列，男性通常較大。原稿所引SCMR 2025成人EF如下；先核對量測方法與適用族群，再比較數字。[^3]

|EF|男性|女性|
|---|---|---|
|LV|66±7%，53–79|67±6%，55–80|
|RV|60±9%，44–77|63±7%，49–77|

RVEF正常下限可比LVEF低。Cine還要以AHA 17-segment看運動與增厚，描述hypokinesis、akinesis或dyskinesis，協助缺血／梗塞定位。[^2][^3]

## 第四步：功能還包含流量與應變

2D phase-contrast velocity encoding在瓣膜上方垂直流向取面，量前向／逆向流，計算逆流量及分率；VENC略高於預期峰值以免aliasing，4D flow擴及全方向流速。原稿另列「LV cine SV−PC前向流」間接法，其流量定義與瓣膜情境須核對。[^5]

SPAMM tagging或feature-tracking量縱向、環向、徑向strain，原稿指出可在EF下降前發現收縮異常。組織問題則交給LGE看疤痕／纖維化，T1／T2 mapping與ECV看瀰漫病變及水腫；與cine互補。[^2][^5]

## 最後：先排除量測與影像假象

R-R不規則或屏氣失敗造成ghosting／模糊，可用非門控free-breathing real-time cine補救。心底因through-plane motion在收縮末期滑出原面，須逐層核對房室界面與stack涵蓋。[^2][^3][^6]

首渡灌注的一過性心內膜下dark rim，原稿歸因Gibbs加運動，不要直接認成真正灌注缺損。bSSFP場不均勻造成off-resonance banding／flow artifact，在3T較明顯，可用局部shimming、短TR或frequency scout處理。[^6]

## 回顧：數字可靠取決於前後一致

完整涵蓋、正確時相、穩定描線與合適參考值，共同決定EF是否可比較。Cine回答功能，流速與組織序列回答其他問題；不能用單一序列取代整套評估。[^2][^3][^5]

## 待核對區

- 原前言「只有CMR不做幾何假設」及echo／CT整體優劣過於絕對，需限定原比較技術，不能涵蓋所有現代量測方法。

- 原6–8 mm稱「含gap」，計算又用層厚加gap；應核對這是厚度或層間距，避免重複加總。

- 原「LV SV−前向流」間接逆流式未區分淨流量、總前向流及適用瓣膜，需核對後才可作操作公式；EF參考範圍與乳頭肌約6%差異也須限定族群及方法。

## 原稿考點（保留原文）

> [!note] 考點：最準確量測 RV 容積與 EF 的工具?
> **Cardiac MR imaging**——cine 短軸堆疊、無幾何假設,為 RV 功能參考標準。[^1]

### 參考來源
[^1]: 心臟 MR 功能評估（Radiopaedia *cardiac MRI*／心臟影像教科書）：cine SSFP 短軸堆疊以 Simpson 法量化,**為 RV/LV 容積與 EF 的參考標準**,優於 echo（幾何假設）、CT（輻射/時間解析）、導管攝影（侵入）。
[^2]: Tier 2 教學文獻整合（PMC 開放全文）：*Cardiac MRI: An Alternative Method to Determine the Left Ventricular Function*（Diagnostics 2023, PMC10137814, doi:10.3390/diagnostics13081437）＋ MRIquestions *Ventricular function*：LV/RV 功能研究以 bSSFP/TrueFISP cine、2/3/4-chamber 定位後取 8–12 層短軸堆疊（自二尖瓣至心尖、整個心動週期）為核心;局部室壁運動於 cine 分節評估;LGE 看疤痕、T1/T2 mapping 看瀰漫病變屬組織特徵化分工。
[^3]: Tier 1/2 指引層級（SCMR 2025 reference values, *J Cardiovasc Magn Reson* 2025, PMC12159681, doi:10.1016/j.jocmr.2025.101868）：成人 LVEF 男 66±7%（53–79）、女 67±6%（55–80）;RVEF 男 60±9%（44–77）、女 63±7%（49–77）;所有容積/質量以 BSA 標準化並男女分列;乳頭肌/肌小樑須一致歸入心肌質量「或」血池容積、不可重複計入。
[^4]: Tier 2 開放文獻（Circ Cardiovasc Imaging 2024 meta-analysis, doi:10.1161/CIRCIMAGING.123.016090,及對應 Simpson 法乳頭肌討論 PMC4044521）：乳頭肌計入血池會高估 EDV/ESV 並略低估 EF;將乳頭肌排除於血池量得之 EF 平均約高出數個百分點（文獻引約 6%）,故乳頭肌/肌小樑處理慣例顯著影響 LV 參數,前後須一致。
[^5]: Tier 1/2 文獻（*Role of CMR in Native Valvular Regurgitation*, Front Cardiovasc Med 2022, doi:10.3389/fcvm.2022.881141;JACC: Cardiovascular Imaging 2021, doi:10.1016/j.jcmg.2020.09.029）：瓣膜逆流以 2D PC velocity mapping 於瓣上垂直切面直接量逆流量/逆流分率,或用 cine SV 減前向流之間接法,VENC 須避免 aliasing,4D flow 為進階全方向流速;心肌應變以 tagging/feature-tracking 量化。
[^6]: Tier 1 主流影像期刊（*Artifacts at Cardiac MRI: Imaging Appearances and Solutions*, RadioGraphics 2024, doi:10.1148/rg.230200, PMID 39745866;dark-rim 補充 MRIquestions）：心律不整/屏氣不佳致 ghosting 與 blurring,可改 real-time free-breathing cine;dark-rim artifact 為 Gibbs 疊加運動之心內膜下一過性低訊號,勿誤判灌注缺損;bSSFP 場不均勻造成 off-resonance banding,3T 尤甚,以 shimming／短 TR／frequency scout 緩解。

## 題目
> [!question]- For which of the following applications CMR is not the gold standard? (2021-331)
> **E（Assessment of coronary atherosclerosis）**——CMR 是量測 LVEF、右心室舒張末容積（cine SSFP 短軸堆疊、Simpson 逐層加總、無幾何假設）與偵測梗塞心肌（LGE）的參考標準，也能準確判定異常起源冠狀動脈的走向；但冠狀動脈粥狀硬化（管壁小斑塊、管腔狹窄）受限於空間解析度與心臟運動，特異度中低，須靠 CCTA 或侵入性血管攝影，CMR 非首選。

## 考題
```dataview
list from #交換 where contains(concepts, "cardiac-mri-function")
```
