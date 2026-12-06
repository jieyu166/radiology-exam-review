---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-25
source_concept: acute-pyelonephritis-imaging
source_sha256: aa85690dd67c2d72125e4c0076a0716d342ed2d34e5ec11d18fb788a3454671c
generation_method: builtin-imagegen
---

# 急性腎盂腎炎｜何時看影像？

![[summary-graphics/images/batch20-20260925-acute-pyelonephritis-imaging-v1.png]]

來源筆記：[[concepts/acute-pyelonephritis-imaging]]

圖片管理：[[summary-graphics/assets/asset-494218f5563f6a0f]]

相關題目：[[questions/2019/2019-284|2019-284]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；不是醫師核准版本，尚未公開。

## 圖像讀回與覆核重點

已讀回楔形低強化、條紋示意與三項併發症；已取消右欄流程箭頭、移除大型擬真 CT。

## 內容取捨

不納入舊兒童回流檢查流程、XGP 的概括 T2 敘述及治療時間門檻。

## 來源紀錄

以下保留原概念筆記的引用以供回查；本輪未重新驗證全部醫學主張，原有查證日期與全文閱讀紀錄不代表本輪重新查證。

[^1]: 據 PubMed，Shanbhogue KP, et al. Tumefactive Nonneoplastic Proliferative Pseudotumors of the Kidneys and Urinary Tract: CT and MRI Findings. RadioGraphics. 2023;43(12):e230071. [10.1148/rg.230071](https://doi.org/10.1148/rg.230071)（涵蓋感染性腎假性腫瘤與影像判讀）；並參 2019 交換考詳解。
[^2]: 據 PubMed，Wu SY, et al. Emphysematous pyelonephritis: classification, management, and prognosis. Tzu Chi Med J. 2022;34(3):297-302. [10.4103/tcmj.tcmj_257_21](https://doi.org/10.4103/tcmj.tcmj_257_21)。
[^3]: 據 PubMed，Shanbhogue KP, et al. RadioGraphics. 2023;43(12):e230071. [10.1148/rg.230071](https://doi.org/10.1148/rg.230071)（XGP/真菌性腎盂腎炎 T2 低訊號）。

## 精確生成提示詞

```text
Use case: scientific-educational. Create ONE polished landscape 16:9 medical Summary infographic for a Traditional Chinese radiology Obsidian vault. White background, navy/teal headings, restrained coral pathological highlights, large crisp Traditional Chinese typography with English medical labels. Attractive anatomically meaningful illustrations occupy at least half; concise text panels. It is a teaching SCHEMATIC, NOT a real scan or diagnosis. No invented facts, statistics, references or extra text. All labels exactly as supplied; no numbered citations. Include small but clearly readable footer verbatim: 「教學示意｜待醫師覆核」. Title verbatim: 急性腎盂腎炎｜何時看影像？. Composition: Main cutaway kidney with wedge shaped hypoenhancing region plus a separate striated nephrogram inset. Three small complication icons abscess/gas/obstruction. Clear decision pathway.. Text verbatim (one phrase per panel; bars separate labels): 單純病例以臨床與尿液檢查為主|CECT：楔形低強化、striated nephrogram|可見腎臟腫大、腎周脂肪浸潤|高風險或治療反應不佳：評估併發症|主動找：膿瘍、氣體、阻塞.
```

## 修正提示詞

```text
Edit supplied infographic preserving title, large kidneycutaway, anatomylabels, complicationicons and footer. Remove the photorealistic CT panel completely, replace it with simple schematic kidney containing alternating darker/lighter radial stripes labelled striated nephrogram（示意）. Remove ALL arrows connecting the right column cards: those are independent facts, NOT an automatic clinical sequence. Reorder right cards: top 單純病例以臨床與尿液檢查為主; second 高風險或治療反應不佳：評估併發症; third CECT：楔形低強化、striated nephrogram; fourth 可見腎臟腫大、腎周脂肪浸潤; fifth 主動找：膿瘍、氣體、阻塞. Keep three complication illustrations. No fake medical scans anywhere.
```
