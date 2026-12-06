---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-23
source_concept: adc-msk-imaging
source_sha256: b197e613f0168b358d49f451bc7318daf30a1cabfe0f8ff074577e01e4f19f83
generation_method: builtin-imagegen
---

# MSK ADC：先看組織背景

![[summary-graphics/images/batch40-20260923-adc-msk-imaging-v1.png]]

來源與考題：[[concepts/adc-msk-imaging]]
圖片管理：[[summary-graphics/assets/asset-9d313b754f6c91ae]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

液體／myxoid 可有高 ADC、血腫可低 ADC；未以單一 ADC 判斷良惡性。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: **Tier 1** Subhawong TK, Jacobs MA, Fayad LM. *Diffusion-weighted MR imaging for characterizing musculoskeletal lesions*. RadioGraphics 2014;34(5):1163-1177（據 PubMed，DOI [10.1148/rg.345140190](https://doi.org/10.1148/rg.345140190)；實際查證 accessed 2026-07-04）——RadioGraphics 回顧：ADC 反映細胞密度（低 ADC＝高細胞），軟組織液性病灶 ADC 高、myxoid 升 ADC、血腫低 ADC；正常脂肪骨髓 ADC 極低，故骨內惡性/高細胞病灶 ADC 反高於脂肪骨髓；判讀須排除技術性偽影。原「官方 2017 詳解」弱來源已由本次 DOI Tier 1 查核升級。
[^2]: **Tier 1** Del Grande F, Subhawong T, Weber K, Aro M, Mugera C, Fayad LM. *Detection of soft-tissue sarcoma recurrence: added value of functional MR imaging techniques at 3.0 T*. Radiology 2014;271(2):499-511（據 PubMed，DOI [10.1148/radiol.13130844](https://doi.org/10.1148/radiol.13130844)；實際查證 accessed 2026-07-04）——Radiology 研究：加入功能性序列（DCE、DW/ADC）可提升術後偵測軟組織肉瘤復發之特異度（DCE >95%）；復發呈早期動脈期強化＋較低 ADC，術後瘢痕 ADC 低且可呈結節樣但無早期強化，手術床無液訊號為排除復發之徵象。原「官方 2017 詳解」弱來源已由本次 DOI Tier 1 查核升級。

## 精確生成提示詞

```text
Use case scientific-educational. ONE landscape 16:9 Traditional Chinese medical teaching infographic. White background navy titles teal accents, large readable labels with ample spacing. Title「MSK ADC：先看組織背景」. Three abstract tissue boxes: fluid dots spread out「液體成分：ADC 常較高」; loose gel「Myxoid 基質：ADC 可升高」; clot clustered dots「血腫：也可能低 ADC」. Bottom「ADC 不能單獨決定良惡性；骨髓與軟組織不可套同一標準。」. STRICT: only specified claims. No invented anatomy, extra text, treatment algorithm or thresholds. All visuals labelled schematics, no simulated patient scans. Footer MUST exactly「教學示意圖｜待醫師覆核」visible with margin.
```

## 圖像修正提示詞

```text
本圖無額外編輯提示詞。
```
