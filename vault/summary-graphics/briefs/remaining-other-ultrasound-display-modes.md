---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - US
  - Physics
source_concept: ultrasound-display-modes
source_sha256: 92d2ff3f8d21b214e05bcf4f043af4e0cc147cecc2b98ec537fd455ab86c7305
date: 2026-09-09
---

# 超音波 A、B、M 模式

![[summary-graphics/images/remaining-other-ultrasound-display-modes-v1.png]]

來源概念：[[concepts/ultrasound-display-modes]]

> [!warning] 待醫師覆核
> AI 生成教學示意，非真實病例；本輪圖稿供本機審核。

## 圖中文字

- A-mode：振幅對深度。[^1]
- B-mode：回音振幅轉成灰階亮度。[^1]
- M-mode：固定掃描線隨時間變化。[^1]
- M-mode 橫軸時間，縱軸深度。[^1]

## 查核來源

[^1]: 本輪公開網頁摘要／段落查核（2026-09-09），未宣稱付費全文已閱讀。[來源 1](https://teachersinstitute.yale.edu/curriculum/units/1983/7/83.07.05.x.html)；[來源 2](https://pubmed.ncbi.nlm.nih.gov/12853678/)

## 醫師覆核提醒

A模式橫軸可由往返時間標定深度；避免與M模式座標軸對調。

## 相關題目

- [[questions/2020/2020-418]]

## Imagegen prompt

```text
Traditional Chinese scientific-educational radiology concept diagram, landscape16:9 white/navy/teal, sparse large text and clean diagrams. Title「超音波 A、B、M 模式」. Four exact text cards 「A-mode：振幅對深度。」 「B-mode：回音振幅轉成灰階亮度。」 「M-mode：固定掃描線隨時間變化。」 「M-mode 橫軸時間，縱軸深度。」 Visual: three side-by-side schematic plots: A amplitude y vs depth x spikes; B gray bright anatomical outline no axes needed; M time horizontal x and depth downward vertical y, oscillating bright line over time. Labels exactly 振幅 深度 時間, correct axes especially M depth down. Footer exact「教學概念圖｜待醫師覆核」. No additional numerical values, no added unsupported facts, no decorative slogans.
```

## 圖像讀回 QA

已視覺讀回標題、圖文對應、警語及待覆核頁腳；圖像為示意，不視為醫師核准。
