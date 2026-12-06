---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-25
source_concept: basal-ganglia-t1-shortening
source_sha256: b8fe954d4c964ef5d4f1dc1643d65677b61edb28e2594e26c7ba2c9252a55f95
generation_method: builtin-imagegen
---

# 基底核 T1 高訊號｜先想物質

![[summary-graphics/images/batch20-20260925-basal-ganglia-t1-shortening-v1.png]]

來源筆記：[[concepts/basal-ganglia-t1-shortening]]

圖片管理：[[summary-graphics/assets/asset-1964535375473b0c]]

相關題目：[[questions/2018/2018-318|2018-318]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；不是醫師核准版本，尚未公開。

## 圖像讀回與覆核重點

已讀回錳、血液產物、鈣化與高血糖四組；globus pallidus 標示位置請醫師優先覆核，圖非真實 MRI。

## 內容取捨

不畫『所有低血糖永不出現 T1 變化』等絕對排除；不宣稱 SWI 可單獨分辨鈣與血。

## 來源紀錄

以下保留原概念筆記的引用以供回查；本輪未重新驗證全部醫學主張，原有查證日期與全文閱讀紀錄不代表本輪重新查證。

[^1]: *RadioGraphics* 2011;31:5–30（2018 交換考題詳解 p.226 引用；Tier 1 期刊）。T1縮短病因含鈣化、肝衰竭(manganese)、毒物/長期靜脈營養(manganese)、hyperglycemia相關chorea-ballism、gadolinium沉積、出血；低血糖表現為T2/FLAIR高訊號侵犯posterior limb of internal capsule/皮質/海馬/基底核，非T1縮短。

## 精確生成提示詞

```text
Use case: scientific-educational. Create ONE polished landscape 16:9 medical Summary infographic for a Traditional Chinese radiology Obsidian vault. White background, navy/teal headings, restrained coral pathological highlights, large crisp Traditional Chinese typography with English medical labels. Attractive anatomically meaningful illustrations occupy at least half; concise text panels. It is a teaching SCHEMATIC, NOT a real scan or diagnosis. No invented facts, statistics, references or extra text. All labels exactly as supplied; no numbered citations. Include small but clearly readable footer verbatim: 「教學示意｜待醫師覆核」. Title verbatim: 基底核 T1 高訊號｜先想物質. Composition: Simple axialbrain outline with bilateral globus pallidus dots linked to manganese card. Three additional cards blood/calcium/hyperglycemia. T1 is the key, no fakepatientscans.. Text verbatim (one phrase per panel; bars separate labels): 錳：肝功能異常、長期 TPN|分布線索：雙側 globus pallidus|血液產物：methemoglobin|鈣化：回頭對照 CT|非酮性高血糖：結合血糖與偏側舞蹈症|T1 高訊號是線索，需合併其他序列. Only clearly drawn medical illustrations; no photorealistic synthetic scans. No extra labels.
```

## 修正提示詞

```text
無額外修正提示詞。
```
