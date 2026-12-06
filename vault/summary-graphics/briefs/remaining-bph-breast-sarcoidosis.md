---
publish: false
source_concept: breast-sarcoidosis
source_sha256: b0e66179861b202c81893a2e50db16eaabbbf4bbb49354cb4b1c3c2137009552
status: image-generated-needs-physician-review
---

# 乳房 Sarcoidosis：類肉瘤病

![[summary-graphics/images/remaining-bph-breast-sarcoidosis-v1.png]]

> [!warning] 待醫師覆核
> AI 概念示意，非真實病例影像。本輪僅建立本機審核稿。

來源概念：[[concepts/breast-sarcoidosis]]

相關題目：[[2021-012]]

## 圖中文字與來源

- 腋下／乳內淋巴結可腫大，乳房腫塊可酷似乳癌。[^1]
- 須尋找全身證據，病理非乾酪化肉芽腫尚須排除感染等病因。[^1]
- 已知sarcoidosis不能排除合併乳癌，可疑病灶需組織對照。[^1]

[^1]: 原概念筆記既有引用；本輪於 2026-09-09 再核對 [乳房 Sarcoidosis：類肉瘤病 相關來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC5825314/)。來源支持核心示意，未追加原文以外數字。

## 視覺 QA

已視覺檢查乳房病灶及腋下節點標示、文字完整，右側身體圖僅示意多系統證據；附小乳攝圖示為繪圖非病例。待醫師覆核。

## 完整 imagegen prompt

```text
Create clean opaque white 16:9 Traditional Chinese radiology summary navy/teal. Title '乳房 Sarcoidosis：類肉瘤病'. Central simple breast-and-axilla outline, show several enlarged axillary nodes as teal ovals and one irregular breast mass as purple silhouette; labels '腋下／乳內淋巴結可腫大' and '乳房腫塊可酷似乳癌'. Right small schematic chest icon with nodes labelled '尋找全身性證據'. Bottom three cards exact '影像非特異', '病理：非乾酪化肉芽腫', '須排除感染等其他肉芽腫病因'. Bottom caution '已知 sarcoidosis 仍不能排除合併乳癌；可疑病灶需組織對照'. Footer '概念示意｜待醫師覆核'. No prevalence, no histology image, no fixed stage association, no treatment.
```

## 醫師覆核

- [ ] 文字及醫學內容
- [ ] 解剖與影像示意
- [ ] 是否需要此概念圖
