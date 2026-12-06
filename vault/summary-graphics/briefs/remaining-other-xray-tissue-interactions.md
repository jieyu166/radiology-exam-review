---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - Physics
source_concept: xray-tissue-interactions
source_sha256: 02a62a883ae6e3a349968b49696f65551763b18f3cf2feebd122b1bf0f0238be
date: 2026-09-09
---

# 光電效應 vs 康普頓散射

![[summary-graphics/images/remaining-other-xray-tissue-interactions-v1.png]]

來源概念：[[concepts/xray-tissue-interactions]]

> [!warning] 待醫師覆核
> AI 生成教學示意，非真實病例；本輪圖稿供本機審核。

## 圖中文字

- 光電效應：入射光子被完全吸收。[^1]
- 內層電子被釋出，形成光電子。[^1]
- 康普頓散射：光子改變方向並降低能量。[^1]
- 能量部分轉移給反沖電子。[^1]

## 查核來源

[^1]: 本輪公開網頁摘要／段落查核（2026-09-09），未宣稱付費全文已閱讀。[來源 1](https://www-pub.iaea.org/mtcd/publications/pdf/pub1564webnew-74666420.pdf)

## 醫師覆核提醒

僅比較兩機轉；不把所有診斷能量與所有組織一概宣稱同一主導作用。可共用於 photoelectric-effect-conditions 的核心機轉，不涵蓋其所有能量條件。

## 相關題目

- [[questions/2018/2018-345]]

## Imagegen prompt

```text
Create clear Traditional Chinese scientific educational concept infographic 16:9 landscape white/navy/teal, 4 concise cards, large title「光電效應 vs 康普頓散射」. Exact card text 「光電效應：入射光子被完全吸收。」 「內層電子被釋出，形成光電子。」 「康普頓散射：光子改變方向並降低能量。」 「能量部分轉移給反沖電子。」 Visualization: two panels: photoelectric incoming wavy photon ends at inner electron and electron exits, NO scattered photon; Compton incoming photon strikes electron, lower energy wavy scattered photon exits angle and recoil electron separate arrow. Label 入射光子 光電子 散射光子 反沖電子. Avoid triple extra unidentified arrows. Footer exact「教學概念圖｜待醫師覆核」. No extra assertions or percentages/formula. Use schematic diagrams, no decorative English slogans.
```

## 圖像讀回 QA

已視覺讀回標題、圖文對應、警語及待覆核頁腳；圖像為示意，不視為醫師核准。

## 校正紀錄摘要

康普頓散射光子已改為較長波長，並清楚分開反沖電子。
