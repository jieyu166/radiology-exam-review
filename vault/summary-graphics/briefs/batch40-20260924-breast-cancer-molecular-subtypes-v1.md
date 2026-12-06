---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-24
source_concept: breast-cancer-molecular-subtypes
source_sha256: a3f060ffe271d95b4d14497423a33ff963b4ceb33253d3b409f366d277b71296
generation_method: builtin-imagegen
---

# 乳癌亞型：分子資訊不能靠外觀取代

![[summary-graphics/images/batch40-20260924-breast-cancer-molecular-subtypes-v1.png]]

來源與考題：[[concepts/breast-cancer-molecular-subtypes]]
圖片管理：[[summary-graphics/assets/asset-5d2909b419fc5470]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

已移除將 ER 畫為膜受體的圖示，改成 ER 徽章；保留分子分類與外觀不等同。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: *Triple receptor negative breast cancer*（TNBC／basal-like）. Radiopaedia.org（實際查證 accessed 2026-07-05）：TNBC 佔所有乳癌約 15–20%，好發較年輕、非裔／西語裔及 BRCA1 突變者；乳房攝影較常呈 round／oval／lobulated 腫塊、**較少伴鈣化**、較少呈不規則或毛刺邊緣，合併 DCIS 比率較 HER2+／ER+ 低；小型 TNBC 超音波常呈邊界清楚、後方回音增強之良性樣表現，與 fibroadenoma 鑑別在於 TNBC 更圓。
[^2]: **Tier 1** Johnson KS, Conant EF, Soo MS. *Molecular Subtypes of Breast Cancer: A Review for Breast Radiologists*. Journal of Breast Imaging 2021;3(1):12-24（DOI [10.1093/jbi/wbaa110](https://doi.org/10.1093/jbi/wbaa110)；據 Oxford Academic 摘要實際查證 accessed 2026-07-05）——基因表現分四亞型 luminal A／luminal B／HER2-enriched／basal-like，於發生率、治療反應、疾病進展、存活與影像表現有關鍵差異；luminal 型最常見(60–70%，ER 表現)，luminal A 預後最佳，luminal B 之整體與無病存活顯著較短。

## 精確生成提示詞

```text
Create one professional Traditional Chinese radiology teaching Summary infographic, 16:9 landscape, opaque white background, navy headings and teal accents, large legible text, generous margins. Use clean conceptual illustrations, not fake patient scans. Do not add clinical claims, citations, invented source names, numerical thresholds or decorative molecular structures. Title exactly「乳癌亞型：分子資訊不能靠外觀取代」. Content and visual specification: Four equalcards「Luminal A」「Luminal B」「HER2-enriched」「Basal-like」 aroundcenter「分子／病理分類」. UnderluminalA「常見 ER 陽性、低增生」; luminalB「較高增生傾向」; HER2-enriched「與 HER2 路徑相關」; Basal-like「常與 triple-negative 重疊」. Bottom「Basal-like 與 TNBC 不完全等同；外觀良性不能排除惡性。」No prognosticranking orIHCexactequivalence. Footer exactly「教學示意圖｜待醫師覆核」. All anatomy schematics must be simplified and accurate; prefer relationship diagrams to uncertain realistic anatomy.
```

## 圖像修正提示詞

```text
Edit this infographic to correct the identified error. Keep Traditional Chinese, 16:9 opaque white background, navy/teal style. Replace ALL ER membrane receptor illustrations with simple flat circular badges containing ER, disconnected from any cell membrane. ER is not a transmembrane receptor. Preserve subtype text and all other content. Do not add new biology claims. Footer exactly 教學示意圖｜待醫師覆核. Do not add extra claims.
```
