---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - Physics
  - MR
source_concept: mri-scan-time-parameters
source_sha256: 92901a0b811484bf2af83cfb8776d48de521fd424f8b48a0c9882bbdde01a01f
date: 2026-09-09
---

# MRI 掃描時間：哪些參數會拉長？

![[summary-graphics/images/remaining-other-mri-scan-time-parameters-v1.png]]

來源概念：[[concepts/mri-scan-time-parameters]]

> [!warning] 待醫師覆核
> AI 生成教學示意，非真實病例；本輪圖稿供本機審核。

## 圖中文字

- 傳統 2D FSE：時間約為 TR × Ny × NEX ÷ ETL。[^1]
- TR、相位編碼步數、平均次數增加，時間增加。[^1]
- ETL 增加，可減少所需重複次數。[^1]
- 平行成像、3D 與其他加速需另行考量。[^1]

## 查核來源

[^1]: 本輪公開網頁摘要／段落查核（2026-09-09），未宣稱付費全文已閱讀。[來源 1](https://pubs.rsna.org/doi/10.1148/rg.262055063)；[來源 2](https://academy.siemens-healthineers.com/_/en-us/mr-essentials-image-quality-online-training/)

## 醫師覆核提醒

限傳統2D FSE且其他參數固定；不宣稱Nx/TE對所有實際protocol均無影響。

## 相關題目

- [[questions/2018/2018-343]]

## Imagegen prompt

```text
Traditional Chinese radiology educational concept infographic 16:9 white navy teal, large readable text. Title「MRI 掃描時間：哪些參數會拉長？」. Exact cards: 「傳統 2D FSE：時間約為 TR × Ny × NEX ÷ ETL。」 「TR、相位編碼步數、平均次數增加，時間增加。」 「ETL 增加，可減少所需重複次數。」 「平行成像、3D 與其他加速需另行考量。」. Visual: central formula TR × Ny × NEX / ETL with clear fraction or division; numerator factors arrowclocklonger, denominator ETL arrowclockshorter. Define Ny 相位編碼步數 NEX 平均次數 ETL 回波串長度. No detailedpulsewave. Footer exact「教學概念圖｜待醫師覆核」. No unsupported extra facts.
```

## 圖像讀回 QA

已視覺讀回標題、圖文對應、警語及待覆核頁腳；圖像為示意，不視為醫師核准。
