---
title: NR Summary 圖首批 10 篇來源查核
checked_date: 2026-09-05
publish: false
status: source-check-with-wording-adjustments
---

# 首批 10 篇圖中文字查核

本次核對 `vault/summary-graphics/briefs/` 指定 10 篇的 4–5 句文字；沒有修改 brief、概念原文或生成圖。優先使用原始研究／病理病例與作者機構資料，必要時以 NCBI 官方章節補充。來源型態逐項列明，不能把綜論當成原始研究。依 web 返回的期刊／PubMed 摘要、PMC 可讀索引段落與 Endotext 全文核對；部分 PMC／PubMed open 遇 reCAPTCHA 或錯誤，未繞過，亦未下載 PDF、登入或取得付費全文。未聲稱完成所有文獻全文審讀。

每個來源僅短述支持範圍，均低於 200 words 的衍生內容；未大量轉錄外部文字。以下「可生成」僅指文字已有支持、可交 imagegen 做示意圖，仍須核對生成文字／解剖並由醫師覆核，不是臨床正確性的全面保證。

## 優先處理

| slug | 判定 | 生成前文字處理 |
|---|---|---|
| capillary-telangiectasia | 可生成 | 保留「多為」「淡」等限制語 |
| eac-exostoses | 可生成 | 保留「常兩側」「典型單側」，勿改成必然 |
| optic-nerve-sheath-meningioma | 可生成，建議小修 | tram-track 前加「可見」；不是每例或疾病特異徵 |
| empty-sella | 可生成，建議小修 | 機轉註明「原發型」；避免概括所有 secondary empty sella |
| head-melanoma-mri-signal | 可生成 | 保留「典型」「非特異」及出血陷阱 |
| hepatic-encephalopathy-manganese-deposition | 可生成，建議小修 | Gd 加「可見」；註明未增強 T1，避免將所有線性劑效果等同 |
| central-neurocytoma | 調整第 5 句後可生成 | 刪「不是 glutamine」，改為 3.55 ppm 峰的正確歸屬 |
| hypothalamic-hamartoma | 調整關聯表述後可生成 | 建議去掉大小二分，保留形態與症狀的常見關聯 |
| metachromatic-leukodystrophy | 補時間限制後可生成 | U-fibers 改「早期相對保留」；病因加「通常」更完整 |
| pelizaeus-merzbacher-disease | 調整 T1 句後可生成 | 不用無比較基準的絕對「T1 低」 |

## capillary-telangiectasia

五點均有支持。腦橋常見、無症狀偶見、微血管間正常腦實質及淡強化／SWI 訊號降低可保留；SWI 較 GRE 敏感的研究支持不應外推成固定診斷效能。

- [El-Koussy et al., AJNR 2012，原研究](https://pmc.ncbi.nlm.nih.gov/articles/PMC8050458/)：可讀索引內容支持腦橋常見、擴張微血管間正常實質、mild enhancement 與 susceptibility signal loss；open 遇驗證頁。
- [Chaudhry et al., AJNR，原研究 DOI 10.3174/ajnr.A4082](https://doi.org/10.3174/ajnr.A4082)：17 例比較支持 SWI 比 GRE 更清楚，正文索引亦支持偶見無症狀與 faint／brush-like enhancement。未下載其 PDF。

## central-neurocytoma

第 1–4 點的年輕成人、側腦室／Monro／透明隔、囊狀 bubbly 形態、鈣化與多變強化／水腦有原研究支持。

- [18 例影像研究，Journal of Neuroradiology](https://www.sciencedirect.com/science/article/abs/pii/S0150986112001988)：摘要支持側腦室位置、透明隔關係、囊簇 Swiss-cheese 外觀、鈣化與強化。
- [9 例臨床影像病理研究](https://pmc.ncbi.nlm.nih.gov/articles/PMC2702989/)：支持年輕成人、側腦室／Monro 與阻塞性水腦，可讀正文索引提供影像結果。
- [MRS 原研究，PMID 22503892](https://pubmed.ncbi.nlm.nih.gov/22503892/)：3.55 ppm 峰歸屬 glycine，choline 增加；同研究短 TE 還可見 glutamate／glutamine。因此「不是 glutamine」若被理解成腫瘤不能出現 glutamine 即不正確。

**建議第 5 句**：MRS：可見 glycine（3.55 ppm，長 TE）及 choline 升高。

## empty-sella

第 2–5 點 CSF 訊號、垂體扁平、可正常強化、蝶鞍擴大／重塑與 IIH 關係均有支持。機轉應限定原發型；secondary empty sella 可來自垂體損傷／萎縮，不應全部寫成先天鞍膈不全。

- [Empty Sella，Endotext／NCBI 2024 章節](https://www.ncbi.nlm.nih.gov/books/NBK532084/)：已讀全文；定義與 radiological appearance 支持上述訊號與形態。PES 的殘餘垂體／漏斗正常強化，SES 可有疤痕扭曲。這是作者撰寫的官方教科書章節，非原始研究。原 brief 將此章作者列 Lupi，現頁作者為 Miljic／Pekic／Popovic，宜更新引用署名。
- [The empty sella: A reappraisal of etiology and pathogenesis，原始病理解剖研究](https://pubmed.ncbi.nlm.nih.gov/2220326/)：支持成因多樣與 enlarged empty sella，不能僅限單一機轉。

**建議第 1 句**：原發型機轉：CSF 經不全的鞍膈疝入蝶鞍。

## optic-nerve-sheath-meningioma

四點支持：鞘強化包圍相對不強化的神經、鈣化、管內／顱內延伸評估，以及與 intrinsic optic nerve glioma 的區別。

- [Bilateral ONSM with intracanalicular and intracranial component，原始病例](https://pmc.ncbi.nlm.nih.gov/articles/PMC3040919/)：病例圖說顯示 tram-track、管內及顱內延伸；支持此圖解的解剖呈現。
- [Primary and Secondary ONSM，綜論](https://pmc.ncbi.nlm.nih.gov/articles/PMC7987404/)：補充 tram-track 不是所有 ONSM 都有，其他浸潤病也可有；glioma 的 intrinsic nerve enlargement 與 meningioma 鞘來源不同。

**建議第 1 句**：MRI：可見沿視神經鞘的雙軌強化（tram-track sign）。圖面不得把神經本身畫成兩條腫瘤。

## eac-exostoses

四點支持。維持典型／常見描述，不改成所有病人一定雙側或所有 osteoma 一定有蒂。

- [Diffuse exostoses and osteomata：100 次手術原研究](https://pubmed.ncbi.nlm.nih.gov/6813807/)：支持 exostoses 的雙側對稱、海泳關係與狹窄；osteoma 為單一單側病灶。
- [The Chronically Blocked Ear，原始病例與影像對照](https://pmc.ncbi.nlm.nih.gov/articles/PMC9668263/)：支持反覆冷水／surfer's ear、寬基底多發狹窄與 osteoma 有蒂單發的對照。此來源的病例加文獻討論性質已保留。

## hypothalamic-hamartoma

位置、sessile／pedunculated、典型不強化有支持。大小與症狀的原句並非憑空錯誤，但縮成絕對二分容易失真；形態／部位關聯更適合 Summary。

- [Freeman et al., AJNR 72 例原研究](https://pmc.ncbi.nlm.nih.gov/articles/PMC8158567/)：支持乳頭體區、tuber cinereum 關係及注射對比劑的 55 例均未強化。在這個癲癇族群，較大病灶反而與合併 CPP 相關，不能拿大小單獨分型。
- [Debeneix et al., 19 例原研究](https://pubmed.ncbi.nlm.nih.gov/11815722/)：確實支持 small pedunculated／CPP 與 large sessile／seizures 的族群關聯，故不將 brief 判為明顯錯誤。
- [Jung et al., 34 例原研究](https://pubmed.ncbi.nlm.nih.gov/14557427/)：位置與第三腦室受影響比大小形態更能解釋症狀；CPP 組並非全部有柄。

**建議兩句**：Sessile 常與 gelastic seizures（大笑性癲癇）相關；Pedunculated 常與中樞性性早熟相關。保留「相關」，勿做排他性箭頭。

## metachromatic-leukodystrophy

ASA 缺乏、T2 白質高訊號、虎斑及小靜脈周髓鞘相對保留有支持。U-fibers 必須加早期限制；晚期可以受累。病因「通常為 ASA 缺乏」可避免抹去少見其他分子成因。

- [AJNR 病理對照原研究](https://pmc.ncbi.nlm.nih.gov/articles/PMC7976463/)：徑向紋與 perivenular myelin 相對保留相關，MLD 該區亦含 lipid-laden glial cells；圖示應呈相對保留，不暗示唯一病理機轉。
- [28 病人、34 MRI 原研究](https://pmc.ncbi.nlm.nih.gov/articles/PMC7051299/)：支持 T2 病變與 tiger pattern；圖 1 明示可有 U-fiber 脫髓鞘，不可寫全病程保留。
- [原始典型病例](https://pmc.ncbi.nlm.nih.gov/articles/PMC4898128/)：支持 ASA 缺乏及早期 U-fiber 保留、晚期可受累。
- [膽囊病理原始病例，PMID 25569213](https://pubmed.ncbi.nlm.nih.gov/25569213/)：支持 sulfatide 於膽囊累積與黏膜／絨毛病理變化。
- [膽囊炎原始病例，PMID 22085303](https://pubmed.ncbi.nlm.nih.gov/22085303/)：摘要索引記載 MLD 病人因 cholecystitis 症狀就醫；open 發生錯誤，未聲稱讀取全文。

**建議第 4 句**：U-fibers：早期皮質下 U 型纖維相對保留。

## pelizaeus-merzbacher-disease

PLP1／X-linked、早期 nystagmus／hypotonia 及 hypomyelination 有支持。「T1 低」欠缺比較基準；實際可相對灰質等訊號。連續影像的持續髓鞘不足與單純延遲也應區分，不能把一次 MRI 宣稱為已證實停止髓鞘化。

- [遺傳確認原始病例](https://pmc.ncbi.nlm.nih.gov/articles/PMC5144486/)：PLP1 異常、X-linked、nystagmus／hypotonia；圖說為白質 T1 等、T2 高。
- [19 病人多中心原研究，PMID 26774704](https://pubmed.ncbi.nlm.nih.gov/26774704/)：顯示髓鞘影像範圍與基因變異／臨床嚴重度相關，不支持用固定 T1 強度概括全部。
- [PLP1-Related Disorders，GeneReviews 官方章節](https://www.ncbi.nlm.nih.gov/books/NBK1182/)：補充 PLP1 臨床譜與持續髓鞘生成不足；此為教科書型證據，非原始研究。

**建議第 3 句**：MRI：持續髓鞘生成不足（hypomyelination），白質 T2 高訊號。若需 T1，可寫「缺乏正常髓鞘成熟的 T1 訊號增加」。

## hepatic-encephalopathy-manganese-deposition

慢性肝病／門體分流與 TPN 的錳沉積情境、對稱蒼白球 T1 高訊號及可能黑質受累有支持。Gd 可比較典型分布，但非每個線性劑的 MR 訊號效應均等。血氨的神經毒性與錳相關 pallidal T1 高訊號應分開解讀。

- [長期 TPN 原始病例，PMID 8523631](https://pubmed.ncbi.nlm.nih.gov/8523631/)：錳濃度及蒼白球 T1 訊號隨停用錳而下降，支持 TPN 關聯。
- [肝硬化原始病例，PMID 35718981](https://pubmed.ncbi.nlm.nih.gov/35718981/)：記錄蒼白球與雙側黑質高訊號、錳機轉。
- [Rovira et al., AJNR 肝性腦病影像綜論](https://pmc.ncbi.nlm.nih.gov/articles/PMC8118773/)：補充門體分流、ammonia 與 manganese 的不同影像／病理影響；pallidal 訊號不等於 HE 嚴重度。
- [Ramalho et al., Radiology 2015 原研究](https://pubmed.ncbi.nlm.nih.gov/26079490/)：多次 gadodiamide 後未增強 T1 的 GP／DN 訊號顯著上升；另一線性劑 gadobenate dimeglumine 的結果較弱／不顯著。

**建議第 3 句**：Gadolinium：多次線性 Gd 對比劑暴露後，可見未增強 T1 齒狀核＋蒼白球高訊號。不要以本圖推論毒性、症狀或治療。

## head-melanoma-mri-signal

四點可保留。這是 melanotic／amelanotic **影像模式**比較，不能僅憑訊號判定病理分型；原稿已有非特異與出血提醒。

- [Isiklar et al., AJR 1995 原研究，作者機構公開摘要](https://mdanderson.elsevierpure.com/en/publications/intracranial-metastatic-melanoma-correlation-between-mr-imaging-c/)：支持 melanotic T1 高／T2 低、amelanotic T1 低等／T2 高等與後者非特異；部分病灶出血會遮蔽 melanin 相關訊號。保留「典型」，不要暗示所有 melanoma 都呈該組合。
- [7 例 intracranial malignant melanoma 原研究](https://pmc.ncbi.nlm.nih.gov/articles/PMC4579826/)：正文索引支持黑色素順磁性與出血共同影響 MR，不能將 T1 高全部歸因 melanin。

## 交付限制

文字查核不包含生成圖是否拼字正確、序列標記是否正確或腦結構方向是否正確。生成後仍應將圖中文字逐句與最終 brief 對照。這份報告針對指定首批 10 篇，不外推其餘 NR 概念均已重新查證。此報告不直接覆寫歷史 `verified` 或醫師覆核標記。
