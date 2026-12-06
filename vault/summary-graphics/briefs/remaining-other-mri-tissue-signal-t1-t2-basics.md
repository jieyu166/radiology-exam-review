---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - Physics
source_concept: mri-tissue-signal-t1-t2-basics
source_sha256: c50e830c71abc5bd16a28b2b2c09110ab1c33a0752346ee7947dcfed53be4d71
date: 2026-09-09
---

# MRI 基礎：先看加權，再看亮暗

![[summary-graphics/images/remaining-other-mri-tissue-signal-t1-t2-basics-v1.png]]

來源概念：[[concepts/mri-tissue-signal-t1-t2-basics]]

> [!warning] 待醫師覆核
> AI 生成教學示意，非真實病例；本輪圖稿供本機審核。

## 圖中文字

- 一般未抑脂 T1WI：脂肪亮、單純液體暗。[^1]
- 一般 T2WI：單純液體亮。[^1]
- 脂肪抑制、FLAIR 等會改變上述外觀。[^1]
- T1 高訊號不等於一定是脂肪。[^1]

## 查核來源

[^1]: 本輪公開網頁摘要／段落查核（2026-09-09），未宣稱付費全文已閱讀。[來源 1](https://pubs.rsna.org/doi/10.1148/rg.262055063)

## 醫師覆核提醒

不以此圖共用 proton-density-mri；此圖重點是組織訊號，PD 需另處理。

## 相關題目

- [[questions/2021/2021-055]]

## Imagegen prompt

```text
Traditional Chinese radiology educational concept infographic 16:9 white navy teal, large readable text. Title「MRI 基礎：先看加權，再看亮暗」. Exact cards: 「一般未抑脂 T1WI：脂肪亮、單純液體暗。」 「一般 T2WI：單純液體亮。」 「脂肪抑制、FLAIR 等會改變上述外觀。」 「T1 高訊號不等於一定是脂肪。」. Visual: large simple 2by2 comparison of fat and simplewater on T1 and T2; fatT1 bright, waterT1 dark, waterT2 bright, fatT2 label 依序列可變 instead of fixedblack. Use symbolic droplets, no fake patient MRI. Footer exact「教學概念圖｜待醫師覆核」. No unsupported extra facts.
```

## 圖像讀回 QA

已視覺讀回標題、圖文對應、警語及待覆核頁腳；圖像為示意，不視為醫師核准。
