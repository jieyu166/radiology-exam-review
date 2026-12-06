---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - Physics
source_concept: ionizing-radiation-type-classification
source_sha256: 56da9acc2fc93829722aefac3b6a332c49d320086d4b65e3096fd4359a79fb2f
date: 2026-09-09
---

# 游離輻射：直接與間接

![[summary-graphics/images/remaining-other-ionizing-radiation-type-classification-v1.png]]

來源概念：[[concepts/ionizing-radiation-type-classification]]

> [!warning] 待醫師覆核
> AI 生成教學示意，非真實病例；本輪圖稿供本機審核。

## 圖中文字

- 帶電粒子可直接造成游離。[^1]
- X 光與 γ 光子屬間接游離。[^1]
- 中子先產生帶電次級粒子，再造成游離。[^1]
- 分類時分清楚粒子電荷與作用機轉。[^1]

## 查核來源

[^1]: 本輪公開網頁摘要／段落查核（2026-09-09），未宣稱付費全文已閱讀。[來源 1](https://www-pub.iaea.org/mtcd/publications/pdf/pub1564webnew-74666420.pdf)

## 醫師覆核提醒

避免『光子不是粒子』否定波粒二象性；圖按直接/間接游離分。

## 相關題目

- [[questions/2020/2020-338]]

## 本次生成／校正提示詞

```text
Edit only upper right photon interaction diagram: replace green positive + secondary particle with blue electron bearing minus sign − and label 次級電子. Remove confusing 光子／中子 label above photon wave, replace with 光子. Lower right neutron row label above sphere should be 中子, its secondary positive charged particle stays positive. Left directly charged particle remains positive example. Keep all other panels/cards/footer unchanged. Scientific accurate precise object edit.
```

## Imagegen prompt

```text
Traditional Chinese educational radiology concept diagram landscape16:9, flat clean white navyteal, bigreadabletext. Title「游離輻射：直接與間接」. Exactly fourcards 「帶電粒子可直接造成游離。」 「X 光與 γ 光子屬間接游離。」 「中子先產生帶電次級粒子，再造成游離。」 「分類時分清楚粒子電荷與作用機轉。」. Visual two columns direct chargedparticle straightpath hitatoms ejectelectrons; indirect photonwave or neutron sphere firstinteraction produceschargedparticle thenelectronionization. Arrows causallefttoright. Labels 帶電粒子 光子／中子 次級帶電粒子 游離. No alpha beta shielding prescriptions.. Footer「教學概念圖｜待醫師覆核」. No extra claims or slogans.
```

## 圖像讀回 QA

已視覺讀回標題、圖文對應、警語及待覆核頁腳；圖像為示意，不視為醫師核准。

## 校正紀錄摘要

光子產生的次級電子改為負電荷，中子次級帶電粒子示例保留正電荷。
