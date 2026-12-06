---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - US
source_concept: us-contrast-agents-sonazoid
source_sha256: a0e845a5a8f9b64e3a6673f805ddb58b921cb905bf80416801bb09ee167526ec
date: 2026-09-09
---

# Sonazoid：血管相與 Kupffer 相

![[summary-graphics/images/remaining-other-us-contrast-agents-sonazoid-v1.png]]

來源概念：[[concepts/us-contrast-agents-sonazoid]]

> [!warning] 待醫師覆核
> AI 生成教學示意，非真實病例；本輪圖稿供本機審核。

## 圖中文字

- 早期血管相觀察血流與強化。[^1]
- 約 10 分鐘後可觀察 Kupffer 相。[^1]
- 肝內 Kupffer 細胞攝取微氣泡。[^1]
- Kupffer 相缺損不能單獨判定惡性。[^1]

## 查核來源

[^1]: 本輪公開網頁摘要／段落查核（2026-09-09），未宣稱付費全文已閱讀。[來源 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7446696/)；[來源 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC12825900/)

## 醫師覆核提醒

不與純血池 CEUS 圖直接共用；保留缺損非惡性專一，無劑量或 LI-RADS 閾值。

## 相關題目

- [[questions/2019/2019-250]]

## 本次生成／校正提示詞

```text
Scientific-educational infographic, Traditional Chinese, landscape 16:9 white navy teal, consistent with existing medical summary graphics. Title「Sonazoid：血管相與 Kupffer 相」. Four exact concise points: 「早期血管相觀察血流與強化。」 「約 10 分鐘後可觀察 Kupffer 相。」 「肝內 Kupffer 細胞攝取微氣泡。」 「Kupffer 相缺損不能單獨判定惡性。」. Visual: two panels: intravascular bubbles in vessel early; later cartoon liver Kupffer macrophage engulfing bubbles inside liver sinusoid and liver schematic bright background with darker focal defect. No timing of HCC diagnosis. No macrophage mistaken hepatocyte. Footer「教學概念圖｜待醫師覆核」. Do not invent further claims. Clearly diagrammatic not real medical scan.
Correction: Precise text-only edit. In middle Kupffer cell panel replace the top Chinese caption with exact English "Kupffer cell uptake" and replace the bottom incorrect Chinese label 肝寶 with exact English "Hepatic sinusoid". Preserve all illustrations and other labels, four top claims, footer unchanged. Do not add any new text.
```

## Imagegen prompt

```text
Scientific-educational infographic, Traditional Chinese, landscape 16:9 white navy teal, consistent with existing medical summary graphics. Title「Sonazoid：血管相與 Kupffer 相」. Four exact concise points: 「早期血管相觀察血流與強化。」 「約 10 分鐘後可觀察 Kupffer 相。」 「肝內 Kupffer 細胞攝取微氣泡。」 「Kupffer 相缺損不能單獨判定惡性。」. Visual: two panels: intravascular bubbles in vessel early; later cartoon liver Kupffer macrophage engulfing bubbles inside liver sinusoid and liver schematic bright background with darker focal defect. No timing of HCC diagnosis. No macrophage mistaken hepatocyte. Footer「教學概念圖｜待醫師覆核」. Do not invent further claims. Clearly diagrammatic not real medical scan.
```

## 圖像讀回 QA

已視覺讀回標題、圖文對應、警語及待覆核頁腳；圖像為示意，不視為醫師核准。
