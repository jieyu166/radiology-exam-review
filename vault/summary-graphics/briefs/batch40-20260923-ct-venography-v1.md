---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-23
source_concept: ct-venography
source_sha256: 2c9ec8af17a55104039447edfedc2ecb80f7f8d89844dda944127505c1b53312
generation_method: builtin-imagegen
---

# CTV 充盈缺損：血栓還是假影

![[summary-graphics/images/batch40-20260923-ct-venography-v1.png]]

來源與考題：[[concepts/ct-venography]]
圖片管理：[[summary-graphics/assets/asset-8a6068983d5a515b]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

血栓與對比混合以示意區別；背景已修正為白色，需合看連續切面。 頁尾已再次修正並讀回為待醫師覆核。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: *Imaging of the Brain*（Expert Radiology Series）, p.476（題目所引；CTV 對 MRV 之三項優勢：較佳空間解析度、無 flow-related 假影、優於 TOF-MRV 呈現靜脈解剖。**未逐字核實該書頁**，依題目陳述與標準 CVT 影像教學）。
[^2]: *Dural venous sinus thrombosis*. Radiopaedia.org（輔助來源）。多平面重組 CTV 對該診斷敏感度約 95%（實際查證 accessed 2026-06-15）。
[^3]: Tier 1（同儕審查文獻）。Combined indirect CTV + CTPA 以單次注射對比劑同時偵測下肢 DVT 與肺栓塞，整體僅多約 3 分鐘。綜整自下肢 indirect CTV 與 combined CTV/CTPA 標準教學（PMC: Indirect CT venography of the lower extremities, Eur Radiol 2022, PMC9668790；accessed 2026-06-29）。
[^4]: Tier 1。Indirect CTV 注射後延遲掃描（下肢約 3–3.5 分鐘、上肢/骨盆約 60 秒，需 100–150 mL 對比劑）；direct CTV 經遠端靜脈注稀釋對比劑；下肢 popliteal CTV 於 30–210 秒延遲評估之時相研究。Eur Radiol 2022（PMC9668790）；CT venography 技術綜整（accessed 2026-06-29）。
[^5]: Tier 1。*Imaging of Cerebral Venous Thrombosis: Current Techniques, Spectrum of Findings, and Diagnostic Pitfalls*（RadioGraphics 重刊／PMC9410175）。腦 CTV 技術（20–40 mL、2–4 mL/s、延遲 35–45 s）、empty delta sign（須多切面）、intraluminal filling defect、cord/dense sign 首週 sensitivity ~64% / specificity ~97%、pitfalls（arachnoid granulation、flow artifact、sinus hypoplasia、high bifurcation pseudo-delta）；CT-CVT pooled sensitivity ~0.79、specificity ~0.90。DOI 10.1148/rg.26si055174 相關；accessed 2026-06-29。
[^6]: Tier 1。*Deep Venous Thrombosis: Spectrum of Findings and Pitfalls in Interpretation on CT Venography*（AJR 2001, DOI 10.2214/ajr.177.2.1770319）及 *Pitfalls in CT Venography of Lower Limbs and Abdominal Veins*（AJR 2002, DOI 10.2214/ajr.178.6.1781465）。急性 DVT：患側靜脈擴張、perivenous 軟組織浸潤、dense rim（vasa vasorum 染色）、側枝顯影；最常見陷阱為 flow-related 不均勻顯影／mixing artifact 假缺損（IVC 血液-對比分層 pseudothrombus），延遲掃描可鑑別；beam-hardening 假缺損。accessed 2026-06-29。
[^7]: Tier 2。靜脈解剖變異（May-Thurner：右髂總動脈跨壓左髂總靜脈；nutcracker：左腎靜脈受 SMA-主動脈夾壓；circumaortic/retroaortic LRV；duplicated IVC）以對比增強 CT 為最佳評估；綜整自 PMC10137930（Diagnostics 2023）與 IVC 病變放射回顧（Journal of Clinical Imaging Science）。accessed 2026-06-29。
[^8]: Tier 1（神經放射）。Arachnoid granulation 為正常結構，可在 transverse/superior sagittal sinus 模擬血栓，鑑別在於近遠端血流通暢、與硬膜面相連、圓形/分葉、可中央強化、密度近 CSF；CT angiography 評估腦靜脈竇血栓之文獻（AJNR 28:946 相關）與 RadioGraphics CVT pitfalls（PMC9410175）。accessed 2026-06-29。

## 精確生成提示詞

```text
Use case scientific-educational. ONE landscape 16:9 Traditional Chinese medical teaching infographic. White background navy titles teal accents, large readable labels with ample spacing. Title「CTV 充盈缺損：血栓還是假影」. Two transparent generic vessel tubes: persistent darkfillingdefect「血栓需考慮」 and contrastmixing lightdarklayer「混合／時相不足可造成假缺損」. Third magnifyingglass「合看連續切面與顯影品質」. Bottom「不能把單張充盈缺損直接等同血栓。」. STRICT: only specified claims. No invented anatomy, extra text, treatment algorithm or thresholds. All visuals labelled schematics, no simulated patient scans. Footer MUST exactly「教學示意圖｜待醫師覆核」visible with margin.
```

## 圖像修正提示詞

```text
Use opaque pure white background everywhere outside illustration panels. Fix any black or transparent background artifacts; navy title and all text must be legible on white. Preserve the text, illustrations and footer exactly.

Second edit:
Edit ONLY the small bottom-right footer. Erase its current contents and replace with exactly these Traditional Chinese characters in readable navy text on opaque white: 「教學示意圖｜待醫師覆核」. No invented source attribution. No other change anywhere. Preserve opaque white background, all title/body text and illustrations.
```
