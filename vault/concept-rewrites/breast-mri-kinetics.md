---
source_concept: breast-mri-kinetics
source_sha256: 6fa5db55b76841d352cf5ecac8188f62bb2de399aaaedec69c2ae26e64f73621
publish: false
review_status: needs-physician-review
---

原筆記：[[concepts/breast-mri-kinetics]]

> [!warning] 教學式改寫草稿・待醫師覆核
> 原文引用與考題保留；本輪重新查證範圍另列於文末。未逐項重新核實的原主張不可視為已驗證。

# Breast MRI kinetics：把「升得多快」與「後來往哪走」拆開

本篇的核心問題是：一個病灶注射後變亮，這個變化如何增加或降低疑慮？先看 **初期上升**，再看 **延遲期走向**；接著把曲線放回形態、背景實質與其他序列，最後處理原題的門檻與答案爭議。這樣可避免把 washout 背成癌症的同義詞。[^1][^2][^3]

## 一、先看初期，再看延遲期

原稿以注射後約 2 分鐘區分 initial 與 delayed phase，另描述早期峰值約 2–3 分鐘。初期用 slow／medium／fast 描述上升幅度或速度；延遲期則依訊號續升、趨平或下降分類。這些時間是原稿的評估框架，不能與每個掃描協定完全畫上等號。[^1][^2]

| 延遲期型態 | 先用文字理解 | 原稿的量化操作例 |
|---|---|---|
| Type I：persistent | 初期上升之後，仍繼續增加 | 再增加 >10% |
| Type II：plateau | 初期上升之後，變化趨平 | 變化在 ±10% 內 |
| Type III：washout | 初期上升之後，從峰值下降 | 較峰值下降 >10% |

原考點以 **>10% 而非 >20%** 描述 washout；但原稿自己也註明這是 CAD／定量 DCE 的操作門檻，Atlas 的曲線分類主要是質性描述，各文獻數字有差異。不要把操作例寫成所有版本唯一硬門檻。[^1][^2]

初期數值也要連同時間窗一起讀：原文獻例為 **90 秒內增加 >90%** 屬 rapid；2021-011 題後則記 **前 2 分鐘 slow <50%、fast >100%**。兩套時間窗與門檻保留，不能任意互換，來源定義仍待逐項核對。[^2]

## 二、曲線只是風險線索，不是病理答案

原稿的方向是 slow＋persistent 較偏良性，fast＋washout 較可疑，plateau 則良惡皆可。纖維腺瘤常有 fast wash-in，washout 不常見但可能出現；papilloma 也可有可疑曲線。反過來，約 9% **惡性病灶**可呈 persistent，不能改讀成「persistent 病灶有 9% 惡性」。[^1][^5]

原腳註另保留 plateau 約 64%、washout 約 87% 為惡性的數字。這些是原題引用的特定資料，與「惡性中各曲線的比例」分母不同，也不能直接套用到每個待判病灶。[^9]

## 三、先描述病灶，再決定曲線有多少幫助

| 對象 | 原稿要求先描述什麼 | 原稿列出的可疑線索 |
|---|---|---|
| Mass | Shape：oval／round／irregular；margin：circumscribed 或 irregular／spiculated；internal enhancement：homogeneous／heterogeneous／rim | Irregular shape、spiculated margin、rim enhancement |
| NME | Distribution：focal／linear／segmental／regional／diffuse；internal pattern | Segmental／linear 分布，clustered ring；homogeneous 較偏良性 |

原稿反覆強調「形態可疑，不因良性曲線而安心」，並寫成「無論曲線皆應切片」。這句應在完整可疑影像評估與實際處置情境理解；本輪保留原主張，沒有將任一單獨形態詞變成無條件切片指令。NME 本來就有良惡性重疊。[^3][^7]

### NME 與 DCIS 的舊考點資料

原 2021 詳解列分布惡性率：segmental 約 78%、ductal 約 60%、linear 約 31%、focal <25%、regional 約 21%，diffuse 多偏良性。這是特定舊資料的排序；其中 ductal 是原來源用語，不能未經版本核對就當作現行獨立分類。[^9]

DCIS 的動力學可不具鑑別力，尤其 low-grade；原稿記載不少 DCIS 無 washout、初期強化較慢，因此反對「DCIS 一般比侵犯癌強化更快」。本篇也保留 MRI 對 DCIS 敏感度約 40%–100% 的舊綜述範圍，並要求對照 mammography 的微鈣化所見。[^7][^9]

## 四、確認你量到的是哪裡、何時

原稿的 ROI 取病灶中早期強化最快、延遲 washout 最明顯的至少數個 pixel，報告最可疑的 **worst curve**。Temporal resolution 影響時間—訊號曲線品質，原文另以約 12 分鐘取得完整 TIC；此時間保留為來源協定描述，不是所有 MRI 必須固定 12 分鐘。[^2]

原考點把標準動力學描述整理成 initial peak／slow-medium-fast 加 delayed pattern，不把 time to peak 列入該描述組合。這不等於 TTP 在其他研究或技術分析中不存在；本篇只保留原考點的範圍。CAD 或類神經網路 clustering 可輔助強化評估，不能把考題讀成「電腦不能協助」。[^7]

## 五、背景 BPE 也會有曲線

BPE 是原稿所述正常纖維腺體對 gadolinium 的背景強化，分 minimal／mild／moderate／marked，另看對稱性。典型為雙側對稱、瀰漫、slow early＋persistent delayed；但 moderate／marked、非對稱或非瀰漫的 BPE，也可能 rapid early＋plateau／washout，遮蔽或模擬病灶。[^4]

原稿稱 BPE「對判讀表現影響小」，又提到乳癌風險與治療結果的關聯；這些不同研究面向不能合成「BPE 不影響判讀」的通則。原稿並建議篩檢排在週期第 7–14 天，屬待核對的排程主張；[[concept-rewrites/breast-mri-bpe]] 已另列本輪實讀研究對固定週期排程的限制，本篇不重新宣稱該時段適用所有人。

## 六、小亮點、T2 與牽引徵象的陷阱

- **Focus**：原稿定義通常 <5 mm、太小無法評估內部形態的 enhancing dot，可良可惡。Rapid rise＋washout 及與前次相比增大，是原稿列出的警訊。[^8]
- **Fatty hilum 的矛盾**：本篇原稿將「無 fatty hilum」列為 focus 惡性線索；[[concepts/breast-mri-focus-characterization]] 卻強調脂肪門是淋巴結描述，非 focus 的良性判斷依據。本輪保留此衝突待核對，不把它整理成新的惡性判準。[^8]
- **T2 高訊號**：原稿以 viable 強化部分 T2 高訊號偏良性作線索，但 myxoid fibroadenoma 與 medullary cancer 可重疊，後者約 60% 呈等／高 T2 訊號。因此 T2 不能可靠區分這兩者。[^7]
- **Margin 與 hook sign**：原綜述記 irregular／spiculated margin 的 PPV 約 84–91%，不是題目中的 60–70%。Hook sign 是從病灶朝胸肌的 desmoplastic tethering，原資料惡性 29.3%、良性 3.2%，方向偏惡性。這些仍是特定舊研究數據。[^7]
- **Architectural distortion**：原稿說不強化者可為 radial scar，強化者高度提示侵襲癌；保留作比較線索，不能僅由有無強化定診。[^7]

## 七、縮短協定與輔助序列各自解決什麼問題？

原稿的 abbreviated MRI 核心為 early post-contrast T1WI＋MIP，重點是用足以回答特定臨床問題的序列，而非任意截短。它記載與全協定 BI-RADS 分類一致性高，可加 T2 看囊腫、發炎等形態資訊，也可加 DWI／ADC；低 ADC／restricted diffusion 是輔助線索，不能單獨定診。[^6]

| 原稿引用的 2023 分類 | 組成與取捨 |
|---|---|
| Short：FAST | 注射前＋first postcontrast subtraction，較高空間解析度，以形態為主 |
| Short：UF | 連續早期系列，較高時間解析度、較低空間解析度 |
| Abridged | FAST 或 UF 加選定額外序列 |
| Abridged noncontrast | 以 DWI 等非顯影序列為主 |

原稿將用途列為篩檢／監測、改善可近性與耐受度，以及選定的性質未定微鈣化評估、術前局部分期。這些診斷用途需核對適用條件，尤其不能與其他篇舊考題對微鈣化的否定句直接互換。[^6]

1H-MRS 的 choline peak 升高，在原稿中代表細胞增生、偏惡性；它仍是輔助指標，不是單峰出現就確診癌。[^1]

## 八、臨床用途與原題答案分開記錄

原稿將顯影乳房 MRI 用於高風險篩檢、術前分期、新輔助化療反應與腋下轉移尋找原發；施打釓前評估腎功能與過敏史。其舊綜述敏感度多約 90%、特異度相對受限，影像負責風險分層及引導切片，最終仍依病理確認。[^4][^6][^7]

原題保留四個學習焦點：2016-287 檢查 focus 的曲線措辭；2021-011 的 persistent 應續升而非不變；2018-010 選 persistent 較偏良性；**2021-010 官方記錄 A 與原稿主張 D 不一致，仍需醫師覆核原答案卷**。本輪沒有修改原題答案，也沒有把單純 <5 mm 當成 focus 的充分條件。

### 本輪查證範圍

本篇重寫並整併原稿，未新增外部醫學事實或宣稱重讀全部來源。早期百分比、曲線機率分母、舊 NME 分類、BPE 排程、focus 脂肪門與原答案衝突均保留明確疑義；原腳註中含不完整或摘要層級引用，仍需後續來源覆核。


### 原筆記參考來源（原樣保留）

[^1]: *Breast MRI enhancement curves*（Kuhl curves）. Radiopaedia.org（輔助層級,實際查證 accessed 2026-06-20）：type I persistent（續升、偏良性,**~9% 惡性仍可呈此**）、type II plateau（concerning）、type III washout（峰後下降、**strongly suggestive of malignancy**）。延遲期 washout 量化常用門檻為峰後**下降 >10%**（CAD/定量 DCE 操作型定義;BI-RADS Atlas 與 Radiopaedia 主要以曲線型態質性描述,非硬性 % 門檻）。1H-MRS choline 升高為細胞增生（惡性）指標。
[^2]: Cheng L, Li X. Breast magnetic resonance imaging: kinetic curve assessment. *Gland Surg* 2013;2(1):50-53. PMC4115717（開放全文已讀,accessed 2026-06-29）：初期相以注射後約 2 分鐘為界;90 秒內峰值上升 >90% 為 rapid enhancement,高度提示惡性;延遲期 type I/II/III（persistent/plateau/washout）;**時間解析度為 TIC 品質主要決定因子**;完整 TIC 約 12 分鐘;ROI 取病灶強化最快、washout 最明顯處至少數 pixel。
[^3]: Macura KJ, et al. 與 ACR BI-RADS MRI lexicon 相關之形態 vs 動力學文獻（依摘要與搜尋層級,未讀全文,accessed 2026-06-29）：BI-RADS MRI 以形態為主軸（mass: shape/margin/internal enhancement;NME: distribution/internal pattern）;**形態懷疑惡性者無論動力學皆應切片**,動力學主要對形態良性病灶加分;clustered ring enhancement、segmental/linear NME、rim enhancement、spiculated margin 偏惡性。對應文獻：BI-RADS-MRI: A Primer, AJR 2006;186:1718（doi:10.2214/AJR.05.0572）。
[^4]: *Background Parenchymal Enhancement on Breast MRI: A Comprehensive Review*. PMC7207072（開放全文,依摘要與內文段落層級,accessed 2026-06-29）：BPE 分 minimal/mild/moderate/marked 與對稱性;典型為雙側對稱瀰漫、slow early + persistent delayed;moderate/marked 或非對稱者可 rapid early + plateau/washout;對判讀表現影響小,但與乳癌風險、治療結果相關。
[^5]: *Utility/diagnostic validity of abbreviated breast MRI* 等比較研究（依摘要層級,未讀全文,accessed 2026-06-29）：fibroadenoma 常見 fast wash-in,但 **washout 不常見**;washout kinetics 典型提示惡性——良性病灶出現 washout 為判讀陷阱。
[^6]: **Tier 1（全文已讀，via 個人訂閱 pubs.rsna.org，accessed 2026-07-03）** Mann RM, et al. *Abbreviated Breast MRI: State of the Art*. *Radiology* 2023. doi:10.1148/radiol.221822。abbreviated 核心為 early post-contrast T1WI + MIP,因病灶顯著度與癌偵測主要由早期強化驅動;與全協定 BI-RADS 分類一致性高;常加 T2WI（形態）、DWI/ADC（restricted diffusion 鑑別良惡、減少不必要切片）。**abbreviated＝針對單一臨床問題選擇性用足夠序列（非單純截短）**；適應症含篩檢/監測、性質未定微鈣化評估、術前局部分期。**三型分類**：short protocols（**FAST＝first postcontrast subtracted，高空間解析、以形態為主；UF＝ultrafast，時間解析高但空間解析較低之連續早期系列**）、abridged protocols（FAST/UF＋選定額外序列）、abridged noncontrast（以 DWI 等非顯影序列為主）。
[^7]: 官方 2017 詳解；Kuhl C. The Current Status of Breast MR Imaging Part I/II. RadioGraphics 2006;26(6):1719-34（乳房 MRI 判讀綜述）：kinetic curve 含 initial peak＋delayed phase（不含 time to peak）;T2 高訊號偏良性但無法可靠分 myxoid fibroadenoma 與 medullary cancer（後者也常 T2 高）;敏感度 ~90%、DCIS 40-100%、CAD 可輔助、特異度較低;margin 最具預測性、spiculated PPV 84-91%、segmental 78% 惡性;hook sign（架構扭曲 desmoplastic tethering）提示惡性（惡性 29.3% vs 良性 3.2%）。
[^8]: 官方2016詳解；ACR BI-RADS Atlas 2013（題目所引）——focus為enhancing dot通常<5mm，可能良性或惡性；惡性可疑特徵為無fatty hilum、動力學rapid rise with washout(type 3，非persistent/plateau)、與前片比較增大。
[^9]: 官方 2021 詳解（enhancing lesion in breast MRI）；與 Radiopaedia《Breast MRI enhancement curves》及 ACR BI-RADS MRI lexicon 一致（accessed 2026-07-10）——NME 各分布惡性率：focal <25%、ductal ~60%、linear ~31%、segmental ~78%、regional ~21%、**diffuse 多為良性**；DCIS 動力學常不具鑑別力（尤其 low-grade），多無 washout、初期強化偏慢；Type II plateau ~64%、Type III washout ~87% 為惡性型態（rapid upslope + plateau/washout 屬惡性而非良性）。


## 題目
> [!question]- 以下關於Breast MRI lexicon中"focus"的敘述，何者有誤？ (2016-287)
> **「focus惡性feature為無fatty hilum、persistent/plateau dynamics、與前片比較增大」有誤（C）**——惡性動力學特徵應為rapid rise with washout(type 3)，非persistent/plateau。focus為<5mm enhancing dot、可能良性或惡性皆正確。[^8]

> [!question]- According to the ACR BI-RADS Atlas® 5th Edition, which description of the Kinetic Curve Assessment is **not** true? (2021-011)
> **C（persistent＝訊號在初始上升後不隨時間變化）**——persistent（type I）的定義是初始上升後訊號**持續緩慢增加（>10%）**，而非「不隨時間變化」（後者較接近 plateau）。其餘正確：初期 slow 為前 2 分鐘上升 <50%（A）、fast 為上升 >100%（B）、delayed 期 washout 為自最高訊號下降 >10% 且特別標為可疑（D）。

## 題目
> [!question]- 請問關於breast MRI的kinetic enhancement curve assessment，下列何者為真? (2018-010)
> **Persistent type favored benign lesion over malignancy（A）**——type I persistent(續升)偏良性(惟約9%惡性仍可呈此)。plateau型良惡皆可(非專指惡性)、washout型偏惡性而非血管瘤，故B/C為偽。[^1]

> [!question]- Which of the following statement about breast MRI is true? (2021-010)
> **⚠️ 官方記錄答案為 A，但依醫學事實應為 D，需醫師覆核原始答案卷。** 依醫學事實：**D「lesions <5mm 稱為 focus/foci」為真**（BI-RADS lexicon：focus 為 <5 mm 之 enhancing dot）。其餘皆偽——**A**「rapid initial upslope + delayed plateau/washout 較可能為良性」錯，plateau/washout 屬**惡性**型態（plateau ~64%、washout ~87% 為惡性）；**B**「diffuse enhancement 常被認為惡性」錯，diffuse NME 多為良性；**C**「DCIS 一般比侵犯癌強化更快」錯，DCIS 動力學常較慢、無 washout。故正解為 D 而非 A。[^1][^8][^9]

## 考題
```dataview
list from #交換 where contains(concepts, "breast-mri-kinetics")
```
