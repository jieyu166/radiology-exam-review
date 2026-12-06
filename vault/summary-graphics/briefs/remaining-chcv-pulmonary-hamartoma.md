---
publish: false
subspecialty:
  - CH
source_concept: pulmonary-hamartoma
source_sha256: 61196c4397957f1995c4e4bc13e95574b610b65edc75b2b1b4f6090972bd3b6a
status: image-generated-needs-physician-review
---

# Pulmonary hamartoma｜肺錯構瘤

![[summary-graphics/images/remaining-chcv-pulmonary-hamartoma-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/pulmonary-hamartoma]]

## 範圍與判定

單一疾病核心影像線索，適合精簡概念圖。

## 圖中文字

- 邊界清楚的肺結節[^1]
- 巨觀脂肪：重要 CT 線索[^1]
- Popcorn 鈣化：特徵性線索[^1]
- 少數位於支氣管內，可造成阻塞[^1]
- 脂肪與典型鈣化不一定同時出現；缺乏典型徵象時仍須鑑別[^1]

## 來源查核

[^1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC9797746/；2026-09-09 公開文章索引摘要查核，並交叉閱讀既有概念筆記來源。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2017/2017-151]]
- [[questions/2017/2017-153]]

## 圖像讀回 QA

文字清楚、脂肪與 popcorn 鈣化標註對應，支氣管內型分開示意；保留非典型病例須鑑別的限制。

## 生成方式

內建 imagegen，每張獨立生成；白底、深藍標題、青綠重點；示意解剖搭配上述文字，頁尾標示「概念示意圖｜內容待醫師覆核」。

## 精確生成 prompt

```text
Use case scientific-educational. Landscape clean medical infographic, white background navy heading teal accents, precise Traditional Chinese. Title 'Pulmonary hamartoma｜肺錯構瘤'. Main schematic shows peripheral well-circumscribed slightly lobulated pulmonary nodule, enlarged cutaway nodule with yellow fat islands and coarse popcorn shaped calcification. Clearly illustrated conceptual anatomy, not realistic CT or patient image. Three prominent labels exact: '邊界清楚的肺結節' ; '巨觀脂肪：重要 CT 線索' ; 'Popcorn 鈣化：特徵性線索'. Small lower side panel with small endobronchial nodule exact: '少數位於支氣管內，可造成阻塞'. Bottom note exact '脂肪與典型鈣化不一定同時出現；缺乏典型徵象時仍須鑑別'. Footer '概念示意圖｜內容待醫師覆核'. No extra percentages, no HU ranges, no diagnostic certainty or treatment. Clear large typography, generous spacing, uncluttered useful educational schematic.
```
