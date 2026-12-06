---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - Physics
source_concept: mri-pulse-sequence-identification
source_sha256: ae22d32142fbf29a6f35f42d1e75912cb607e02759eb33e8d3ad18fc3ff9b12b
date: 2026-09-09
---

# SE、FSE 與 GRE：回波怎麼來？

![[summary-graphics/images/remaining-other-mri-pulse-sequence-identification-v1.png]]

來源概念：[[concepts/mri-pulse-sequence-identification]]

> [!warning] 待醫師覆核
> AI 生成教學示意，非真實病例；本輪圖稿供本機審核。

## 圖中文字

- SE：激發後，以 RF 脈衝重聚。[^1]
- FSE：一個 TR 內產生多個回波。[^1]
- GRE：利用梯度反轉形成回波。[^1]
- GRE 對磁化率效應較敏感。[^1]

## 查核來源

[^1]: 本輪公開網頁摘要／段落查核（2026-09-09），未宣稱付費全文已閱讀。[來源 1](https://pubs.rsna.org/doi/10.1148/rg.262055063)

## 醫師覆核提醒

基本序列示意，現代可變 refocusing flip angle 不限全部180度；避免所有GRE都是T2*加權或必定小於90度。

## 相關題目

- [[questions/2017/2017-089]]
- [[questions/2017/2017-090]]

## Imagegen prompt

```text
Traditional Chinese radiology educational concept infographic 16:9 white navy teal, large readable text. Title「SE、FSE 與 GRE：回波怎麼來？」. Exact cards: 「SE：激發後，以 RF 脈衝重聚。」 「FSE：一個 TR 內產生多個回波。」 「GRE：利用梯度反轉形成回波。」 「GRE 對磁化率效應較敏感。」. Visual: three simple lanes labeled SE / FSE / GRE. SE excitation then RF refocusing then one echo; FSE excitation then repeated refocusing and echoes; GRE excitation then bipolar gradient and echo. No numericalflipangles, label 概念流程 not exact pulse timing. Footer exact「教學概念圖｜待醫師覆核」. No unsupported extra facts.
```

## 圖像讀回 QA

已視覺讀回標題、圖文對應、警語及待覆核頁腳；圖像為示意，不視為醫師核准。

## 校正紀錄摘要

不可靠的 pulse 波形改成序列判別流程卡。
