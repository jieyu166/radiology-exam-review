---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - US
  - Physics
source_concept: ultrasound-speed-artifact
source_sha256: 1160fd7b28e3e9e111e8a0471ce15663f1925388b762f0be02d99f94e6e722ee
date: 2026-09-09
---

# 聲速誤差：位置為何錯了？

![[summary-graphics/images/remaining-other-ultrasound-speed-artifact-v1.png]]

來源概念：[[concepts/ultrasound-speed-artifact]]

> [!warning] 待醫師覆核
> AI 生成教學示意，非真實病例；本輪圖稿供本機審核。

## 圖中文字

- 系統假設軟組織聲速為 1540 m/s。[^1]
- 實際較慢：回音晚到，顯示位置偏深。[^1]
- 實際較快：回音早到，顯示位置偏淺。[^1]
- 這是深度方向的定位誤差。[^1]

## 查核來源

[^1]: 本輪公開網頁摘要／段落查核（2026-09-09），未宣稱付費全文已閱讀。[來源 1](https://meridian.allenpress.com/aplm/article/134/10/1541/460929/Ultrasound-Physics-and-Instrumentation-for)

## 醫師覆核提醒

真實位置和顯示位置須清楚區分，與折射造成側向偏移不同。

## 相關題目

- [[questions/2016/2016-017]]

## Imagegen prompt

```text
Traditional Chinese scientific-educational radiology concept diagram, landscape16:9 white/navy/teal, sparse large text and clean diagrams. Title「聲速誤差：位置為何錯了？」. Four exact text cards 「系統假設軟組織聲速為 1540 m/s。」 「實際較慢：回音晚到，顯示位置偏深。」 「實際較快：回音早到，顯示位置偏淺。」 「這是深度方向的定位誤差。」 Visual: two depth rulers with transducer above and identical true target depth dashed horizontal line. SLOW medium case displayed target BELOW true line; FAST medium displayed target ABOVE true line. Exactly label 真實位置 虛線 and 顯示位置 solid dot, 深度↓. Avoid lateral arrows. Footer exact「教學概念圖｜待醫師覆核」. No additional numerical values, no added unsupported facts, no decorative slogans.
```

## 圖像讀回 QA

已視覺讀回標題、圖文對應、警語及待覆核頁腳；圖像為示意，不視為醫師核准。
