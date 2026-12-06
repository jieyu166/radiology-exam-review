---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - US
  - Physics
source_concept: ultrasound-attenuation
source_sha256: 8f68f02f0be804e89b2e9555fa3c431bdefca3c88a8d3556a787dec6f24270b3
date: 2026-09-09
---

# 超音波衰減：頻率與穿透

![[summary-graphics/images/remaining-other-ultrasound-attenuation-v1.png]]

來源概念：[[concepts/ultrasound-attenuation]]

> [!warning] 待醫師覆核
> AI 生成教學示意，非真實病例；本輪圖稿供本機審核。

## 圖中文字

- 聲波在組織中傳遞，振幅隨深度降低。[^1]
- 高頻通常衰減較快、穿透較淺。[^1]
- 低頻通常穿透較深。[^1]
- 選頻率需兼顧解析度與目標深度。[^1]

## 查核來源

[^1]: 本輪公開網頁摘要／段落查核（2026-09-09），未宣稱付費全文已閱讀。[來源 1](https://physicstoday.aip.org/quick-study/seeing-is-believing-sonographic-artifacts)

## 醫師覆核提醒

圖只呈同介質下頻率取捨，不把聲速畫成隨頻率變快。

## 相關題目

- [[questions/2016/2016-015]]
- [[questions/2017/2017-172]]

## Imagegen prompt

```text
Traditional Chinese scientific-educational radiology concept diagram, landscape16:9 white/navy/teal, sparse large text and clean diagrams. Title「超音波衰減：頻率與穿透」. Four exact text cards 「聲波在組織中傳遞，振幅隨深度降低。」 「高頻通常衰減較快、穿透較淺。」 「低頻通常穿透較深。」 「選頻率需兼顧解析度與目標深度。」 Visual: two matched vertical tissue-depth diagrams transducer top, short wavelengths highfrequency fading at shallow depth, long wavelength lowfrequency reaches deeper. Same physical tissue depth scale. Label 高頻 低頻 淺 深. No fabricated exactfrequency values. Footer exact「教學概念圖｜待醫師覆核」. No additional numerical values, no added unsupported facts, no decorative slogans.
```

## 圖像讀回 QA

已視覺讀回標題、圖文對應、警語及待覆核頁腳；圖像為示意，不視為醫師核准。
