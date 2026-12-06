---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - Physics
  - CT
source_concept: ct-image-quality-parameters
source_sha256: ad03f65187099db805a79191f3abca4e472d5a0b246206e72b0dd7b102f3c06e
date: 2026-09-09
---

# CT 影像品質：細節與雜訊的取捨

![[summary-graphics/images/remaining-other-ct-image-quality-parameters-v1.png]]

來源概念：[[concepts/ct-image-quality-parameters]]

> [!warning] 待醫師覆核
> AI 生成教學示意，非真實病例；本輪圖稿供本機審核。

## 圖中文字

- 厚切片通常較少雜訊，但部分容積效應增加。[^1]
- 薄切片有利小結構，雜訊可能增加。[^1]
- 銳利重建核心強調邊緣，也可能增加雜訊。[^1]
- 低對比病灶仍須足夠訊雜比。[^1]

## 查核來源

[^1]: 本輪公開網頁摘要／段落查核（2026-09-09），未宣稱付費全文已閱讀。[來源 1](https://doi.org/10.2214/ajr.12.9768)；[來源 2](https://www-pub.iaea.org/mtcd/publications/pdf/pub1564webnew-74666420.pdf)

## 醫師覆核提醒

依重建方式而變；不把增加厚度稱唯一改善方法。

## 相關題目

- [[questions/2018/2018-113]]

## Imagegen prompt

```text
Traditional Chinese educational radiology concept diagram landscape16:9, flat clean white navyteal, bigreadabletext. Title「CT 影像品質：細節與雜訊的取捨」. Exactly fourcards 「厚切片通常較少雜訊，但部分容積效應增加。」 「薄切片有利小結構，雜訊可能增加。」 「銳利重建核心強調邊緣，也可能增加雜訊。」 「低對比病灶仍須足夠訊雜比。」. Visual same small sphere sampled thinlayers vs thicklayers, thicklayerpartialvolume blends spheregray; two abstract edgepatterns smooth vs sharpnoise, no fake patientscan. Labels薄切片厚切片.. Footer「教學概念圖｜待醫師覆核」. No extra claims or slogans.
```

## 圖像讀回 QA

已視覺讀回標題、圖文對應、警語及待覆核頁腳；圖像為示意，不視為醫師核准。
