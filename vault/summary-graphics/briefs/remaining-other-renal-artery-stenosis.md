---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - US
  - IR
source_concept: renal-artery-stenosis
source_sha256: d530c3a827eccfbd899fef42ac132af42ce7b8e386fddbbf69fa2d92d9657337
date: 2026-09-09
---

# 腎動脈狹窄：位置與波形

![[summary-graphics/images/remaining-other-renal-artery-stenosis-v1.png]]

來源概念：[[concepts/renal-artery-stenosis]]

> [!warning] 待醫師覆核
> AI 生成教學示意，非真實病例；本輪圖稿供本機審核。

## 圖中文字

- 粥狀硬化：常見於開口與近端。[^1]
- FMD：常見於中遠段，可呈串珠狀。[^1]
- 狹窄處流速增加。[^1]
- 下游可見 tardus-parvus：上升慢、振幅低。[^1]

## 查核來源

[^1]: 本輪公開網頁摘要／段落查核（2026-09-09），未宣稱付費全文已閱讀。[來源 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC3567456/)；[來源 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC6732112/)

## 醫師覆核提醒

不引用PSV/RAR固定門檻或原文『小腎高RI＝一律不介入』；血流動力學與治療需完整臨床判斷。

## 相關題目

- [[questions/2016/2016-224]]
- [[questions/2016/2016-281]]
- [[questions/2017/2017-198]]
- [[questions/2017/2017-279]]
- [[questions/2018/2018-192]]
- [[questions/2021/2021-320]]

## Imagegen prompt

```text
Scientific-educational Traditional Chinese radiology infographic, landscape16:9 navy/teal/white. Large exact title「腎動脈狹窄：位置與波形」 and four exact cards 「粥狀硬化：常見於開口與近端。」 「FMD：常見於中遠段，可呈串珠狀。」 「狹窄處流速增加。」 「下游可見 tardus-parvus：上升慢、振幅低。」 Visual: two simplified aorta-to-renal-artery-to-kidney diagrams, left proximal ostial plaque narrows artery, right mid-distal alternating narrowed and dilated beading FMD. Below, qualitative comparison normal sharp-upstroke waveform versus delayed low broad systolic waveform on matched axes labeled 正常 下游 tardus-parvus; no numerical axes or thresholds. Exact footer「教學示意圖｜待醫師覆核」. Only conceptual illustrations, no real scan, no additional medical claims, no decorative slogans. Red/blue Doppler never means artery/vein.
```

## 圖像讀回 QA

已視覺讀回標題、圖文對應、警語及待覆核頁腳；圖像為示意，不視為醫師核准。

## 校正紀錄摘要

狹窄處頻譜的錯誤正常標籤已更正。
