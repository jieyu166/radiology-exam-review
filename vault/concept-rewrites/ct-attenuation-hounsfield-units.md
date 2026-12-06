---
source_concept: ct-attenuation-hounsfield-units
source_sha256: 69504b648d634ea4407594e05326fb9c4e4e6433f5d9b9b4fb7e3ff724bd4b60
publish: false
review_status: needs-physician-review
name: CT Attenuation — Hounsfield Units
subspecialty:
  - Physics
---

# CT Attenuation — Hounsfield Units

原始概念：[[concepts/ct-attenuation-hounsfield-units]]

> [!warning] 教學改寫草稿・待醫師覆核
> 本次沿用原稿引用，未逐項重新查證。下方來源文字所載的既往查證日期屬原稿記錄，不代表本次重新讀過來源。只借用先建立問題、再逐步解釋的教學方法，不將醫學內容歸於李宏毅。

## CT 量到衰減，再把它換成一個共用刻度

HU 不是像素質量或直接的物理密度，而是相對水與空氣標準化的衰減值。原稿公式：**HU = 1000 × (μ−μwater)/(μwater−μair)**，使水為 0、空氣為 −1000；這是定義基準，不是反覆量測後恰好得到的數字。μ 有 cm⁻¹ 單位，HU 則無因次。[^1][^2]

## 第一步：分開影像的物理量與顯示灰階

CT 重建 X-ray attenuation 的空間分布；原始 transmission 與最後顯示的衰減圖不是同一層。調 window／level 改變明暗，不改底層 HU，量測需用 ROI。命名紀念 Godfrey Hounsfield，與 Allan Cormack 共獲 1979 Nobel 醫學獎，但刻度只冠 Hounsfield，不表示他是唯一發明者。[^1][^2][^4]

## 第二步：同一材料的 HU 也受能量影響

衰減與原子序、光子能量及密度相關。診斷能量下有 photoelectric 與 Compton 成分；原稿以高 Z 材料如骨／碘隨 kVp 升高 HU 可下降，說明不能把 HU 當純密度尺。多能光束穿過物體時低能光子優先被移除，beam hardening 也影響 CT 值準確度；雙能量／光子計數 CT 利用能量差異作材料分析。[^4]

## 第三步：數字用來定向，仍要記量測情境

| 原稿材料／應用 | HU 或分數 |
|---|---|
| 空氣、水 | −1000、0 |
| 多數軟組織 | 原稿概括 −100 至 +100 |
| 脂肪、單純液體、急性血 | −100 至 −50；約 0；+50 至 +70 |
| 正常肺 | −700 至 −950 |
| 緻密耳蝸骨、金屬 | 約 2000；>3000 |
| 骨／鈣化／對比劑 | 可達數百以上 |
| 冠狀 CTA 原稿目標 | 250–300，非 800 |
| 冠狀斑塊原稿例值 | 低密度約 40、纖維約 90、鈣化 >130 |

冠狀 CTA 原稿以過度增強 >500 HU 可能妨礙斑塊／鈣化評估，所引研究依體重、BMI、心率個別化注射降低過度增強；目標與材料閾值不宜脫離掃描條件。[^1][^2][^3]

Agatston 是分數、不是單一 ROI 的 HU：原稿分 0、1–10 minimal、11–100 mild、101–400 moderate、>400 severe，另列 >160 與 MACE 風險增加。這些分層與 HU 材料表須分開記。[^1]

## 第四步：WW 寬，是容納更多 HU，不是提高對比

WW 越寬顯示範圍越大、灰階對比較低，適合空氣與血管或皮質骨等衰減差很大的區域；窄窗適合相近軟組織。原稿常用設定如下，仍依機構／廠商而變：[^5]

| 區域 | W／L |
|---|---|
| 腦 | 80／40 |
| 縱膈 | 350／50 |
| 肺 | 1500／−600 |
| 肝 | 150／30 |
| 骨 | 1800／400 |
| 顳骨 | 2800–4000／600–700 |

2021-107 的選項為肺、腦、縱膈與肝，因此肺窗最寬；不能把這個答案推成所有 CT 視窗裡肺窗永遠最寬。[^5]

## 待核對：單位、近似關係與通用門檻

原稿把 tube voltage 寫成 keV／kVp 並列，兩者不是相同單位；光電衰減「∝Z、與 E 成反比」是過度簡寫，不能拿來作完整定量公式。冠狀 CTA 250–300、>500、斑塊 >130 與 Agatston >160 的使用情境需回查，未於本輪更新成通用臨床閾值。[^1][^3][^4]

## 原有考點（原樣保留）

原考點保留供比對；若與上方待核對區相關，仍待醫師與原始來源覆核。

> [!note] 考點：關於CT attenuation何者正確？
> **正常肺實質約 −700 至 −950 HU（D）**——正確。HU 以 Hounsfield 單獨命名（非唯一發明者，A 誤）；HU 為衰減係數之線性轉換、非直接與物理密度線性相關（B 誤）；冠狀動脈 CTA 最佳血管內強化約 250-300 HU 非 800（C 誤）。[^1][^2]

## 原有參考來源（原樣保留）

[^1]: 官方 2020 詳解；Ref: Weissleder R, et al. Primer of Diagnostic Radiology, 5th ed., p.4（題目所引）——HU 以 Hounsfield 命名（Cormack 共獲諾貝爾但 CT 值未冠其名）；HU 為衰減係數經線性轉換、非直接等同密度；冠狀 CTA 最佳血管內強化 250-300 HU；正常肺 −700~−950 HU；Agatston 分級（0/1-10/11-100/101-400/>400）、>160 分 MACE 風險增加。
[^2]: *Hounsfield unit*. Radiopaedia.org, rID-38181, DOI 10.53347/rID-38181（輔助來源）——HU 為無因次量、**衰減係數之線性轉換**；**水 = 0、空氣 = −1000 HU**（任意指定）；刻度 −1000（空氣）、−100~+100（多數組織）、~2000（緻密骨）、>3000（金屬）；顯示由 window/level 決定。
[^3]: **Tier 1** Zhu X, Zhu Y, Xu H, et al. *An individualized contrast material injection protocol with respect to patient-related factors for dual-source CT coronary angiography*. Clin Radiol 2013;69(2):e86-92（據 PubMed，DOI [10.1016/j.crad.2013.09.018](https://doi.org/10.1016/j.crad.2013.09.018)，實際查證 accessed 2026-07-03）——冠狀動脈 CTA 之對比劑注射協定依 **體重/BMI/心率個別化**可降低個體差異與**動脈過度強化（over-opacification，定義為衰減 >500 HU）之發生率**；佐證本檔「冠狀 CTA 目標強化 250-300 HU、過高遮蔽鈣化」之臨床要點。原「官方詳解／Radiopaedia only」弱來源已由本次期刊查核升級。
[^4]: **Tier 1（RadioGraphics）** Leng S, Bruesewitz M, Tao S, Rajendran K, Halaweish AF, Campeau NG, Fletcher JG, McCollough CH. *Photon-counting Detector CT: System Design and Clinical Applications of an Emerging Technology*. RadioGraphics 2019;39(3):683-702（DOI [10.1148/rg.2019180115](https://doi.org/10.1148/rg.2019180115)，STATdx/RSNA 全文查證 accessed 2026-07-05）——CT 衰減物理：診斷能量範圍內以**光電效應（衰減 ∝ 有效原子序 Z、與光子能量 E 成反比）與康普頓散射**為主；因使用多能量（polyenergetic）光束，穿過物體時**低能光子被優先衰減、有效能量往高端位移（beam hardening）**，並影響鄰近軟組織之 **CT 值準確度**——支持本檔「HU 受光子能量/kVp 影響、高 Z 物質（骨/碘）HU 隨管電壓上升而下降」及「CT 影像呈現的是 X 光衰減分布」之要點。
[^5]: **Radiopaedia（公開）**：*Windowing (CT)*. rID-52108（DOI [10.53347/rID-52108](https://doi.org/10.53347/rID-52108)），https://radiopaedia.org/articles/windowing-ct （accessed 2026-07-10）。window width＝影像中 CT 值的顯示範圍，寬窗顯示更寬範圍、對比較低；**寬窗（400–2000 HU）用於衰減差異大的區域（肺、皮質骨）**，窄窗（50–350 HU）用於衰減相近之軟組織；典型值 腦 W80/L40、肺 W1500/L−600、縱膈 W350/L50、肝 W150/L30、骨 W1800/L400。佐證「肺窗 window width 最寬」之考點。

## 原有題目（原樣保留）

> [!question]- About CT attenuation, which one is CORRECT (2020-307)
> **Normal lung parenchyma is about −700 to −950 HU（D）**——正確。HU 以 Hounsfield 單獨命名（非唯一發明者）、HU 非直接與物理密度線性相關（為衰減係數之線性轉換）、冠狀 CTA 最佳血管內強化約 250-300 HU 非 800，其餘皆錯。[^1][^2]

> [!question]- 有關 Hounsfield Units (HU) 的敘述，何者正確？（2022-297）
> A. HU的單位與衰減係數 (attenuation coefficient) 相同，皆為 cm⁻¹
> B. 一般來說，掃描參數 tube voltage (keV) 設定越高，骨骼的 HU 數值也越高
> C. 水的 HU 數值為0，是反覆觀測的經驗數值
> D. 空氣的 HU 數值為 -1000，是被定義的
>
> **答案：D**。空氣 −1000 HU 與水 0 HU 皆為 **HU 定義式所指定之基準**（HU = 1000×(μ−μ_water)/(μ_water−μ_air)），非經驗觀測值（C 誤、D 正確）。HU 為經線性轉換之**無因次量**，與衰減係數（單位 cm⁻¹）單位不同（A 誤）。提高管電壓（kVp）使光束變硬、光電效應（∝Z、與能量成反比）減弱，**骨骼等高原子序物質之衰減與 HU 反而下降**，非上升（B 誤）。[^1][^2][^4]

> [!question]- CT images depict patterns of:（2022-351）
> A. X-ray attenuation（X-ray transmission / Pixel mass / Voxel density）
>
> **答案：A（X-ray attenuation）**。CT 影像重建呈現的是各體素之**X 光衰減（衰減係數）空間分布**，再以 HU 線性轉換顯示；並非 X 光穿透率、像素質量或體素密度本身。[^1][^2][^4]

> [!question]- CT images depict patterns of:（2022-405）
> A. X-ray attenuation（X-ray transmission / Pixel mass / Voxel density）
>
> **答案：A（X-ray attenuation，關鍵）**。CT 重建各體素之衰減係數（μ）空間分布並以 HU 線性轉換顯示；X 光穿透率（transmission）是偵測器原始量、非影像所呈現的量，pixel mass／voxel density 亦非直接呈現量。[^1][^2][^4]

> [!question]- Which CT image most likely uses the greatest display window width? (2021-107)
> **C（Chest lung，肺窗）——正確答案。** window width 是顯示的 CT 值範圍；**肺內空氣與血管衰減差異極大，需最寬的視窗（典型 W:1500 HU）**才能同時顯示，故肺窗使用的 window width 最大。相較之下腦（tissue）W:80、縱膈 W:350、肝 W:150 皆為窄窗，用於衰減相近的軟組織。寬窗＝範圍大、對比低。[^1][^5]

## 考題

```dataview
list from #交換 where contains(concepts, "ct-attenuation-hounsfield-units")
```
