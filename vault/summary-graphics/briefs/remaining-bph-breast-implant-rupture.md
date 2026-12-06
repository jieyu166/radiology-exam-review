---
publish: false
source_concept: breast-implant-rupture
source_sha256: 366e3bda2f915aa9dfc0313fb00a0121df8422a1fc61d06b427f091ec1d4ba9d
status: image-generated-needs-physician-review
---

# 矽膠植入物破裂：囊內 vs 囊外

![[summary-graphics/images/remaining-bph-breast-implant-rupture-v1.png]]

> [!warning] 待醫師覆核
> AI 概念示意，非真實病例影像。本輪僅建立本機審核稿。

來源概念：[[concepts/breast-implant-rupture]]

相關題目：[[2019-007]]、[[2020-186]]、[[2020-207]]

## 圖中文字與來源

- 囊內破裂：矽膠仍侷限纖維囊內，塌陷外殼可形成MRI linguine sign。[^1]
- 囊外破裂：矽膠逸出纖維囊外，US可見snowstorm sign。[^1]

[^1]: 原概念筆記既有引用；本輪於 2026-09-09 再核對 [矽膠植入物破裂：囊內 vs 囊外 相關來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC3259319/)。來源支持核心示意，未追加原文以外數字。

## 視覺 QA

纖維囊橘色邊界、塌陷殼、囊外矽膠以清楚色例區分；沒有將淋巴結矽膠單獨當活動性破裂。

## 完整 imagegen prompt

```text
Scientific educational single infographic in landscape, white background navy teal, large Traditional Chinese. Title '矽膠植入物破裂：囊內 vs 囊外'. TWO side-by-side large flat schematic implant cross-sections. LEFT 'Intracapsular 囊內' outer fibrous capsule is continuous smooth orange border, collapsed thin implant shell as multiple dark wavy lines floating within teal silicone INSIDE orange border. Labels '纖維囊仍完整' and 'MRI：Linguine sign'. RIGHT 'Extracapsular 囊外' fibrous capsule has obvious gap and teal silicone droplets outside the capsule within surrounding tissue. Labels '矽膠逸出纖維囊外' and 'US：可見 Snowstorm sign'. Bottom small legend '橘色：纖維囊' '深色曲線：塌陷外殼' '藍綠色：矽膠'. Footer '概念示意圖｜待醫師覆核'. No real scan, no claims lymph node silicone alone proves active rupture, no numbers, no extra clinical recommendations.
```

## 醫師覆核

- [ ] 文字及醫學內容
- [ ] 解剖與影像示意
- [ ] 是否需要此概念圖

## 共用來源概念

- [[concepts/breast-implant-rupture-imaging]]：[[2019-006]]、[[2020-348]]、[[2021-014]]
