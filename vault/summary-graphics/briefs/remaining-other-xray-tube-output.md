---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - Physics
source_concept: xray-tube-output
source_sha256: 894635076e9fe1c2c5d815ccb99a8cb9cf71ec2a3240b5843084d0a2d9b139bb
date: 2026-09-09
---

# X 光輸出：mAs 與 kVp 不同

![[summary-graphics/images/remaining-other-xray-tube-output-v1.png]]

來源概念：[[concepts/xray-tube-output]]

> [!warning] 待醫師覆核
> AI 生成教學示意，非真實病例；本輪圖稿供本機審核。

## 圖中文字

- 其他條件固定：mAs 增加，光子量增加。[^1]
- kVp 增加會改變能譜與輸出。[^1]
- kVp 平方關係是近似估算。[^1]
- 輸出也受濾片、波形及量測條件影響。[^1]

## 查核來源

[^1]: 本輪公開網頁摘要／段落查核（2026-09-09），未宣稱付費全文已閱讀。[來源 1](https://www-pub.iaea.org/mtcd/publications/pdf/pub1564webnew-74666420.pdf)；[來源 2](https://www-pub.iaea.org/MTCD/publications/PDF/p15730-PUB2101_web.pdf)

## 醫師覆核提醒

不把kVp平方律當所有能量/設備精確定律，無患者劑量推算。

## 相關題目

- [[questions/2018/2018-379]]

## 本次生成／校正提示詞

```text
Precise scientific correction of right energy spectrum chart only. Preserve all text, colors, mAs panel and footer. Each spectrum curve must fall to ZERO exactly at its labelled endpoint: low kVp blue curve ends on baseline directly above low kVp vertical dashed endpoint; high kVp teal curve ends on baseline directly above high kVp dashed endpoint. No curve or fill whatsoever to the right of its endpoint. Keep high kVp peak and area larger. Add axis names photon energy (horizontal) and relative photon number (vertical), no numeric values. Preserve Traditional Chinese cards verbatim.
```

## Imagegen prompt

```text
Traditional Chinese educational radiology concept diagram landscape16:9, flat clean white navyteal, bigreadabletext. Title「X 光輸出：mAs 與 kVp 不同」. Exactly fourcards 「其他條件固定：mAs 增加，光子量增加。」 「kVp 增加會改變能譜與輸出。」 「kVp 平方關係是近似估算。」 「輸出也受濾片、波形及量測條件影響。」. Visual two controlknobs mAs photonnumber schematic moredots atsamecolor versus kVp energyspectrum with higherendpoint andlargerarea no exactaxes. Label 概念示意.. Footer「教學概念圖｜待醫師覆核」. No extra claims or slogans.
```

## 圖像讀回 QA

已視覺讀回標題、圖文對應、警語及待覆核頁腳；圖像為示意，不視為醫師核准。

## 校正紀錄摘要

兩條能譜在各自標示端點歸零，避免超過最大光子能量。
