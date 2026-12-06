---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - US
  - GU
source_concept: renal-ultrasound-normal-anatomy
source_sha256: f62107d26fecdf469369cd7c324fc036ed2ff16da9204799bb405f72f254ce40
date: 2026-09-09
---

# 正常成人腎臟：回音由外到內

![[summary-graphics/images/remaining-other-renal-ultrasound-normal-anatomy-v1.png]]

來源概念：[[concepts/renal-ultrasound-normal-anatomy]]

> [!warning] 待醫師覆核
> AI 生成教學示意，非真實病例；本輪圖稿供本機審核。

## 圖中文字

- 腎皮質位於外層。[^1]
- 髓質錐體通常比皮質暗。[^1]
- 中央腎竇脂肪呈高回音。[^1]
- 回音與皮髓分界須連同設定判讀。[^1]

## 查核來源

[^1]: 本輪公開網頁摘要／段落查核（2026-09-09），未宣稱付費全文已閱讀。[來源 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC4808817/)；[來源 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC3913230/)

## 醫師覆核提醒

不把看不到錐體直接當病理，未填入固定正常尺寸或誤將集尿系統畫成正常積水。

## 相關題目

- [[questions/2020/2020-420]]

## 本次生成／校正提示詞

```text
Edit target infographic. Preserve ALL anatomy, layout, title, labels and footer unchanged. ONLY replace the entire third right-hand card sentence with exact English text: "Renal sinus fat is echogenic." Remove all existing Chinese words in card 3; no Chinese replacement because previous 腎竇 typo persisted. Same large legible dark teal font. All other cards remain Traditional Chinese verbatim. Footer 教學概念圖｜待醫師覆核 remains. Scientific-educational precise text correction.
```

## Imagegen prompt

```text
Traditional Chinese radiology educational concept diagram16:9 white/navy/teal large readable type. Title「正常成人腎臟：回音由外到內」. Exact text cards 「腎皮質位於外層。」 「髓質錐體通常比皮質暗。」 「中央腎竇脂肪呈高回音。」 「回音與皮髓分界須連同設定判讀。」. Visual: large flat longitudinal kidneybean grayscale diagram cortexmediumgray outerrim, medullarypyramids dark triangles BASEoutward TIPinward, brightwhitesinuscenter. Leaderarrows accuratelylabel cortex/pyramid/sinus. No enlarged fluidpelvis.. Footer「教學概念圖｜待醫師覆核」. No additional clinical claims.
```

## 圖像讀回 QA

已視覺讀回標題、圖文對應、警語及待覆核頁腳；圖像為示意，不視為醫師核准。

## 校正紀錄摘要

腎竇中文字多次生成錯誤，第三卡改成 Renal sinus fat is echogenic.，保留皮質與髓質比較。
