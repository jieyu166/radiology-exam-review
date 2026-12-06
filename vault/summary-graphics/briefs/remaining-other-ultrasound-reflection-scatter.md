---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - US
  - Physics
source_concept: ultrasound-reflection-scatter
source_sha256: 2caad1ffeb910bd7a37b63df93515fc74f0efd21bd9698d58231b75b1e0a6fe3
date: 2026-09-09
---

# 超音波：鏡面反射與散射

![[summary-graphics/images/remaining-other-ultrasound-reflection-scatter-v1.png]]

來源概念：[[concepts/ultrasound-reflection-scatter]]

> [!warning] 待醫師覆核
> AI 生成教學示意，非真實病例；本輪圖稿供本機審核。

## 圖中文字

- 大而平滑的界面：鏡面反射。[^1]
- 入射角等於反射角。[^1]
- 近垂直入射時，回音較容易返回探頭。[^1]
- 小散射體將聲能散向多個方向。[^1]

## 查核來源

[^1]: 本輪公開網頁摘要／段落查核（2026-09-09），未宣稱付費全文已閱讀。[來源 1](https://iris.who.int/bitstream/handle/10665/43179/9241592990_eng.pdf)

## 醫師覆核提醒

原文90度為相對界面角度；圖不把鏡面反射限制於垂直入射。Reynolds紊流不納入此圖。

## 相關題目

- [[questions/2019/2019-147]]
- [[questions/2019/2019-148]]

## Imagegen prompt

```text
Traditional Chinese teaching concept diagram landscape16:9 white navy teal readable sparse. Title「超音波：鏡面反射與散射」. Cards exactly 「大而平滑的界面：鏡面反射。」 「入射角等於反射角。」 「近垂直入射時，回音較容易返回探頭。」 「小散射體將聲能散向多個方向。」. Visual left smoothhorizontalinterface with incident diagonal raydownright and reflectedrayupright symmetrical about verticalnormal dashed; equalangle arcs. Right manytinyparticles one incidentray branches severaldirections. No mirrorrefraction mixed. Footer「教學概念圖｜待醫師覆核」. No unsupported additions.
```

## 圖像讀回 QA

已視覺讀回標題、圖文對應、警語及待覆核頁腳；圖像為示意，不視為醫師核准。

## 校正紀錄摘要

近垂直入射回音返回探頭提醒移回鏡面反射欄。
