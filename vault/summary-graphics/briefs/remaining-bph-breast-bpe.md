---
publish: false
source_concept: breast-bpe
source_sha256: c3cce0dd494c90fcfe2f843452b506b2e6f783bb4e45e1854b851830c61e4914
status: image-generated-needs-physician-review
---

# BPE：正常乳腺的背景強化

![[summary-graphics/images/remaining-bph-breast-bpe-v1.png]]

> [!warning] 待醫師覆核
> AI 概念示意，非真實病例影像。本輪僅建立本機審核稿。

來源概念：[[concepts/breast-bpe]]

相關題目：原筆記未列固定題號，請由來源概念的考題區檢視。

## 圖中文字與來源

- BPE為正常纖維腺體之對比劑強化，分minimal、mild、moderate、marked。[^1]
- 纖維腺體量與強化程度需分開描述。[^1]

[^1]: 原概念筆記既有引用；本輪於 2026-09-09 再核對 [BPE：正常乳腺的背景強化 相關來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC7207072/)。來源支持核心示意，未追加原文以外數字。

## 視覺 QA

四格組織量近似、強化色彩逐漸增加，刻意未納入兩原筆記有差異的月經週期排程數字。

## 完整 imagegen prompt

```text
Scientific educational infographic, landscape 3:2 white navy teal, Traditional Chinese. Title 'BPE：正常乳腺的背景強化'. Four equal flat schematic breast cross-sections with IDENTICAL amount and shape of fibroglandular tissue in each; only degree of blue-green enhancement changes from nearly none to faint to moderate to strong. Headings 'Minimal' 'Mild' 'Moderate' 'Marked'. Do not use percentages or scales. Two bottom statements 'BPE 是正常纖維腺體的對比劑強化' and '纖維腺體量與強化程度，需分開描述'. Footer '概念示意圖｜待醫師覆核'. No fake MRI scans, no arrows suggesting disease progression, no claims stronger BPE is cancer, no scheduling cycle dates, no logos or added facts.
```

## 醫師覆核

- [ ] 文字及醫學內容
- [ ] 解剖與影像示意
- [ ] 是否需要此概念圖

## 共用來源概念

- [[concepts/breast-mri-bpe]]：[[2022-407]]
