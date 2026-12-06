---
publish: false
subspecialty:
  - CH
source_concept: mounier-kuhn-syndrome
source_concepts:
  - mounier-kuhn-syndrome
source_sha256: e89465bb563c97d9da84662373f70a8ca86fc954e0c5c86163fc50ec648b1a25
status: image-generated-needs-physician-review
---

# Mounier–Kuhn syndrome：氣管支氣管巨大症

![[summary-graphics/images/remaining-chcv-mounier-kuhn-syndrome-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/mounier-kuhn-syndrome]]

## 範圍與圖中文字

- 中央氣管與主支氣管擴張，可合併氣管憩室。[^1]
- 可伴支氣管擴張與反覆感染。[^1]
- 呼氣時可伴氣道塌陷，需動態影像評估。[^1]

## 來源查核

[^1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC12087173/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目



## 圖像讀回 QA

已讀回兩欄：中央氣道口徑差異、囊袋外凸及文字一致，無固定診斷數字。兩個氣道樹僅示意，不按解剖比例；未把靜態圖當作動態塌陷證據。仍待醫師覆核。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
繪製繁體中文放射教學圖，白底，深藍與青綠，大字，橫式。標題「Mounier–Kuhn syndrome」，副標「氣管支氣管巨大症」。中央用清楚非寫實示意畫兩個獨立氣道樹對照：左小框「一般氣道示意」，右大框「氣管與主支氣管明顯擴張」，右圖氣管和左右主支氣管較左圖粗大，管壁可見小囊袋狀外凸，細線標註「氣管憩室」。不要用真實CT、不畫不必要器官。下方三張文字圖卡：「擴張：中央氣道明顯變寬」「憩室：管壁可見囊袋外凸」「併存：支氣管擴張、反覆感染」。右下另小提示「呼氣時可合併氣道塌陷；需動態影像評估」。底部「不要只靠單一管徑門檻｜結合形態與臨床」，頁腳「概念示意｜內容待醫師覆核」。圖與文字不得把憩室畫成腫瘤或額外支氣管，不寫數值門檻、機率或治療。
```
