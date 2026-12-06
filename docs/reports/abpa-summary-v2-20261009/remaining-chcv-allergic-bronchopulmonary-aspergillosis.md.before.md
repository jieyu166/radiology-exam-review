---
publish: false
subspecialty: [CH]
source_concept: allergic-bronchopulmonary-aspergillosis
source_concepts: ["allergic-bronchopulmonary-aspergillosis"]
source_sha256: 4209f059e0c0f12508e1e1420114b81ea0be635a60ba2744c8febf35aec7fff1
status: image-generated-needs-physician-review
---

# ABPA：支氣管擴張與黏液栓

![[summary-graphics/images/remaining-chcv-allergic-bronchopulmonary-aspergillosis-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/allergic-bronchopulmonary-aspergillosis]]

## 範圍與圖中文字

- 常見中央支氣管擴張，但可延伸周邊；未见擴張不能排除 ABPA。[^1]
- Finger-in-glove 為分枝狀黏液嵌塞。[^1]
- 高衰減黏液可較骨骼肌密，需整合過敏免疫與臨床證據。[^1]

## 來源查核

[^1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC10991853/ （2024 ISHAM 指引）；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2018/2018-419]]

## 圖像讀回 QA

逐欄讀回，近端氣道與黏液示意、高衰減灰階關係可辨；灰階圖明標示意。特別避免原概念將周邊病變絕對排除之過度表述；請醫師同時覆核原筆記。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
繁體中文放射科概念圖，白底青綠深藍，橫式大字。標題「ABPA：支氣管擴張＋黏液栓」，副標「過敏性支氣管肺麴菌病」。三欄簡潔示意，非真實影像。第一欄「中央性支氣管擴張」：肺輪廓中近肺門的支氣管管腔較粗、部分囊狀擴張，以青綠突出近端氣道。文字「常見近端優勢；也可延伸周邊」。第二欄「Finger-in-glove」：一個平面分枝狀黏液栓插圖，琥珀色填在分支支氣管腔內，不畫真手套；文字「黏液嵌塞呈分枝狀」。第三欄「高衰減黏液 HAM」：獨立灰階方框，亮灰色分枝黏液與稍暗灰色肌肉樣本並排，以箭頭標示「黏液比骨骼肌更密」；明確小字「灰階比較示意」。下方重點「氣喘／囊狀纖維化背景＋過敏免疫證據」「未見支氣管擴張，仍不能排除 ABPA」。底部「影像須结合臨床及檢驗｜概念示意・內容待醫師覆核」。不得宣稱周邊支氣管絕不累及、不得稱中央性擴張必然確診，不加藥物或數字。
```
