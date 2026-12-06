---
source_concept: liver-elastography
source_sha256: e4a5b444a901a220cb892e781f9fefd95a65d53d6a75b8d449fca63d405de97b
publish: false
review_status: needs-physician-review
name: Liver Elastography (Shear Wave / Strain)
subspecialty:
  - US
  - ABD
---

# Liver Elastography (Shear Wave / Strain)

原始概念：[[concepts/liver-elastography]]

> [!warning] 教學改寫草稿・待醫師覆核
> 本次沿用原稿引用，未逐項重新查證。下方來源文字所載的既往查證日期屬原稿記錄，不代表本次重新讀過來源。只借用先建立問題、再逐步解釋的教學方法，不將醫學內容歸於李宏毅。

## 先問量到了什麼，再談纖維化

Elastography 利用組織力學反應評估硬度，但硬度不只受纖維化影響。原題把 strain 與 shear wave 列為彈性影像；tissue harmonics 改善影像品質，navigation／fusion 做影像對位，兩者本身不量硬度。原「替代切片」應理解為提供非侵入評估，不能保證每個情境完全取代病理。[^1]

## 方法、單位與 B-mode 分開認

US 剪力方法含 transient elastography（TE／VCTE／FibroScan）、point SWE（pSWE／ARFI）及 2D-SWE（supersonic）；MR 端為 MRE。原以「波越快、組織越硬」說明剪力波速度，strain 則比較受壓形變，不能視為同樣的絕對硬度讀值。[^1][^3]

原 TE 由外部機械脈衝量測，沒有 B-mode 導引；ARFI、2D-SWE、strain 整合在診斷 US 可即時定位 ROI。ARFI 原約 1 cm³ 小 ROI 以脈衝產生剪力波，B-mode 監測位移算速度。[^2][^7]

US 可報 m/s 或以 E=3ρc² 推算 Young modulus（kPa）；MRE 原報 shear modulus μ，理想關係 E=3μ。不同方法／廠牌切點不可因同為 kPa 就互換；原 SRU 建議跨機台報 m/s，也不表示所有測量條件因此相同。[^2][^3][^4]

## 品質先過關，數字才有意義

| 原方法 | 原量測要求 |
|---|---|
| pSWE／2D-SWE | 禁食約 4 小時、仰臥／左側臥、右臂外展、平靜呼吸閉氣；右葉肋間 seg 5／8，避大血管與膽道；包膜下 1.5–2 cm、深度約 4–4.5 cm，勿深於 6–7 cm；至少 5 次，多採 ≥10 次，中位數並看 IQR |
| TE | 右葉肋間避血管／肋骨；至少 10 次有效測值，IQR／median ≤30%；原以不足 10 次或 >30% 為不可靠 |
| 肥胖時 TE 探頭 | XL 2.5 MHz、35–75 mm；M 3.5 MHz、25–65 mm；XL 可降低失敗率 |

原 M／XL 中位數例為 7.7／7.0 kPa，提醒探頭也改變測量背景。[^1][^4]

## 原切點並列，不能跨表套用

| 原 pSWE／ARFI（病毒性／NAFLD） | 原解讀 |
|---|---|
| <5 kPa／<1.3 m/s | Likely normal |
| <9 kPa／<1.7 m/s | 無臨床徵象時排除 advanced CLD |
| 9–13 kPa／1.7–2.1 m/s | Likely CLD，需要獨立確認 |
| >13 kPa／>2.1 m/s | 提示 advanced CLD；原題約 2 m/s 的方向 |
| >17 kPa／>2.4 m/s | 原提示顯著門脈高壓 |

TE 混合病因常引用 ≥F2 約 7.1、≥F3 9.5、F4 12.5 kPa；病因（病毒、NAFLD、酒精）與設備不同不能通用。MRE 原 ≥F2 常用 3.5 kPa，pre-cirrhotic 評估可優於傳統斷層影像；這不是 US 3.5 kPa 的同一意義。[^1][^2][^3][^4]

## 硬不一定全是纖維：先排混雜因素

急性肝炎、AST／ALT >5 倍、ALT flare、自體免疫性肝炎、酒精性脂肪肝炎或急性損傷，都可能使 LSM 偏高。阻塞性膽汁鬱積、右心衰／Budd–Chiari 造成鬱血也可升高。餐後肝血流、肥胖、腹水及技術條件可能干擾或使量測不可靠，各方法影響不能一概而論。[^1][^3][^4]

## 脾硬度與門脈高壓是另一組用途

原 SSM 因被動鬱血、動脈血流增加與纖維化升高，與 HVPG 相關。USE＋MRE meta-analysis 共 3,952 人，CSPH 敏感度 0.85、特異度 0.86、AUC 0.92；高風險 EV 的 NPV 約 0.88。原認為可協助初篩、減少不必要內視鏡，但不能把 NPV 單獨當安全排除保證。[^5]

原 Baveno VI 用 TE LSM <20 kPa 且 PLT >150 G/L 排除需治療靜脈瘤；TE 10–15 kPa 提示、>15 高度提示 cACLD。原 SSM 對 EV 的 DOR 較單獨 LSM 高，MRE 脾 7.23 kPa、EV AUC 約 0.83；版本、族群與模態均須保留。[^5]

## 待核對：硬度、脂肪與切點概念不能混用

原把 advanced CLD 直接括成肝硬化，並用約 2 m/s 作通用硬化值，需區分臨床分層與組織 F4。原又把「評估脂肪肝程度」列彈性常見功能，需辨認是否其實指附加 attenuation 等測量，而非 stiffness 本身；原血栓偵測非典型用途、主要靠灰階／Doppler 的考點保留。E=3μ 不能保證不同頻率／方法的臨床切點只乘三便互換。部分來源僅摘要、Baveno VI 舊版及各品質／PH 切點尚未本次重新查證。[^6]

## 回顧

先認方法與品質，再看硬度及混雜因素；最後只套該方法、病因、版本的切點，不把同樣寫 kPa 的數字視為同一尺度。[^2][^4]

## 原有考點（原樣保留）

原考點保留供比對；若與上方待核對區相關，仍待醫師與原始來源覆核。

> [!note] 三個考點一次記
> ①測硬度＝**strain＋shear wave**。②量測＝**禁食、右葉 seg 5/8、深度~4 cm**。③硬化閾值 ≈ **2 m/s**（>13 kPa）。[^1]

> [!note] 考點：何者「非」超音波彈性影像常見功能？
> **偵測血管內是否有血栓（D）**——非彈性影像常見功能。分辨良惡性病灶(A)、評估肝硬化程度(B)、評估脂肪肝程度(C)皆為常見功能。[^6]

## 原有參考來源（原樣保留）

[^1]: *Liver elastography*. Radiopaedia.org（摘錄 SRU 共識）。strain 與 shear wave（ARFI）兩類；ARFI 協定：禁食 4h、ROI 包膜下 1.5–2.0 cm、深度 4–4.5 cm 最佳、不深於 6–7 cm、≥5 次取中位；ARFI 閾值 <1.3 m/s 正常、>2.1 m/s（>13 kPa）提示 advanced CLD（實際查證 accessed 2026-06-15）。
[^2]: **Tier 1（全文已讀，via 個人訂閱 pubs.rsna.org，accessed 2026-07-01）** Barr RG, Ferraioli G, Palmeri ML, et al. *Elastography Assessment of Liver Fibrosis: Society of Radiologists in Ultrasound Consensus Conference Statement*. Radiology. 2015;276(3):845-861. https://doi.org/10.1148/radiol.2015150619。重點：**MRE 回報剪力模量（μ）、US 端回報楊氏模量（E），E＝3μ**，兩者不可直接互換；ARFI 於約 1 cm³ ROI 產生剪力波、B-mode 即時監測位移；SRU 共識建議跨機台比較應以 **m/s** 為標準報告單位（非各家 kPa 換算）；共識採兩切點分層（低風險免追蹤 vs 高風險晚期纖維化/肝硬化），中間值為中重度纖維化須追蹤。
[^3]: Srinivasa Babu A, Wells ML, Teytelboym OM, et al. *Elastography in Chronic Liver Disease: Modalities, Techniques, Limitations, and Future Directions*. RadioGraphics. 2016;36(7):1987-2006. https://doi.org/10.1148/rg.2016160042 （PubMed/PMC PMC5584553；**僅讀到開放摘要、全文 PMC 未回傳內文**。引用內容——四模態分類、strain vs SWE 測硬度原理、MRE 在 precirrhotic 階段優於斷層影像、發炎／膽汁鬱積／鬱血等 confounder——為該綜述摘要明列範圍；MRE 3.5 kPa 為文獻常引切點。）
[^4]: Xia B, Wang F, Friedrich-Rust M, et al. *Feasibility and Efficacy of Transient Elastography using the XL probe to diagnose liver fibrosis and cirrhosis*. Medicine (Baltimore). 2018;97(39):e11816. https://doi.org/10.1097/MD.0000000000011816 （PubMed/PMC **開放全文已讀** PMC6181481。TE 品質標準：10 次有效量測、IQR/LSM ≤30%；M vs XL probe 規格（3.5 MHz/25–65 mm vs 2.5 MHz/35–75 mm）與中位數差異 7.7 vs 7.0 kPa；常引切點 ≥F2 7.1、≥F3 9.5、F4 12.5 kPa；ALT flare／急性肝炎高估纖維分期。）
[^5]: Hu Z, Wang Y, et al. *Diagnostic accuracy of spleen stiffness to evaluate portal hypertension and esophageal varices in chronic liver disease: a systematic review and meta-analysis*. Eur Radiol. 2021;31(4):2392-2404. https://doi.org/10.1007/s00330-020-07223-8 （PubMed/PMC **開放全文已讀** PMC7979650。SSM 對 CSPH 敏感度 0.85／特異度 0.86、AUC 0.92；HREV NPV 0.88；MRE 脾硬度切點 7.23 kPa、EV AUC ~0.83；引內文所述 Baveno VI TE LSM <20 kPa＋PLT >150 G/L 規則與 LSM confounder（發炎、膽汁鬱積、肝鬱血）。）
[^6]: Sigrist RMS, Liau J, El Kaffas A, Chammas MC, Willmann JK. *Ultrasound Elastography: Review of Techniques and Clinical Applications*. Theranostics. 2017;7(5):1303-1329. doi:10.7150/thno.18650（2018 交換考題詳解 p.177 引用；Tier 1 綜述）。超音波彈性影像常見功能含分辨良惡性病灶、評估肝臟硬化程度、評估脂肪肝程度；血管內血栓偵測非其常見功能。
[^7]: 官方2020詳解；Ref: What we need to know when performing and interpreting US elastography. Clin Mol Hepatol. 2016 Sep;22(3):406-414.（題目所引）——Transient elastography(TE/FibroScan)依賴體外探頭產生機械脈衝量測，不含B mode影像功能；ARFI、shear wave imaging、strain imaging皆整合於具B mode之診斷超音波系統。

## 原有題目（原樣保留）

> [!question]- 以下各種超音波彈性影像何者不具有B mode的功能？ (2020-265)
> **Transient elastography（A）**——TE/FibroScan依賴體外探頭產生之機械脈衝(mechanical pulse)量測，不含B mode影像導引；ARFI/pSWE、shear wave imaging(2D-SWE)、strain imaging皆整合於具B mode之診斷超音波系統，可即時影像導引ROI放置。[^7]

> [!question]- 請問以下何者"非"超音波彈性影像常見的功能? (2018-269)
> **偵測血管內是否有血栓（D）**——非彈性影像常見功能，需依賴傳統灰階/都卜勒超音波。[^6]

## 考題

```dataview
list from #交換 where contains(concepts, "liver-elastography")
```
