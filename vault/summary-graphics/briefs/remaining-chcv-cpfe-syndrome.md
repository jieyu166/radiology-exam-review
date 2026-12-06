---
publish: false
subspecialty:
  - CH
source_concept: cpfe-syndrome
source_concepts:
  - cpfe-syndrome
source_sha256: a1195f6c74cf7520a8943d89c0ba5bdf6316fd3df7d1d5d6d1e311356b9a4326
status: image-generated-needs-physician-review
---

# CPFE：肺氣腫與肺纖維化並存

![[summary-graphics/images/remaining-chcv-cpfe-syndrome-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/cpfe-syndrome]]

## 範圍與圖中文字

- 常見上肺氣腫與下肺纖維化並存，但分布有變異。[^1]
- 肺容積可相對保留，DLCO 仍可明顯下降。[^1]
- 注意肺高壓與肺癌等併發症。[^1]

## 來源查核

[^1]: https://doi.org/10.1164/rccm.202206-1041ST （ATS/ERS/JRS/ALAT 研究聲明）；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2017/2017-239]]

## 圖像讀回 QA

已讀回上下分布、右側三卡、變異提示。肺圖為誇張示意，不是疾病範圍定量；文字未聲稱每個 CPFE 都有蜂窩化。自動增補的生理說明符合來源，仍待醫師覆核。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
繁體中文放射科概念資訊圖，橫式白底，深藍青綠大字。標題「CPFE：肺氣腫與肺纖維化並存」。左半幅為雙肺簡潔示意，必須上下分布清楚：上肺畫較大的淡藍空腔、肺氣腫低密度空間，標「上肺常見氣腫」；下肺及基底部外周畫纖細網狀線和少量成簇胸膜下蜂窩小囊，標「下肺常見纖維化」。不要真實CT，不放真實病例。右半三卡：「肺功能陷阱：肺容積可相對保留」「氣體交換：DLCO 明顯下降」「併發症：留意肺高壓、肺癌」。下方醒目文字「肺量測接近正常，不等於肺部病變輕微」。小字「分布可以變異；須整合 HRCT 與肺功能」，頁脚「概念示意｜內容待醫師覆核」。不要畫治療或藥物，不写百分比或固定診斷閾值。
```
