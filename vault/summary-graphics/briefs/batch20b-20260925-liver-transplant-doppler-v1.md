---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-25
source_concept: liver-transplant-doppler
source_sha256: 373b35c7e307a3da4a4eb2218beabbf3aef0ea2c29e9ab343bdce54a7d07ade9
generation_method: builtin-imagegen
---

# 肝移植 Doppler｜三條血流路徑

![[summary-graphics/images/batch20b-20260925-liver-transplant-doppler-v1.png]]

來源筆記：[[concepts/liver-transplant-doppler]]

圖片管理：[[summary-graphics/assets/asset-f3895b4d60336c47]]

相關題目：[[questions/2021/2021-186|2021-186]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；不是醫師核准版本，尚未公開。

## 圖像讀回與覆核重點

局部編輯未能正確移除箭頭，已棄用血管插圖，改為全新定性波形版。無數值軸，不能用於測量；波形生理精確性待覆核。

## 內容取捨

省略互有差異的 RI 閾值；波形異常僅提示，避免單相波直接等同狹窄。

## 來源紀錄

以下保留原概念筆記的引用以供回查；本輪未重新驗證全部醫學主張，原有查證日期與全文閱讀紀錄不代表本輪重新查證。

[^1]: *Imaging in liver transplantation*. Radiopaedia.org（rID 30844，DOI [10.53347/rID-30844](https://doi.org/10.53347/rID-30844)；實際查證 accessed 2026-07-10）：移植後血管併發症含肝動脈血栓（最常見，2–12%）、肝動脈假性動脈瘤/狹窄、門靜脈血栓/狹窄、肝靜脈/IVC 血栓；正常與移植後肝動脈 resistive index 常介於約 0.55–0.8。
[^2]: **Tier 1** Crossin JD, Muradali D, Wilson SR. *US of Liver Transplants: Normal and Abnormal*. RadioGraphics 2003;23(5):1093-1114（DOI [10.1148/rg.235035031](https://doi.org/10.1148/rg.235035031)；奇美 Chrome/RSNA 正文實際查證 accessed 2026-07-10）：正常肝內動脈 acceleration time <80 msec、RI 0.5–0.7；肝動脈血栓/狹窄之都卜勒指標為 RI <0.5、acceleration time >0.08 秒、main HA 無血流、或 peak HA velocity >2 m/sec，肝內動脈呈 tardus-parvus，狹窄最常見於吻合處（達 11%）；門靜脈狹窄＝吻合處局部 color aliasing 且狹窄處流速較 prestenotic 段增加 3–4 倍以上；正常肝靜脈/IVC 為 phasic 波形反映心動週期。

## 精確生成提示詞

```text
Create ONE polished landscape 1536x1024 Traditional Chinese Taiwan radiology teaching Summary infographic. White background, navy title, teal accents, clear textbook-style anatomical ILLUSTRATIONS, restrained orange pathological highlights, spacious readable typography. NOT a photograph, NOT simulated diagnostic CT/MRI/US images. No invented facts, no decorative nonsensical labels, no citations to unread websites. Use only the specified medical text. Footer exact「AI 教學示意｜待醫師覆核」. Title「肝移植 Doppler｜三條血流路徑」. Three horizontal rows, drawn qualitative waveforms clearly labeled示意 not measurements. HA rapid systolic normal vs downstream blunted tardus-parvus; portal vein hepatopetal vs focal narrowing with localized aliasing; hepatic vein phasic vs flattened waveform. Text「肝動脈：吻合處流速升高／下游 tardus-parvus」「門靜脈：向肝血流／局部狹窄與 aliasing」「肝靜脈：觀察波形與流出道」「單一異常波形需結合術後時序與其他徵象」.
```

## 修正提示詞

```text
Keep three rows and footer. Reverse white arrow on middle-row portal vein to point UP INTO LIVER and intrahepatic branches. Replace ALL six dark sonographic panels with white backgrounds and clean single teal illustrative lines with zero grain/no simulated scans. Normal hepatic artery rapid upstroke and continuous diastolic flow, tardus parvus blunted slow upstroke. Portal normal smooth nearly flat continuous flow; stenosis simple narrowed tube color aliasing icon only. Hepatic vein normal cardiac multiphasic line, abnormal flattened phasic line. Change hepatic vein normal caption to「正常：心動週期多相波形（示意）」. No numbers or addedtext.
Remove ONLY the white flow arrow on the portal vein in the middle-row liver illustration. Leave plain blue vessel there, no arrow anywhere on it. Preserve everything else.
重新生成：Create a brand NEW landscape Traditional Chinese medical infographic white background navy/teal, title「肝移植 Doppler｜三條血流路徑」. NO liver illustrations, NO anatomical blood vessel illustrations, NO flow arrows, NO photographs or simulated ultrasound. Three rows of clear teaching waveform line drawings on white backgrounds, captioned「定性波形示意，非實測」. Row1「肝動脈」 two simple waveforms rapid systolic rise continuous diastole vs blunted delayed systolic peak, labels「快速收縮上升」「下游 tardus-parvus」; note「吻合處局部流速升高：注意狹窄」. Row2「門靜脈」 smooth near-continuous mild undulation waveform; text「向肝血流」「局部流速升高與 aliasing：注意吻合處」. Row3「肝靜脈」 multiphasic cardiac waveform vs flattened low-amplitude waveform; text「觀察心動週期波形與流出道」. Bottom「單一異常波形需結合術後時序與其他徵象」. Footer「AI 教學示意｜待醫師覆核」. No numerical cutoffs, no extra text.
```
