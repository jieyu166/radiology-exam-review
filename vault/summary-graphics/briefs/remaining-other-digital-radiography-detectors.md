---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - Physics
source_concept: digital-radiography-detectors
source_sha256: 5de4b951febed2756fe3761bab2af4ee8ed61fd8e3562e8d561c022a1e736c5b
date: 2026-09-09
---

# 數位偵測器：直接 vs 間接

![[summary-graphics/images/remaining-other-digital-radiography-detectors-v1.png]]

來源概念：[[concepts/digital-radiography-detectors]]

> [!warning] 待醫師覆核
> AI 生成教學示意，非真實病例；本輪圖稿供本機審核。

## 圖中文字

- 直接：X 光 → 電荷。[^1]
- 典型光導體：非晶硒 a-Se。[^1]
- 間接：X 光 → 可見光 → 電荷。[^1]
- 典型閃爍體：CsI；再由光二極體轉換。[^1]

## 查核來源

[^1]: 本輪公開網頁摘要／段落查核（2026-09-09），未宣稱付費全文已閱讀。[來源 1](https://doi.org/10.1148/rg.273065075)；[來源 2](https://doi.org/10.2214/AJR.12.9895)

## 醫師覆核提醒

直接/間接指能量轉換方式，非整台系統『數位／非數位』；不把TFT畫成直接吸收X光的材料。

## 相關題目

- [[questions/2016/2016-146]]

## Imagegen prompt

```text
Create clear Traditional Chinese scientific educational concept infographic 16:9 landscape white/navy/teal, 4 concise cards, large title「數位偵測器：直接 vs 間接」. Exact card text 「直接：X 光 → 電荷。」 「典型光導體：非晶硒 a-Se。」 「間接：X 光 → 可見光 → 電荷。」 「典型閃爍體：CsI；再由光二極體轉換。」 Visualization: two clean side-by-side flow lanes, left X-ray icon into a-Se block then charges/readout, right X-ray into CsI scintillator then visible light photons into photodiode then charge/readout. Clearly label energy steps, no extra paths. Footer exact「教學概念圖｜待醫師覆核」. No extra assertions or percentages/formula. Use schematic diagrams, no decorative English slogans.
```

## 圖像讀回 QA

已視覺讀回標題、圖文對應、警語及待覆核頁腳；圖像為示意，不視為醫師核准。
