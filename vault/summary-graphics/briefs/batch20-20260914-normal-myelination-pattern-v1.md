---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-14
source_concept: normal-myelination-pattern
source_sha256: c9ada2872b7399031fd92b9dc6188f6b8a4fed8ad6e43febbc6b88a23648b83a
generation_method: builtin-imagegen
---

# 髓鞘化：先看方向，再對照年齡

![[summary-graphics/images/batch20-20260914-normal-myelination-pattern-v1.png]]

來源與考題：[[concepts/normal-myelination-pattern]]
圖片管理：[[summary-graphics/assets/asset-d1b3e559efbb5c25]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

已刪除不可靠的腦部箭頭與假 MR 圖，改成一般成熟方向與 T1／T2 訊號趨勢；未採用原文互相矛盾的月齡描述。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: 2019 交換考詳解；Diagnostic Imaging: Brain, 1st ed (Elsevier)。
[^2]: **Tier 1** Mukherjee P, McKinstry RC. *Diffusion tensor imaging and tractography of human brain development*. Neuroimaging Clin N Am 2006;16(1):19-43（據 PubMed，DOI [10.1016/j.nic.2005.11.004](https://doi.org/10.1016/j.nic.2005.11.004)；實際查證 accessed 2026-07-04）——回顧人腦發育之 DTI／tractography：常規 T1/T2 對髓鞘化前白質微結構不敏感，DTI 之 fractional anisotropy 與 mean diffusivity 可在髓鞘化前即反映灰白質微結構成熟，作為評估異常腦成熟之發育里程碑，補充常規序列偵測先天、代謝與神經發育疾病。原「2019 交換考詳解／教科書」弱來源已由本次 DOI Tier 1 查核升級。
[^3]: **Tier-1 RadioGraphics** — Ghei SK, Zan E, Nathan JE, et al. *MR Imaging of Hypoxic-Ischemic Injury in Term Neonates: Pearls and Pitfalls*. RadioGraphics. 2014;34(4):1047-1061. DOI [10.1148/rg.344130080](https://doi.org/10.1148/rg.344130080)（RSNA 正文，實際查證 accessed 2026-07-10）：健康足月新生兒 T2WI 上，**PLIC 與 ventrolateral thalami「應總是」呈低訊號、far lateral putamina 與 claustra「幾乎總是」呈曲線狀低訊號**，而 **globus pallidus（尤其 medial aspect）與其餘 putamen 訊號較高**（尚未髓鞘化）；PLIC 約 36 週妊娠始髓鞘化；HIE basal ganglia–thalamus pattern（重度短時間）＝posterolateral putamen 與 ventrolateral thalamus 異常 T1 高/T2 低訊號並可伴 PLIC 正常訊號消失，peripheral pattern（輕度長時間）以皮質/皮質下分水嶺為主。
[^4]: **Radiopaedia（公開）** — *Normal myelination*. Radiopaedia.org, rID **5776**, DOI [10.53347/rID-5776](https://doi.org/10.53347/rID-5776)（實際查證 accessed 2026-07-10）：髓鞘化順序（central→peripheral、caudal→rostral、dorsal→ventral、sensory→motor）；**T2 term birth 已髓鞘化：dorsal brainstem、partial posterior limb internal capsule、perirolandic gyri**；PLIC 之 T2 低訊號至 3–4 個月完成、內囊前肢/splenium 約 6 個月。

## 精確生成提示詞

```text
Use case scientific-educational. Generate ONE polished Traditional Chinese radiology summary infographic, landscape 16:9, white background navy title teal accent, spacious readable text. All images pedagogical schematics not patient scans. Title「髓鞘化：先看方向，再對照年齡」. Three paired simple arrows withoutpreciseanatomical map:「尾側 → 頭側」「中心 → 周邊」「背側 → 腹側」. Two signalchips「成熟髓鞘：T1 趨亮」「成熟髓鞘：T2 趨暗」. Bottom「依年齡與解剖區域比對；不能用單一亮暗判定髓鞘化延遲。」 No ages or newborn HIE findings. Use ONLY the specified claims and labels, no invented findings thresholds therapy recommendations sources or logos. All Chinese Traditional. Footer exactly「教學示意圖｜待醫師覆核」. Ensure scientifically correct relationships and legible labels.
```
