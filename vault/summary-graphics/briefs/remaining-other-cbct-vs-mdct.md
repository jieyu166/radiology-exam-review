---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - Physics
source_concept: cbct-vs-mdct
source_sha256: 796dd7f886d12bf60f276eeb252174319867a673359a0110b4e78387b18426b3
date: 2026-09-09
---

# CBCT 與 MDCT：幾何與用途

![[summary-graphics/images/remaining-other-cbct-vs-mdct-v1.png]]

來源概念：[[concepts/cbct-vs-mdct]]

> [!warning] 待醫師覆核
> AI 生成教學示意，非真實病例；本輪圖稿供本機審核。

## 圖中文字

- CBCT：錐狀束與平板偵測器。[^1]
- MDCT：多排偵測器，常用快速斷層掃描。[^1]
- CBCT 適合許多高對比骨性結構。[^1]
- 劑量與解析度須比較實際設備及 protocol。[^1]

## 查核來源

[^1]: 本輪公開網頁摘要／段落查核（2026-09-09），未宣稱付費全文已閱讀。[來源 1](https://www-pub.iaea.org/mtcd/publications/pdf/pub1564webnew-74666420.pdf)

## 醫師覆核提醒

不沿用CBCT一定較低劑量/高空間解析度；現代MDCT亦有錐角，圖僅簡化典型幾何。

## 相關題目

- [[questions/2019/2019-344]]

## Imagegen prompt

```text
Traditional Chinese educational radiology concept diagram landscape16:9, flat clean white navyteal, bigreadabletext. Title「CBCT 與 MDCT：幾何與用途」. Exactly fourcards 「CBCT：錐狀束與平板偵測器。」 「MDCT：多排偵測器，常用快速斷層掃描。」 「CBCT 適合許多高對比骨性結構。」 「劑量與解析度須比較實際設備及 protocol。」. Visual left pointsource conicalbeam to rectangularflatpanel, right pointsource narrower zcoverage beam to curved multirowdetector. Small boneiconleft. Label 典型幾何示意. No numericalclaims.. Footer「教學概念圖｜待醫師覆核」. No extra claims or slogans.
```

## 圖像讀回 QA

已視覺讀回標題、圖文對應、警語及待覆核頁腳；圖像為示意，不視為醫師核准。
