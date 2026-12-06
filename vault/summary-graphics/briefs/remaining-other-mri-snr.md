---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - Physics
source_concept: mri-snr
source_sha256: fc031e65b5ec758b502ccef02e6f070b758a900e0bae506184e7458e3d11e2d9
date: 2026-09-09
---

# MRI SNR：三個常見取捨

![[summary-graphics/images/remaining-other-mri-snr-v1.png]]

來源概念：[[concepts/mri-snr]]

> [!warning] 待醫師覆核
> AI 生成教學示意，非真實病例；本輪圖稿供本機審核。

## 圖中文字

- 體素較大：SNR 增加，空間解析度降低。[^1]
- 平均次數增加：SNR 增加，掃描較久。[^1]
- 接收頻寬較窄：SNR 增加，化學位移偽影可加重。[^1]
- 比較時須固定其他條件。[^1]

## 查核來源

[^1]: 本輪公開網頁摘要／段落查核（2026-09-09），未宣稱付費全文已閱讀。[來源 1](https://academy.siemens-healthineers.com/_/en-us/mr-image-quality-cognizance/)；[來源 2](https://www.magnetomworld.siemens-healthineers.com/clinical-corner/application-tips/bandwidth-mri.html)

## 醫師覆核提醒

不把場強與SNR簡化為所有系統恆定線性，平均次數與SNR不是線性。

## 相關題目

- [[questions/2016/2016-259]]
- [[questions/2019/2019-465]]
- [[questions/2020/2020-417]]

## Imagegen prompt

```text
Traditional Chinese radiology educational concept infographic 16:9 white navy teal, large readable text. Title「MRI SNR：三個常見取捨」. Exact cards: 「體素較大：SNR 增加，空間解析度降低。」 「平均次數增加：SNR 增加，掃描較久。」 「接收頻寬較窄：SNR 增加，化學位移偽影可加重。」 「比較時須固定其他條件。」. Visual: three rows matching knob changes and tradeoffs using voxel cubes, repeatedsampling stopwatch, bandwidth frequencyband. No mathematicalscales no fakeanatomicalMRI. Footer exact「教學概念圖｜待醫師覆核」. No unsupported extra facts.
```

## 圖像讀回 QA

已視覺讀回標題、圖文對應、警語及待覆核頁腳；圖像為示意，不視為醫師核准。
