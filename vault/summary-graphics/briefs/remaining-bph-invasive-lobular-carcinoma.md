---
publish: false
source_concept: invasive-lobular-carcinoma
source_sha256: 0ad5be0f9075dbeddd1cb115f7a26e5ec6f65a024b84e8c2c8052718b7b7cb00
status: image-generated-needs-physician-review
---

# ILC：浸潤性小葉癌

![[summary-graphics/images/remaining-bph-invasive-lobular-carcinoma-v1.png]]

> [!warning] 待醫師覆核
> AI 概念示意，非真實病例影像。本輪僅建立本機審核稿。

來源概念：[[concepts/invasive-lobular-carcinoma]]

相關題目：[[2016-277]]、[[2021-008]]

## 圖中文字與來源

- 單列浸潤生長，影像可為毛刺腫塊、架構扭曲或不對稱。[^1]
- 乳攝可能不明顯且低估範圍，不能因無鈣化排除。[^1]

[^1]: 原概念筆記既有引用；本輪於 2026-09-09 再核對 [ILC：浸潤性小葉癌 相關來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC10000992/)。來源支持核心示意，未追加原文以外數字。

## 視覺 QA

視覺檢查單列紫色細胞在腺體間、文字與結構示意完整，未照原文無纖維反應絕對句。待醫師覆核。

## 完整 imagegen prompt

```text
Create white opaque 16:9 Traditional Chinese radiology summary navy teal. Title 'ILC：浸潤性小葉癌'. Left simplified microscopic diagram shows small purple tumor cells in single rows weaving BETWEEN normal tan glands, labelled '單列浸潤（概念示意）'. Center schematic breast tissue lines subtly converging/tethering labelled '毛刺腫塊／架構扭曲／不對稱'. Right cards '乳攝可能不明顯', '鈣化不是必要特徵', '影像可能低估範圍'. Bottom caution '結合臨床、US 與必要的範圍評估；無鈣化不能排除'. Footer '概念示意｜待醫師覆核'. No real histology, no percentages, no treatment, no claim no fibrous reaction.
```

## 醫師覆核

- [ ] 文字及醫學內容
- [ ] 解剖與影像示意
- [ ] 是否需要此概念圖
