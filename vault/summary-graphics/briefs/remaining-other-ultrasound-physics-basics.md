---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - US
  - Physics
source_concept: ultrasound-physics-basics
source_sha256: 81dccef6afd080c196489321e3efdf01287b2e9d7dc05228e16296e9f895c6de
date: 2026-09-09
---

# 超音波調整：頻率、焦點、增益

![[summary-graphics/images/remaining-other-ultrasound-physics-basics-v1.png]]

來源概念：[[concepts/ultrasound-physics-basics]]

> [!warning] 待醫師覆核
> AI 生成教學示意，非真實病例；本輪圖稿供本機審核。

## 圖中文字

- 頻率：在解析度與穿透深度之間取捨。[^1]
- 焦點：調到目標深度附近。[^1]
- TGC：依深度補償回音衰減。[^1]
- 增益放大接收訊號，不等於提高發射功率。[^1]

## 查核來源

[^1]: 本輪公開網頁摘要／段落查核（2026-09-09），未宣稱付費全文已閱讀。[來源 1](https://pubmed.ncbi.nlm.nih.gov/12853678/)

## 醫師覆核提醒

不採用1–20MHz為所有設備上限；不把增益調最大當作改善影像的通則。

## 相關題目

- [[questions/2017/2017-214]]
- [[questions/2018/2018-273]]
- [[questions/2018/2018-274]]
- [[questions/2018/2018-275]]
- [[questions/2018/2018-339]]
- [[questions/2019/2019-252]]
- [[questions/2019/2019-253]]
- [[questions/2019/2019-254]]
- [[questions/2019/2019-510]]
- [[questions/2020/2020-269]]
- [[questions/2020/2020-270]]
- [[questions/2020/2020-271]]
- [[questions/2021/2021-103]]

## Imagegen prompt

```text
Traditional Chinese teaching concept diagram landscape16:9 white navy teal readable sparse. Title「超音波調整：頻率、焦點、增益」. Cards exactly 「頻率：在解析度與穿透深度之間取捨。」 「焦點：調到目標深度附近。」 「TGC：依深度補償回音衰減。」 「增益放大接收訊號，不等於提高發射功率。」. Visual four clear knobs with corresponding abstractdiagrams frequencywave, focusedbeam at target, TGCsliderdepth, receivingamplifier. No syntheticpatientscan, no exactnumericsettings. Footer「教學概念圖｜待醫師覆核」. No unsupported additions.
```

## 圖像讀回 QA

已視覺讀回標題、圖文對應、警語及待覆核頁腳；圖像為示意，不視為醫師核准。
