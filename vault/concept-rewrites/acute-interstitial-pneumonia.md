---
source_concept: "[[concepts/acute-interstitial-pneumonia]]"
source_sha256: c93eeafd5930c0678598ccd5179a10bf64553dc43bf97b39bc6455435165a0e9
name: Acute Interstitial Pneumonia (AIP)
subspecialty:
  - CH
publish: false
review_status: needs-physician-review
---

# Acute Interstitial Pneumonia (AIP)

原始筆記：[[concepts/acute-interstitial-pneumonia]]

> [!info] 教學式改寫草稿・待醫師覆核
> 本文沿用原稿引用與考題，未逐項重新查證；下列來源中的既有「accessed／實際查證」日期屬原稿紀錄，不代表本輪已開啟。此次僅重整與忠實改寫，不新增醫學來源。

## 先回答：看到急性瀰漫 GGO，就能叫 AIP 嗎？

不能只憑影像命名。AIP（acute interstitial pneumonia，亦稱 Hamman–Rich syndrome）是快速進展的**特發性**間質性肺炎，臨床可呈急性呼吸衰竭；「特發性」是診斷的重要限制。這篇先建立病理與病名關係，再依 CT 病程辨認變化，最後回到排除性診斷。[^2]

## 第一步：理解 DAD 與 AIP 的關係

AIP 的病理對應為 diffuse alveolar damage（DAD，瀰漫性肺泡損傷），與 ARDS 可有相同病理與高度重疊的影像。但 AIP 必須先排除已知誘因，不能把 DAD 型影像直接等同於特發性疾病。[^2]

## 第二步：HRCT 先看陰影，再看是否已有結構改變

原稿以 HRCT 為首選，將病程整理成三個階段。這個框架是幫助讀片，不代表每個病人都必然完整走過三期。[^2]

| 病程框架 | 主要影像變化 | 閱讀時要抓的對比 |
| --- | --- | --- |
| 急性滲出期（exudative） | 雙側對稱／瀰漫 GGO 及氣腔實變 | 實變通常比 GGO 範圍小，且多在依賴側肺區 |
| 組織化期（organizing） | 支氣管擴張、牽引性支氣管擴張與 architectural distortion（結構扭曲） | 原稿以下肺為主、對稱分布；重點是開始出現結構改變 |
| 纖維化期（fibrotic） | 牽引性支氣管擴張、蜂窩肺 | 原稿描述存活者常進展纖維化，可能遺留肺功能損害 |

表中病程及分布沿用原稿。最容易混淆的是 architectural distortion：原文將它歸在組織化期，並非單純滲出期的代表徵象。若自認是滲出期卻已有顯著結構扭曲，就要重新核對病程與病因。[^1][^2]

## 第三步：把影像放回排除病因的流程

先確認是否有感染、藥物、休克、結締組織病或其他 ARDS 已知誘因；排除後才使用 AIP 這個名稱。影像鑑別還包括 **UIP 急性惡化**及**瀰漫性肺泡出血**，因此本篇的 GGO／實變並非 AIP 專屬徵象。[^2]

原稿強調臨床、影像、病理跨科共識。治療方面，其整理為支持性照護為主、類固醇療效證據有限；死亡率高，存活者可能有後續纖維化與功能損害。[^2]

## 回顧：先辨病程，再確認是否真的特發性

滲出期先抓 GGO 與依賴側實變，結構扭曲把注意力帶向組織化／病程重新評估。最後仍要回到「是否已排除已知誘因」，才能從影像型態走到 AIP 的診斷名稱。[^1][^2]

## 待核對區

- 原稿稱「最終纖維化期」並直接列蜂窩肺，可能讓讀者誤認所有患者必然進展；同稿來源只寫存活者常進展纖維化。保留原分期與徵象，但是否必然出現蜂窩變化待核對。

- 「實變少於 GGO 且侷限依賴側」「architectural distortion 非滲出期」在原陷阱段寫得較絕對；正文保留其典型／通常語氣，分期重疊及例外需醫師核對。

### 參考來源

[^1]: What Every Radiologist Should Know about Idiopathic Interstitial Pneumonias. RadioGraphics 2007;27:595-615
[^2]: **Tier 1** Mueller-Mang C, Grosse C, Schmid K, Stiebellehner L, Bankier AA. *What every radiologist should know about idiopathic interstitial pneumonias.* RadioGraphics 2007;27(3):595-615（據 PubMed，DOI [10.1148/rg.273065130](https://doi.org/10.1148/rg.273065130)；實際查證 accessed 2026-07-04）——依 2002 ATS/ERS 分類回顧七類 IIP 之 HRCT 型態，說明 AIP 表現為瀰漫性肺實變併 GGO、存活者常進展至纖維化，並強調臨床‑影像‑病理跨科共識之診斷原則。原「官方/Radiopaedia」弱來源已由本次 DOI Tier 1 查核升級。

## 考題
> [!question]- 相關考題
> ```dataview
> TABLE WITHOUT ID file.link AS "概念卡", concepts AS "概念"
> FROM "vault/cards"
> WHERE contains(concepts, this.file.name)
> ```

## 考題
```dataview
list from #交換 where contains(concepts, "acute-interstitial-pneumonia")
```
