---
publish: false
subspecialty:
  - CH
source_concept: tracheal-tumors
source_concepts:
  - tracheal-tumors
source_sha256: 49b94f93c8fccf81eb531119b1dfb1db33638df04d4b9a180ae628c0cea1ee41
status: image-generated-needs-physician-review
---

# 氣管腫瘤：SCC 與 ACC

![[summary-graphics/images/remaining-chcv-tracheal-tumors-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/tracheal-tumors]]

## 範圍與圖中文字

- SCC 與 ACC 為常見原發惡性氣管腫瘤。[^1]
- SCC 可呈不規則腔內病灶，ACC 注意較長黏膜下延伸。[^1]
- 評估縱向範圍、壁外侵犯與氣道狹窄；形態不取代病理。[^1]

## 來源查核

[^1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC7115773/ ；https://pubs.rsna.org/doi/10.1148/rg.230045；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2021/2021-025]]

## 圖像讀回 QA

已逐張視覺讀回，核心關係、病灶型態與限制清楚，待醫師覆核。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
繁體中文放射圖白底深藍青綠，標題「氣管腫瘤：SCC 與 ACC」。左右兩欄，各是一條直立中空氣管簡圖，左「Squamous cell carcinoma」管壁上有不規則突出腔內結節，字「可呈不規則腔內病灶」「評估壁外侵犯」。右「Adenoid cystic carcinoma」管壁縱向較長一段增厚，腔內隆起不大，字「注意黏膜下縱向延伸」「勿低估範圍」。下方三檢查卡「狹窄程度」「縱向侵犯」「壁外與鄰近結構」。底部「良惡性與組織型仍需病理：形態不是定論」。不寫多發必良性、平滑必良性、不畫假CT。頁腳「概念示意，非真實病例影像｜內容待醫師覆核」。
```
