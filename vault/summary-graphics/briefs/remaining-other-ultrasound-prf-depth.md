---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - US
  - Physics
source_concept: ultrasound-prf-depth
source_sha256: 990d5aadfe0fcb0bc11f298c9804ff7223d6ad9b1c208d5ec2135991efbf7b92
date: 2026-09-09
---

# PRF 與深度：等回音回來

![[summary-graphics/images/remaining-other-ultrasound-prf-depth-v1.png]]

來源概念：[[concepts/ultrasound-prf-depth]]

> [!warning] 待醫師覆核
> AI 生成教學示意，非真實病例；本輪圖稿供本機審核。

## 圖中文字

- 脈衝發出後，需要等待回音返回。[^1]
- 成像越深，來回時間越長。[^1]
- 可用的最大 PRF 越低。[^1]
- 頻率、脈衝重複頻率是不同概念。[^1]

## 查核來源

[^1]: 本輪公開網頁摘要／段落查核（2026-09-09），未宣稱付費全文已閱讀。[來源 1](https://assets.cambridge.org/97811076/59155/excerpt/9781107659155_excerpt.pdf)

## 醫師覆核提醒

原筆記PRF=c/(2R)實際是避免範圍模糊的理想上限；圖不用等式把所有模式PRF綁死。

## 相關題目

- [[questions/2016/2016-016]]

## Imagegen prompt

```text
Traditional Chinese scientific-educational radiology concept diagram, landscape16:9 white/navy/teal, sparse large text and clean diagrams. Title「PRF 與深度：等回音回來」. Four exact text cards 「脈衝發出後，需要等待回音返回。」 「成像越深，來回時間越長。」 「可用的最大 PRF 越低。」 「頻率、脈衝重複頻率是不同概念。」 Visual: two simple timelines shallow pulses close spaced and deep pulses spaced wider, each with outgoing and returning echo arrows, label 淺部：等待較短 深部：等待較長. No numeric formula. Footer exact「教學概念圖｜待醫師覆核」. No additional numerical values, no added unsupported facts, no decorative slogans.
```

## 圖像讀回 QA

已視覺讀回標題、圖文對應、警語及待覆核頁腳；圖像為示意，不視為醫師核准。
