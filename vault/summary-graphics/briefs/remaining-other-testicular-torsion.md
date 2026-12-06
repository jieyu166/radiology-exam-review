---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - US
source_concept: testicular-torsion
source_sha256: 558f80d8fcfa092d3f58a6fb70d33edd4f71098db778c11e31267210380b4475
date: 2026-09-09
---

# 睪丸扭轉

![[summary-graphics/images/remaining-other-testicular-torsion-v1.png]]

來源概念：[[concepts/testicular-torsion]]

> [!warning] 待醫師覆核
> AI 生成教學示意，非真實病例；本輪圖稿供本機審核。

## 圖中文字

- 精索扭轉：尋找 whirlpool sign。[^1]
- 患側血流可減少或消失。[^1]
- 部分／間歇性扭轉仍可能保有血流。[^1]
- 有血流不能排除扭轉；疑似病例需緊急評估。[^1]

## 查核來源

[^1]: 本輪公開網頁摘要／段落查核（2026-09-09），未宣稱付費全文已閱讀。[來源 1](https://pubmed.ncbi.nlm.nih.gov/29468365/)

## 醫師覆核提醒

不使用固定 RI cutoff 或保留率；圖面突出保留血流仍可能扭轉。

## 相關題目

- [[questions/2016/2016-220]]
- [[questions/2017/2017-112]]
- [[questions/2018/2018-308]]
- [[questions/2019/2019-356]]

## Imagegen prompt

```text
Use case scientific-educational. Traditional Chinese radiology Summary infographic, 16:9 landscape, white navy teal, legible large exact text. Title「睪丸扭轉」. Four concise cards exact: 「精索扭轉：尋找 whirlpool sign。」 「患側血流可減少或消失。」 「部分／間歇性扭轉仍可能保有血流。」 「有血流不能排除扭轉；疑似病例需緊急評估。」 Footer exact「教學示意圖｜待醫師覆核」. Visual: paired simplified testes with normal untwisted cord left and tightly twisted cord right; prominent magnified whirlpool cross-section, simple conceptual anatomy. Do not label absence of flow in all torsions. No other medical claims/numbers. No decorative slogans. No fake real scan. Minimal well-labeled conceptual diagrams. Doppler color must never be labeled artery-versus-vein.
```

## 圖像讀回 QA

已視覺讀回標題、圖文對應、警語及待覆核頁腳；圖像為示意，不視為醫師核准。

## 校正紀錄摘要

仿真 US 僅教學示意、非真實病例；醫師覆核時請核對保留血流仍不能排除扭轉的限制。
