---
source_concept: breast-tomosynthesis
source_sha256: 6b74a0dadfaafd3d18ac7aa396596e4c061245d370937fbca0e294726a1c88e1
publish: false
review_status: needs-physician-review
---

原筆記：[[concepts/breast-tomosynthesis]]

> [!warning] 教學式改寫草稿・待醫師覆核
> 原文引用與考題保留；本輪重新查證範圍另列於文末。未逐項重新核實的原主張不可視為已驗證。

# DBT：用深度資訊減少重疊，效能數字則逐研究比較

本篇先理解 DBT 解決的影像問題，再看合成 2D 的分工，最後把偵測率、recall、PPV 與劑量分開。原稿含數字誤植及引用混用，已在後段保留對照，不能用一句「降低 40%」概括全部效益。

## 一、從一張重疊影像，到可逐層檢查的資訊

2D 乳攝把不同深度組織疊在同一張影像。原稿描述 DBT 以約 **15–60°** 的多角度低劑量投影，重建約 **1 mm** 薄層；角度與重建條件依設備而異。減少 summation 後，可較清楚辨識真病灶、重疊腺體、毛刺與微小葉狀邊緣，原稿並記 contrast-to-noise 改善。[^1][^2]

**合成 2D** 由 DBT 資料產生，原稿以 C-view 為例，供全乳概觀、密度／對稱性與舊片比較；DBT 則逐層 scroll 確認病灶與深度，供標靶 US／切片定位。原稿要求兩者互補，不單讀合成 2D。[^2][^3]

這與 **CEM** 的問題不同：原稿的 DBT 是不注射對比劑、減少形態重疊；CEM 是碘對比劑後雙能量減影，增加攝取／血管相關功能對比。[^2]

## 二、強項與鈣化限制一起讀

| 判讀目標 | 原稿描述的效益或限制 |
|---|---|
| Architectural distortion／spiculation | 更容易辨認與定位，但新增發現不都為癌 |
| Focal asymmetry | 澄清假性重疊，原教材記其 recall 降幅最大 |
| One-view lesion | 深度資訊協助定位，可減少額外影像需求 |
| Microcalcification | 可見度與 morphology／distribution 是不同問題；分散多層可能不利整群判讀，仍須 2D／spot magnification 評估 |

原稿對 DBT 鈣化偵測文獻保留分歧，不應將「未必更好評估形態分布」改成「DBT 看不到鈣化」。2021-001 題後也提鈣化光學密度、擷取方式與動作可能影響個別解析；擷取弧度較大與深度分離的關係，是該題原技術考點，尚待按設備條件核對。[^1][^2][^5]

## 三、效益數字：先標研究，再標分母

| 原稿來源／情境 | 保留資料與限制 |
|---|---|
| OTST／Skaane | 偵測率 6.1→8.0／1000；額外 25 例侵犯癌，約 +40% |
| STORM | 5.3→8.1／1000；false-positive 約 −17% |
| Oslo 原稿摘要 | 整體癌偵測 +27%、侵犯癌 +40% |
| 緻密乳房相關舊資料 | 2D 敏感度 47.8–64.4%；DBT 偵測約 +29% |
| DBT 發現 distortion 的舊資料 | PPV 約 10.2%，FFDM 約 43.4%；各研究 6.8–50.7% |

這些數據來自不同研究與選案，不能直接互相排名或當通用個人受益值。原稿說新增癌多為侵犯癌，並特別強調 ILC；侵犯癌方向與各組織型比例仍應按個別研究區分，「緻密乳房獲益最明顯」也不是單靠 +29% 即可建立的比較結論。[^2][^3][^4]

### 本輪實讀 Friedewald 2014：與原稿引用不一致

PubMed 摘要為 13 中心、454,850 次篩檢的回溯分析。以下為模型調整結果，順序皆為 **2D → 2D＋DBT**：[^rw1]

| 指標 | 實讀摘要數據 |
|---|---:|
| Recall／1000 | 107 → 91 |
| Biopsy／1000 | 18.1 → 19.3 |
| 全部癌偵測／1000 | 4.2 → 5.4 |
| 侵犯癌偵測／1000 | 2.9 → 4.1 |
| 原位癌偵測／1000 | 1.4 → 1.4 |
| Recall 的 PPV | 4.3% → 6.4% |
| Biopsy 的 PPV | 24.2% → 29.2% |

研究支持偵測與 recall 指標改善，但仍要求進一步研究臨床結果。**Recall 的 PPV 分母是被召回者；biopsy 的 PPV 分母是切片者**，不能將 PPV1 解釋為切片陽性比例。[^rw1]

> [!warning] 原資料保留待追溯
> 原稿歸於 Friedewald 的數字為：recall 10.3%（1683/16,264）→10.7%（2254/21,074），p=0.26；癌偵測 1.8→3.8／1000，p=0.005；PPV1 1.8%（26/1478）→3.6%（37/1036），p=0.006。它們不符合本輪所讀摘要，且 10.3→10.7 本身是上升，不是原句的「略降」。保留供核對其他研究來源，不繼續標成此 JAMA 研究結果。[^4]

另一原資料將 callback **10.4%→8.8%** 寫為下降約 24%、OR 1.24。直接依兩比例計算是下降 **1.6 個百分點、相對約 15.4%**；24% 與 OR 的分析方向可能另有條件，待核對，不能互換。原篇開頭「recall 降約 40%」亦未建立相符來源。[^3]

## 四、效能提升也有工作流程成本

原稿記判讀時間 2D 約 **45 秒**、合併 DBT 約 **91 秒**，約兩倍；檔案 DBT **200–450 MB**、FFDM **8–24 MB**，需要對應工作站與儲存。這是原研究／技術年代的量級，不是所有現行設備固定容量與時間。[^2][^4]

動作可能降低解析度，原稿特別提 step-and-shoot motion artifact；手術夾／標記可有 ripple，皮膚摺可造成假性增厚。逐層辨認時不要把這些偽影當真病灶。[^2]

## 五、劑量比較必須先說採哪種組合

原稿分別記：額外兩個 DBT view 可使劑量約倍增；合成 2D 取代額外 FFDM 可減約 **45%**，而合成 2D＋DBT 與 FFDM＋DBT 準確度相當。這些是不同方案的比較，不互相矛盾，也不能不看分母就只說 DBT 劑量較高或較低。[^2][^3]

原題記標準假體平均乳腺劑量 **≤3 mGy／view**，並答 2D、3D、2D＋3D 都未超過。這個答案原樣保留，但本輪沒有逐設備、模式或現行 QC 規範重新驗證，**不能把題目結論推成所有合併檢查、所有乳房厚度都必定低於同一值**。[^4]

## 回到原題

鈣化題考的是形態／分布不因薄層而自動更佳；其他題分別考侵犯癌、兩倍判讀時間、約 8／1000 偵測率與 focal asymmetry。原正文另寫 2016-152／153，實際附題為 2016-271 等，題號對應待核對；沒有改動原題區。

### 本輪查證範圍

新增僅為 Friedewald PubMed 摘要資料及對原數字的算術檢查。其餘研究、技術效能與劑量規範仍沿用原引用待核實，不宣稱本輪讀過全部全文。

[^rw1]: Friedewald SM, et al. *Breast cancer screening using tomosynthesis in combination with digital mammography*. JAMA. 2014;311(24):2499–2507. DOI 10.1001/jama.2014.6095；[PubMed 25058084](https://pubmed.ncbi.nlm.nih.gov/25058084/)。2026-09-09 於瀏覽器實讀摘要，新增限研究設計、調整後指標及臨床結果限制；原稿不符的數字另列保留。


### 原筆記參考來源（原樣保留）

[^1]: （Tier 輔助）*Digital breast tomosynthesis*. Radiopaedia.org（實際查證 accessed 2026-06-17）：DBT 以薄切片消除 summation,**改善腫塊形態與 architectural distortion 分析、降低 recall**;改善微鈣化「可見度」但**未提升其形態/分布評估**（masses 與 distortion 才是 morphological 分析受益者）。
[^2]: （Tier 2，免費 PMC review）Gao Y, et al. *Digital Breast Tomosynthesis: an Overview*. PMC8272763（accessed 2026-06-29）：多角度 15–60° 低劑量投影重建 ~1 mm 薄層去 summation;緻密乳房偵測率 +29%;OTST 6.1→8.0、STORM 5.3→8.1/1000、STORM false-positive −17%;DBT 偵測 architectural distortion 惡性率 10.2% vs FFDM 43.4%（各研究 6.8–50.7%）;synthesized 2D 劑量降 ~45%;DBT 單獨不可靠評估微鈣化、spot magnification FFDM 仍必要;判讀時間約倍增、檔案 200–450 MB、加 2 view 劑量增約 2 倍、step-and-shoot motion artifact、手術夾 ripple/皮膚假性增厚偽影。
[^3]: （Tier 2，免費 PMC review）Hooley RJ, et al. *Digital Breast Tomosynthesis: Lessons Learned from Early Clinical Implementation*. PMC4319526（accessed 2026-06-29）：callback 10.4%→8.8%（約 −24%,OR 1.24,P<.001）;Oslo 試驗整體癌偵測 +27%、侵襲癌 +40%;判讀時間約倍增;微鈣化偵測文獻分歧;synthesized 2D 與 DBT＋傳統 2D 準確度相當,可免額外曝照;逐層 scroll 定位病灶深度供標靶處置。

[^4]: Friedewald SM, et al. *Breast Cancer Screening Using Tomosynthesis in Combination With Digital Mammography.* JAMA 2014;311(24):2499-2507（Tier 1 原始研究；2018 交換考題詳解 p.12 引用）。DBT+FFDM 併用 recall rate 10.7% vs FFDM 單獨 10.3%(p=0.26)；癌偵測率 3.8/1000 vs 1.8/1000(p=0.005)；PPV1 3.6% vs 1.8%(p=0.006)。2019 交換考詳解另引 Skaane P et al. Comparison of digital mammography alone and digital mammography plus tomosynthesis in a population-based screening program. Radiology 2013;267:47-56：判讀時間 45秒(2D) vs 91秒(2D+3D，約2倍)；偵測率 6.1(2D) vs 8.0(2D+3D)/1000；額外偵測25例侵襲癌（約增40%）。
[^5]: 2019 交換考詳解；Breast Tomosynthesis E-Book, p.28：Tomosynthesis 對 focal asymmetry 陽性病灶之 recall rate 降幅最大。


## 題目
> [!question]- 關於DBT乳房診斷應用,何者有誤? (2016-271)
> **「DBT薄切片使微鈣化個別形態評估更佳」有誤（D）**——薄切片提升鈣化可見度但分散多層,並未提升形態評估。architectural distortion顯示佳、focal asymmetry確認、one-view定位皆正確。[^1][^2]

> [!question]- ACR 規定每張乳房攝影平均乳腺劑量於標準假體下不得超過 3mGy，下列哪一項檢查超過規定劑量? (2018-447)
> **以上皆未超過（D）**——2D 乳房攝影、3D 斷層攝影、2D+3D 併用（每一模式/每一 view）之平均乳腺劑量皆**未超過 3 mGy** 規定。[^4]

> [!question]- 2D 乳房攝影與 3D 乳房斷層攝影相比，篩檢婦女額外發現乳癌最多的類型為? (2018-448)
> **侵犯性乳癌（B）**——DBT 額外偵測之乳癌以侵犯性乳癌為主（尤其較多侵犯性小葉癌 invasive lobular carcinoma），非原位癌。[^4]

> [!question]- 2D 乳房攝影與 3D 乳房斷層攝影相比，3D 判讀時間為 2D 幾倍? (2018-449)
> **2 倍（B）**——DBT 判讀時間約為 2D 之 2 倍（45 秒 vs 91 秒，Skaane Radiology 2013）。[^4]

> [!question]- 目前 2D 乳房攝影篩檢每千人約 6 個乳癌，改用 3D 斷層攝影後預測每千人可發現幾個乳癌? (2018-450)
> **8 人（C）**——由每千人 6.1 例提升至約 8.0 例（Skaane Radiology 2013;267:47-56）。[^4]

> [!question]- Tomosynthesis 最可減少何種陽性病灶的 recall rate? (2018-451)
> **Focal asymmetry（C）**——DBT 薄層去除組織重疊，最能澄清單純因組織疊影造成的假性局部不對稱，故 focal asymmetry 之 recall rate 降幅最大。[^5]

> [!question]- Which of the following statement about digital breast tomosynthesis (DBT) is **wrong**? (2021-001)
> **E（None of the above——A–D 皆正確）**——A：X 光管弧形角度範圍越大，斷層資訊越多、切層分離／z 軸解析越好，正確；B：DBT 篩檢多增加的是侵犯癌（尤其侵犯性小葉癌）而非 DCIS，正確；C：DBT 降低 asymmetry／focal asymmetry 的 recall（薄層去除疊影），正確；D：微鈣化的個別解析會因鈣化的光學密度、DBT 擷取方式與較長擷取時間的移動而受損，正確。四項皆對，故選 E。

## 考題
```dataview
list from #交換 where contains(concepts, "breast-tomosynthesis")
```
