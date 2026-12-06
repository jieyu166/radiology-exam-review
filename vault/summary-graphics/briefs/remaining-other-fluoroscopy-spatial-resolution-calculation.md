---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - Physics
source_concept: fluoroscopy-spatial-resolution-calculation
source_sha256: 5a888ef210c08e7e91a52a95c720a7eb0e8a781d4eefcc07208e755782266140
date: 2026-09-09
---

# Pixel 與 Nyquist：別忘了除以 2

![[summary-graphics/images/remaining-other-fluoroscopy-spatial-resolution-calculation-v1.png]]

來源概念：[[concepts/fluoroscopy-spatial-resolution-calculation]]

> [!warning] 待醫師覆核
> AI 生成教學示意，非真實病例；本輪圖稿供本機審核。

## 圖中文字

- Pixel 大小＝FOV ÷ 該方向矩陣數。[^1]
- Nyquist 頻率＝1 ÷（2 × pixel 大小）。[^1]
- FOV 與 pixel 單位需一致。[^1]
- 這是取樣上限，並非保證實際解析度。[^1]

## 查核來源

[^1]: 本輪公開網頁摘要／段落查核（2026-09-09），未宣稱付費全文已閱讀。[來源 1](https://www-pub.iaea.org/mtcd/publications/pdf/pub1564webnew-74666420.pdf)

## 醫師覆核提醒

不把兩像素保證分辨真實linepair，實際受MTF焦點等限制。

## 相關題目

- [[questions/2020/2020-415]]

## 本次生成／校正提示詞

```text
Edit this educational figure. Card 3 remove cube, equal sign and pixel square completely. Replace with only two typography lines: FOV：mm and pixel 大小：mm with a simple ruler icon, so unit consistency does not imply quantities equal. Bottom strip replace with exactly eight equal squares strictly alternating white gray white gray white gray white gray. Bracket exactly two adjacent squares one white plus one gray, labelled 一組 line pair. Card4 remove misleading ascending bar chart replace it with text 取樣上限 ≠ 實際解析度. Keep formulas cards 1/2 and all headings/footer verbatim.
```

## Imagegen prompt

```text
Traditional Chinese educational radiology concept diagram landscape16:9, flat clean white navyteal, bigreadabletext. Title「Pixel 與 Nyquist：別忘了除以 2」. Exactly fourcards 「Pixel 大小＝FOV ÷ 該方向矩陣數。」 「Nyquist 頻率＝1 ÷（2 × pixel 大小）。」 「FOV 與 pixel 單位需一致。」 「這是取樣上限，並非保證實際解析度。」. Visual one row of evenlyspaced squarepixels alternatingwhitegray pairbracket 一組linepair概念; formula pixel p and 1/(2p), frequencyunit lp/mm onlywhenpmm. No computedexample.. Footer「教學概念圖｜待醫師覆核」. No extra claims or slogans.
```

## 圖像讀回 QA

已視覺讀回標題、圖文對應、警語及待覆核頁腳；圖像為示意，不視為醫師核准。

## 校正紀錄摘要

移除 FOV 等於 pixel 的誤導圖，條紋修成交替白灰，取樣上限與實際解析度分開。
