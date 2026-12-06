---
publish: false
subspecialty:
  - CH
source_concept: secondary-pulmonary-lobule
source_concepts:
  - secondary-pulmonary-lobule
  - perilymphatic-nodules-lung
source_sha256: d08077c34a6b5abda7f2f0c11f5ff4a33c34bd2f8098b38ce82b094ac562bf28
status: image-generated-needs-physician-review
---

# 次級肺小葉與微結節分布

![[summary-graphics/images/remaining-chcv-secondary-pulmonary-lobule-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/secondary-pulmonary-lobule]]、[[concepts/perilymphatic-nodules-lung]]

## 範圍與圖中文字

- 中央細支氣管與肺動脈；周邊間隔含肺靜脈及淋巴管。[^1]
- 小葉中心結節避開胸膜，淋巴周圍沿間隔胸膜及支氣管血管束，隨機分布亦可接觸胸膜。[^1]
- 常見鑑別依分布並結合臨床。[^1]

## 來源查核

[^1]: https://doi.org/10.1016/j.crad.2020.12.025 ；https://pubs.rsna.org/doi/full/10.1148/radiol.232558；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2018/2018-235]]

## 圖像讀回 QA

已逐張視覺讀回：主要型態與限制清楚，未裁切；非真實病例影像，待醫師覆核。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
繁體中文放射教學圖白底深藍青綠，標題「次級肺小葉：微結節看分布」。上方簡明文字定位卡「中央：細支氣管＋肺動脈」「周邊間隔：肺靜脈＋淋巴管」。下方三張純平面幾何小葉示意，每張同樣六邊形外框代表間隔，上方粗線代表胸膜。左「小葉中心」只在中央畫小結節，遠離所有邊界，字「避開胸膜／間隔」「常見小氣道感染或發炎」。中「淋巴周圍」結節沿外框與中央支氣管血管束示意線成串，字「沿胸膜、間隔與束周圍」「Sarcoidosis、塵肺、癌性淋巴管炎」。右「隨機」小結節隨機散佈中央與邊界但不成串，字「無固定解剖偏好」「粟粒感染、血行性轉移」。底部提醒「隨機型也可貼胸膜：不能只憑貼胸膜結節分類」。不用真實CT、細支氣管不放到邊緣。頁腳「概念示意，非真實病例影像｜內容待醫師覆核」。
```
