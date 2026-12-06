---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - RP
source_concept: ct-scan-parameters
source_sha256: bae801d1f9434497bb5a74e1564769603a2fa42ec3a316b4c62c070e374441d4
date: 2026-09-09
---

# CT Pitch：一圈前進多少？

![[summary-graphics/images/remaining-other-ct-scan-parameters-v1.png]]

來源概念：[[concepts/ct-scan-parameters]]

> [!warning] 待醫師覆核
> AI 生成教學示意，非真實病例；本輪圖稿供本機審核。

## 圖中文字

- Pitch 用於螺旋掃描。[^1]
- Pitch＝每圈床台前進距離 ÷ 總準直寬度。[^1]
- 其他條件固定時，較高 pitch 覆蓋較快。[^1]
- 劑量與影像品質仍受自動曝光等設定影響。[^1]

## 查核來源

[^1]: 本輪公開網頁摘要／段落查核（2026-09-09），未宣稱付費全文已閱讀。[來源 1](https://doi.org/10.2214/ajr.12.9768)

## 醫師覆核提醒

不以提高pitch保證降低所有motionartifact或劑量；分母總準直寬度非單層厚度。

## 相關題目

- [[questions/2019/2019-216]]
- [[questions/2019/2019-217]]

## 本次生成／校正提示詞

```text
Edit only the two lower helical diagrams: REMOVE both distance brackets, vertical dotted lines and text below them completely. Keep the helices themselves as qualitative low vs high pitch comparison with no measurement markers. Keep all top four cards, correct pitch formula on right, beam-width inset and footer intact. Do not add any new arrows or numerical examples. Existing brackets span multiple revolutions and are incorrect. Educational diagram, precise-object-edit.
```

## Imagegen prompt

```text
Traditional Chinese educational radiology concept diagram landscape16:9, flat clean white navyteal, bigreadabletext. Title「CT Pitch：一圈前進多少？」. Exactly fourcards 「Pitch 用於螺旋掃描。」 「Pitch＝每圈床台前進距離 ÷ 總準直寬度。」 「其他條件固定時，較高 pitch 覆蓋較快。」 「劑量與影像品質仍受自動曝光等設定影響。」. Visual two helicalpaths around same horizontalcylinder lowpitch tightturns highpitch widelyspaced. Onefullturn axialdistance marked, separatebeamwidthbracket. Clearfractionformula. No numericpitch.. Footer「教學概念圖｜待醫師覆核」. No extra claims or slogans.
```

## 圖像讀回 QA

已視覺讀回標題、圖文對應、警語及待覆核頁腳；圖像為示意，不視為醫師核准。

## 校正紀錄摘要

移除跨多圈的不正確單圈距離括號；螺旋僅定性比較，定義仍以公式為準。
