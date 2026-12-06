---
source_concept: sant-spleen
source_sha256: 13bb78664b8eefdf34ce46be910fe582eb59aa63832a054e95aaf72169970bb6
publish: false
review_status: needs-physician-review
---

原筆記：[[concepts/sant-spleen]]

> [!warning] 教學式改寫草稿・待醫師覆核
> 原文引用與考題保留；本輪重新查證範圍另列於文末。未逐項重新核實的原主張不可視為已驗證。

> [!info] Summary 圖・待醫師覆核
> ![Summary 圖：脾 SANT：T2 低訊號與 Spoke-wheel](https://img-hosting.jieyu166.workers.dev/i/DZa3yCu.png)
> [開啟原尺寸圖片](https://img-hosting.jieyu166.workers.dev/i/DZa3yCu.png)
>
> 教學摘要圖，內容仍待醫師覆核。

## 從一個問題開始：脾臟腫塊會強化，就一定是惡性嗎？
SANT（sclerosing angiomatoid nodular transformation）是原稿描述的少見良性脾臟血管病變。閱讀順序是 **組織成分 → T2 訊號 → 動態強化 → 與惡性的重疊**，而不是看到 FDG 攝取就直接判惡性。[^1][^2]

## 先理解名稱：血管樣結節夾在纖維組織中
病理由多個 angiomatoid nodules 與緻密纖維組織構成，形成中央星狀纖維瘢痕。原稿提到 CD8、CD31、CD34 呈不同血管標記反應，但未逐一列出對應血管類型；本稿不自行補上染色組合。確診仍依病理。[^1][^2]

臨床多是無特異症狀、影像偶然發現的單一病灶。原系列平均年齡約 **43–46 歲**、未見明顯性別偏好；這是系列描述，不是診斷年齡限制。[^2]

## 再沿著影像時間順序看
|步驟|原稿特徵|它提供的線索|
|---|---|---|
|CT 平掃|單一、界清、低衰減，可鈣化|先確認位置與形態|
|MRI 平掃|多為 T1 等訊號、T2 低訊號，DWI 亦多低訊號|與纖維成分相呼應；少數可 T2 高訊號伴中央低訊號|
|動脈／門脈期|不均質、相對低強化，周邊向內放射狀線條|形成 spoke-wheel 外觀|
|延遲期|漸進性強化，可達等或高強化|重點是隨時間改變，而非只看單一期|
|中央瘢痕|原稿強調相對低強化的星狀瘢痕|需要交代比較對象與時相|

原文引用的 14 例病理確診系列列 T2 低訊號 **83.3%**、病灶皆有漸進強化；這些是該研究受檢樣本的結果，不是所有 SANT 的必要條件。[^2]

## 三個容易跳太快的推論
1. **Spoke-wheel 不等於病理確診。** 原稿稱其相對特異，但沒有提供可單獨確診的效能資料，仍需整合訊號、時相與臨床。[^2]
2. **DWI 低訊號不等於已有 ADC 診斷門檻。** 原稿只寫「ADC 對應變化」，未列數值或方向。本稿保留 DWI／ADC 可能輔助判讀的主張，但不把它寫成已確立的良惡性分界。[^2]
3. **FDG 攝取不等於惡性。** 原研究 3 例 PET-CT 均有攝取，SUVmax 約 **3.8–5.1**；這說明良性 SANT 也可 FDG 陽性，不能由這個範圍推算所有患者的惡性風險。[^2]

## 中央瘢痕的考點，要加上適用條件
原考點用「SANT 瘢痕低強化」對比「肝 FNH 瘢痕高強化」。兩者分屬不同器官，且強化判斷涉及時相與顯影劑；原稿未完整界定這些條件，因此保留為**待核對的題目對照**，不把 FNH 或 SANT 的所有中央瘢痕寫成永遠固定的強化型態。[^1][^2]

## 臨床收束與回顧
原資料記載預後良好，脾切除後可治癒、少復發；這是治療結果描述，並不等於每個疑似 SANT 都需切脾。判讀時記住 **T2 多低訊號＋spoke-wheel 漸進強化** 的組合，同時保留少數不同訊號、FDG 攝取與需病理確認的限制。[^2]


### 原筆記參考來源（原樣保留）

[^1]: 2019 交換考詳解。
[^2]: **Tier 1** Chen NX, Wang ML, Wang HX, Zeng MS. *Sclerosing angiomatoid nodular transformation of the spleen: multimodality imaging features and literature review*. BMC Med Imaging 2023;23(1):50（據 PubMed，DOI [10.1186/s12880-023-01008-3](https://doi.org/10.1186/s12880-023-01008-3)；實際查證 accessed 2026-07-04）——14 例病理確診 SANT，CT 平掃低衰減、顯影呈輻輪狀強化並可見鈣化；T2 多低訊號（83.3%）、T1 多等訊號、DWI 多低訊號；所有病灶顯影後皆呈漸進性強化；3 例 PET-CT 皆有 FDG 攝取（SUVmax 3.8–5.1），DWI/ADC 有助診斷。原「官方/Radiopaedia」弱來源已由本次 DOI Tier 1 查核升級。


## 考題
> [!question]- 相關考題
> ```dataview
> TABLE WITHOUT ID file.link AS "概念卡", concepts AS "概念"
> FROM "vault/cards"
> WHERE contains(concepts, this.file.name)
> ```
