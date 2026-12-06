---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - Physics
source_concept: half-value-layer
source_sha256: 3770944e21aa5be21de8550e074c162590426178b3c837999f1f352e8018a82a
date: 2026-09-09
---

# 半值層 HVL：每層減半

![[summary-graphics/images/remaining-other-half-value-layer-v1.png]]

來源概念：[[concepts/half-value-layer]]

> [!warning] 待醫師覆核
> AI 生成教學示意，非真實病例；本輪圖稿供本機審核。

## 圖中文字

- HVL：使射束空氣克馬減半的材料厚度。[^1]
- 單能、窄束條件：每增加一個 HVL 再減半。[^1]
- 1 層 50%；2 層 25%；5 層 3.125%。[^1]
- 多能束有束硬化，不能直接套用等厚逐層減半。[^1]

## 查核來源

[^1]: 本輪公開網頁摘要／段落查核（2026-09-09），未宣稱付費全文已閱讀。[來源 1](https://www-pub.iaea.org/mtcd/publications/pdf/pub1564webnew-74666420.pdf)

## 醫師覆核提醒

保留單能與窄束限制；不把多能X光束的每一層HVL當成相同厚度。

## 相關題目

- [[questions/2017/2017-213]]

## Imagegen prompt

```text
Create clear Traditional Chinese scientific educational concept infographic 16:9 landscape white/navy/teal, 4 concise cards, large title「半值層 HVL：每層減半」. Exact card text 「HVL：使射束空氣克馬減半的材料厚度。」 「單能、窄束條件：每增加一個 HVL 再減半。」 「1 層 50%；2 層 25%；5 層 3.125%。」 「多能束有束硬化，不能直接套用等厚逐層減半。」 Visualization: three or five flat shielding slabs with decreasing ray count, only label initial100%, afterfirst50%, aftersecond25%, afterfifth3.125%. Diagram must not imply all diagnostic polyenergetic beam layers equal. Bold monoenergetic condition above drawing. Footer exact「教學概念圖｜待醫師覆核」. No extra assertions or percentages/formula. Use schematic diagrams, no decorative English slogans.
```

## 圖像讀回 QA

已視覺讀回標題、圖文對應、警語及待覆核頁腳；圖像為示意，不視為醫師核准。
