---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - Physics
source_concept: proton-density-mri
source_sha256: c3b83b7bff71735ac045c95a57fb98c68da92d4a2a36dff3d5b3b4dcf7e25c9a
date: 2026-09-09
---

# PD 加權：減少 T1、T2 的影響

![[summary-graphics/images/remaining-other-proton-density-mri-v1.png]]

來源概念：[[concepts/proton-density-mri]]

> [!warning] 待醫師覆核
> AI 生成教學示意，非真實病例；本輪圖稿供本機審核。

## 圖中文字

- 訊號與可偵測的氫質子密度有關。[^1]
- 傳統 SE：長 TR 減少 T1 加權。[^1]
- 短 TE 減少 T2 衰減影響。[^1]
- 實際對比仍受序列與其他參數影響。[^1]

## 查核來源

[^1]: 本輪公開網頁摘要／段落查核（2026-09-09），未宣稱付費全文已閱讀。[來源 1](https://pubmed.ncbi.nlm.nih.gov/7855348/)；[來源 2](https://pubs.rsna.org/doi/10.1148/rg.262055063)

## 醫師覆核提醒

原擬共用T1/T2組織圖不涵蓋PD核心，另圖；longTRshortTE僅傳統SE。

## 相關題目

- [[questions/2016/2016-197]]

## 本次生成／校正提示詞

```text
Traditional Chinese educational concept infographic landscape16:9 white navyteal, bigcleartext. Title「PD 加權：減少 T1、T2 的影響」. Exactcards 「訊號與可偵測的氫質子密度有關。」 「傳統 SE：長 TR 減少 T1 加權。」 「短 TE 減少 T2 衰減影響。」 「實際對比仍受序列與其他參數影響。」. Visual samevoxel boxes morehydrogen dots vs fewer, threeparametercards 長TR / 短TE / PD加權, no brainMRI no alldensealwaysbrightclaim.. Footer「教學概念圖｜待醫師覆核」. No extra claims, no slogans, no fabricated patientimages.
```

## Imagegen prompt

```text
Traditional Chinese educational concept infographic landscape16:9 white navyteal, bigcleartext. Title「PD 加權：減少 T1、T2 的影響」. Exactcards 「訊號與可偵測的氫質子密度有關。」 「傳統 SE：長 TR 減少 T1 加權。」 「短 TE 減少 T2 衰減影響。」 「實際對比仍受序列與其他參數影響。」. Visual samevoxel boxes morehydrogen dots vs fewer, threeparametercards 長TR / 短TE / PD加權, no brainMRI no alldensealwaysbrightclaim.. Footer「教學概念圖｜待醫師覆核」. No extra claims, no slogans, no fabricated patientimages.
```

## 圖像讀回 QA

已視覺讀回標題、圖文對應、警語及待覆核頁腳；圖像為示意，不視為醫師核准。
