---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-23
source_concept: chest-radiography-technique
source_sha256: 4631ad2642d54374a409ce9bd9094efb36621eea66e9b654f9dc352c1340d387
generation_method: builtin-imagegen
---

# 胸片幾何：距離與散射分開想

![[summary-graphics/images/batch40-20260923-chest-radiography-technique-v1.png]]

來源與考題：[[concepts/chest-radiography-technique]]
圖片管理：[[summary-graphics/assets/asset-cd494ce2610d2fe7]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

已將錯誤幾何投影改為 SID 距離比較；Grid 與距離的作用分開說明。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: *Chest radiograph*. Radiopaedia.org（實際查證 accessed 2026-06-18）：「low kV (60-70 kV) is **less effective in demonstrating the lungs behind the heart, diaphragm, and ribs** than high kV (120-140 kV)」;高 kV 並降有效劑量。
[^2]: Thoracic Radiology: The Requisites, 2nd ed., p.1（題目所引）——呼氣片偵測 air trapping/小氣胸、前凸位改善 RML 塌陷、6 呎 SID 降放大率、胸片用 grid 降散射。
[^3]: **Tier 1** Cardinale L, Volpicelli G, Lamorte A, Martino J, et al. *Revisiting signs, strengths and weaknesses of Standard Chest Radiography in patients of Acute Dyspnea in the Emergency Department*. J Thorac Dis 2012;4(4):398-407（據 PubMed，DOI [10.3978/j.issn.2072-1439.2012.05.05](https://doi.org/10.3978/j.issn.2072-1439.2012.05.05)；PMC3426742；Review；實際查證 accessed 2026-07-04）——回顧急診急性呼吸困難之標準 CXR 角色、徵象與限制：**CXR 快速、便宜、於 COPD 急性惡化/急性肺水腫/肺栓塞/氣胸/肋膜積液之診斷流程關鍵**；然**床邊攜帶式 CXR 敏感度明顯下降（尤 PE/氣胸/肺水腫），觀察者間變異大**。佐證心因性/非心因性肺水腫以心臟大小/血管分布/肋膜積液區分、CXR 對 PE 非敏感亦非特異、lateral view 較 AP/PA 敏感、氣胸呼氣片較明顯。原「官方/Radiopaedia/教科書」弱來源已由本次 J Thorac Dis DOI Tier 1 查核升級。

## 精確生成提示詞

```text
Use case scientific-educational. ONE landscape 16:9 Traditional Chinese medical teaching infographic. White background navy titles teal accents, large readable labels with ample spacing. Title「胸片幾何：距離與散射分開想」. Two abstract geometry panels:「較長 SID：減少幾何放大」 show distant source narrowprojection;「Grid：抑制散射」 show parallel primaryrays pass grid and angled scatter blocked. Bottom「增加距離不等於消除散射。」 No body or dosingnumbers.. STRICT: only specified claims. No invented anatomy, extra text, treatment algorithm or thresholds. All visuals labelled schematics, no simulated patient scans. Footer MUST exactly「教學示意圖｜待醫師覆核」visible with margin.
```

## 圖像修正提示詞

```text
Replace entire LEFT panel diagrams with two simple source-distance icons, no rays and no projected size comparisons: near source to detector short ruler labeled「較短 SID」and farther source longer ruler labeled「較長 SID」. Keep panelheading「較長 SID：減少幾何放大」and add sentence「其他幾何條件相同時比較」. Remove all circles and raytraces in left panel. Right grid panel unchanged. Preserve footer.
```
