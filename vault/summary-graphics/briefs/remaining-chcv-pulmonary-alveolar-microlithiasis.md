---
publish: false
subspecialty:
  - CH
source_concept: pulmonary-alveolar-microlithiasis
source_concepts:
  - pulmonary-alveolar-microlithiasis
source_sha256: 5d5b5424330a69f438fe974b4b99447a3e608152ce457288a7cb06416a5b4215
status: image-generated-needs-physician-review
---

# 肺泡微石症 PAM

![[summary-graphics/images/remaining-chcv-pulmonary-alveolar-microlithiasis-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/pulmonary-alveolar-microlithiasis]]

## 範圍與圖中文字

- 雙側細砂樣鈣化微結節，常有中下肺優勢。[^1]
- SLC34A2 相關微石沉積；影像與症狀可不成比例。[^1]
- CT 可見鈣化微結節、間隔增厚與胸膜下小囊腫。[^1]

## 來源查核

[^1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC9488654/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2018/2018-415]]

## 圖像讀回 QA

已讀回左右肺中下區細點較密、肺泡同心圓微石及三卡。微石圖只表達概念，不代表真實比例；未將胸膜透亮線錯寫為鈣化。仍待醫師覆核。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
製作繁體中文放射科概念圖，白底深藍青綠，大字少字。標題「肺泡微石症 PAM」，副標「細砂樣鈣化微結節」。左側較大雙肺正面示意：以大量微小深藍點表示鈣化微石，雙側瀰漫，中下肺更密集，點非常細小，不畫成大腫塊。標「Sandstorm appearance」「中下肺較明顯」。中央小放大圖是幾個簡化肺泡腔內同心圓微石，標「肺泡內微石」「SLC34A2 相關」。右側三張文字卡：「影像與症狀可不成比例」「CT 可見鈣化微結節與間隔增厚」「胸膜下可見小囊腫；對應透亮線」。底部「細砂樣鈣化＋基底優勢：想到 PAM」，並加「影像分布可變異，仍須臨床確認」。頁腳「概念示意｜內容待醫師覆核」。全部為平面示意，禁止假造CT，禁止把胸膜本身畫成黑色鈣化線。不要列年齡、治療或機率。
```
