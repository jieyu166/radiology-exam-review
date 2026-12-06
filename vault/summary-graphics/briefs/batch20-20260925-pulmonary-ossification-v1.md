---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-25
source_concept: pulmonary-ossification
source_sha256: cddc4f62cb9b633ae9052e5bb9ef15ca1f9d8221463aba1da3e0827547dd904a
generation_method: builtin-imagegen
---

# 肺骨化｜結節型 vs 樹枝型

![[summary-graphics/images/batch20-20260925-pulmonary-ossification-v1.png]]

來源筆記：[[concepts/pulmonary-ossification]]

圖片管理：[[summary-graphics/assets/asset-19d8c315777297a3]]

相關題目：請由 [[concepts/pulmonary-ossification]] 底部考題查詢查看。

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；不是醫師核准版本，尚未公開。

## 圖像讀回與覆核重點

已讀回結節型與樹枝型、骨窗／MIP 提醒；右下影像式小圖亦為 AI 示意，非病例影像。

## 內容取捨

不使用正常血鈣作排除其他鈣化病因的絕對條件；不納入族群比例。

## 來源紀錄

以下保留原概念筆記的引用以供回查；本輪未重新驗證全部醫學主張，原有查證日期與全文閱讀紀錄不代表本輪重新查證。

[^1]: **Tier 1** Restrepo CS. *Diffuse Pulmonary Ossification*（Chest, HRCT, Dx）. STATdx，last updated 2025-02-05. Elsevier（實際查證 accessed 2026-07-03，12 references）：DPO＝肺間質/肺泡化生性成熟骨；**NDPO 肺泡內圓形骨化不含骨髓、與慢性肺靜脈壓升高（二尖瓣/主動脈狹窄、左心衰竭）相關**；**DDPO 間質分枝狀含骨髓、與 UIP>NSIP、慢性胃酸吸入、amyloidosis、asbestosis、藥物（busulfan）、COPD、OP、COVID-19、idiopathic 相關**；HRCT 下肺周邊高密度微結節/分枝、肺窗易漏、**骨窗與 MIP 最易偵測**；DDx metastatic pulmonary calcification（高血鈣、subpleural sparing、桑椹/棉球）；多無症狀、9% IPF、M:F 7:1、血鈣磷正常、無特定治療、須排除可治之胃酸吸入。
[^2]: 官方 2019 詳解（題目所引，pulmonary ossification review）——肺內成熟骨形成，可見於 IPF、aspiration、NSIP、amyloidosis 等，HRCT 呈肺周邊 1–4 mm 線性鈣化密度，已由 [^1] STATdx 一手來源查核並補強 NDPO/DDPO 分型、偵測技巧與鑑別。

## 精確生成提示詞

```text
Use case: scientific-educational. Create ONE polished landscape 16:9 medical Summary infographic for a Traditional Chinese radiology Obsidian vault. White background, navy/teal headings, restrained coral pathological highlights, large crisp Traditional Chinese typography with English medical labels. Attractive anatomically meaningful illustrations occupy at least half; concise text panels. It is a teaching SCHEMATIC, NOT a real scan or diagnosis. No invented facts, statistics, references or extra text. All labels exactly as supplied; no numbered citations. Include small but clearly readable footer verbatim: 「教學示意｜待醫師覆核」. Title verbatim: 肺骨化｜結節型 vs 樹枝型. Composition: Twoequalpanels magnified lungparenchyma: nodularroundedboneislets vs branchedosseousspicules, smalllunglocationinsets lowerperipheral. Bonemarrow only in rightbranch inset. Clean bonewindowicon.. Text verbatim (one phrase per panel; bars separate labels): Nodular：圓形結節狀骨化|常與慢性肺靜脈壓升高相關|Dendriform：間質內分枝狀骨化|可含骨髓；可伴間質性肺病|HRCT：留意下肺周邊高密度影|骨窗與 MIP 有助辨識. Only clearly drawn medical illustrations; no photorealistic synthetic scans. No extra labels.
```

## 修正提示詞

```text
無額外修正提示詞。
```
