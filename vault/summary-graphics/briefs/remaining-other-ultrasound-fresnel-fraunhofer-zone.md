---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - US
  - Physics
source_concept: ultrasound-fresnel-fraunhofer-zone
source_sha256: d5e221db5155a3c02de098988d3cb2a207178c4c3c01bda3aeae3ef6d9b1499e
date: 2026-09-09
---

# 超音波波束：近場、焦區、遠場

![[summary-graphics/images/remaining-other-ultrasound-fresnel-fraunhofer-zone-v1.png]]

來源概念：[[concepts/ultrasound-fresnel-fraunhofer-zone]]

> [!warning] 待醫師覆核
> AI 生成教學示意，非真實病例；本輪圖稿供本機審核。

## 圖中文字

- Fresnel：近場，干涉使聲壓分布較複雜。[^1]
- Fraunhofer：遠場，波束逐漸發散。[^1]
- 焦區附近波束較窄，側向解析度較佳。[^1]
- 實際聚焦位置取決於探頭與設定。[^1]

## 查核來源

[^1]: 本輪公開網頁摘要／段落查核（2026-09-09），未宣稱付費全文已閱讀。[來源 1](https://pubmed.ncbi.nlm.nih.gov/12853678/)；[來源 2](https://iris.who.int/bitstream/handle/10665/43179/9241592990_eng.pdf)

## 醫師覆核提醒

教學波束示意，近遠場邊界不等同所有電子聚焦位置；避免當成所有探頭固定幾何。

## 相關題目

- [[questions/2022/2022-385]]

## Imagegen prompt

```text
Traditional Chinese teaching concept diagram landscape16:9 white navy teal readable sparse. Title「超音波波束：近場、焦區、遠場」. Cards exactly 「Fresnel：近場，干涉使聲壓分布較複雜。」 「Fraunhofer：遠場，波束逐漸發散。」 「焦區附近波束較窄，側向解析度較佳。」 「實際聚焦位置取決於探頭與設定。」. Visual single vertical probe to beam slowly narrows then expands with depth, nearzone label Fresnel, fartherzone Fraunhofer, narrowregion 焦區. Label 示意，依探頭與聚焦設定而變. No precise hard boundary equatingfocusandnearfield. Footer「教學概念圖｜待醫師覆核」. No unsupported additions.
```

## 圖像讀回 QA

已視覺讀回標題、圖文對應、警語及待覆核頁腳；圖像為示意，不視為醫師核准。
