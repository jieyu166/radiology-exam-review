---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-14
source_concept: chemical-shift-artifact
source_sha256: 5cda01ef897f46ed22b6ca5819610bd1b1c41a3de6154510893c6ee054040fcf
generation_method: builtin-imagegen
---

# 化學位移假影：位移或抵消

![[summary-graphics/images/batch20-20260914-chemical-shift-artifact-v1.png]]

來源與考題：[[concepts/chemical-shift-artifact]]
圖片管理：[[summary-graphics/assets/asset-9eb01606e250e04d]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

已確認兩型的方向差異、黑白邊帶與環狀勾邊，文字可讀。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^7]: 官方 2017 詳解；Adrenal Masses: MR Imaging Features with Pathologic Correlation. RadioGraphics 2004;24:S73-S86：GRE T1化學位移in/out-of-phase成像有助鑑別腎上腺皮質腺瘤(微觀脂肪致反相位訊號下降);pheochromocytoma不含脂肪故反相位無訊號掉落，僅呈顯著對比強化;adrenal cysts屍檢盛行率罕見(約0.064-0.018%，非3-5%)。
[^1]: MRI 化學位移假影經實際查證（accessed 2026-06-17，Radiopaedia *chemical shift artifact*）：脂水頻率差；type1 頻率編碼方向位移(各序列)、type2 反相位抵消(需脂+水)；India ink 環繞器官；hemosiderosis out-of-phase 較亮(in-phase T2*)。
[^2]: Tier 1。Merkle EM 等，*Chemical Shift MR Imaging of the Adrenal Gland: Principles, Pitfalls, and Applications*，RadioGraphics 2016;36(2):414-432（DOI 10.1148/rg.2016150139；PubMed 26849154）＋脂水 3.5 ppm／1.5T 約 220 Hz、頻寬-像素位移換算（accessed 2026-06-29，mrimaster/mri-q chemical shift 教學頁）：化學位移成像原理、微觀脂肪反相位訊號掉落（腎上腺腺瘤、脂肪肝）、輕微掉落與早採反相位 TE 以減 T2* 等判讀陷阱。
[^3]: **Tier 1（全文已讀，via 個人訂閱 pubs.rsna.org，accessed 2026-07-01）** Hood MN 等／*In-Phase and Opposed-Phase Imaging: Applications of Chemical Shift and Magnetic Susceptibility in the Chest and Abdomen*，RadioGraphics 2019;39(4)。DOI 10.1148/rg.2019180043。重點：第一型沿頻率編碼方向呈黑白帶、隨高場強與低接收頻寬加重、脂水介面（腎/腎上腺/後腹腔）標示；第二型 opposed-phase 沿脂水介面對稱黑線勾邊；化學位移頻率差 **1.5T 約 225 Hz、3T 約 450 Hz**；**Teaching Point：無反相位訊號掉落不代表無脂肪（可能是純脂肪缺水，如 adrenal myelolipoma、Modic type 2、放療後脂肪骨髓），須合併脂肪抑制與非脂肪抑制影像判讀**；Dixon 法脂肪抑制可有 fat-water swap 陷阱，三點法可改善。
[^4]: Tier 2。Radiopaedia *black boundary artifact*（type 2 chemical shift / India ink artifact，accessed 2026-06-29）：反相位梯度迴訊、沿所有脂水介面 voxel 之黑線（不限頻率編碼方向）、與脂肪量無關、對稱環繞器官；與第一型區分。
[^5]: Tier 2。mriquestions.com *Chemical Shift 2nd Kind* 與 radiologykey.com *Chemical Shift Type 2 Artifact*（accessed 2026-06-29）：邊界 voxel 脂水相位相反相消產生黑線、各方向對稱、用以辨識器官邊界與確認反相位影像、回到 in-phase TE 即消失、與第一型及其他黑線偽影區分。
[^6]: *RadioGraphics*, Vol. 26, No. 5（2018 交換考題詳解 p.41 引用；Tier 1）。Dual gradient-echo IP/OOP 可顯示 T2* 效應偵測血鐵沉積症；磁化率偽影大小 ∝ TE，TE 越長偽影越大；縮小方法含改變編碼方向、縮短 TE、改用 FSE、增加梯度強度、避免窄頻寬、變薄層、平行成像。

## 精確生成提示詞

```text
Use case scientific-educational. Generate ONE polished Traditional Chinese radiology summary infographic, landscape 16:9, white background navy title teal accent, spacious readable text. All images pedagogical schematics not patient scans. Title「化學位移假影：位移或抵消」. Two columns. Type 1:「沿頻率編碼方向」「黑白成對邊帶」 draw circle with white crescent on one side black on opposite and frequency direction arrow. Type 2:「反相位脂水介面」「India ink 黑色勾邊」 draw circle with continuous thin dark outline. Bottom「先看方向，再看序列；假影不等於病灶。」 Use ONLY the specified claims and labels, no invented findings thresholds therapy recommendations sources or logos. All Chinese Traditional. Footer exactly「教學示意圖｜待醫師覆核」. Ensure scientifically correct relationships and legible labels.
```
