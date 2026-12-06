---
publish: false
subspecialty:
  - CH
source_concept: crazy-paving
source_concepts:
  - crazy-paving
source_sha256: 2e63c0e01bd493e39451de665373b33c5af888004f114ba5b1bf0c20dfbb57fc
status: image-generated-needs-physician-review
---

# Crazy-paving：毛玻璃與網狀線影

![[summary-graphics/images/remaining-chcv-crazy-paving-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/crazy-paving]]

## 範圍與圖中文字

- GGO 疊加小葉間隔增厚與小葉內線影。[^1]
- 非特異性；急性需考慮水腫、ARDS、出血、感染，亦可見於 PAP、OP、NSIP 等。[^1]

## 來源查核

[^1]: https://pubs.rsna.org/doi/10.1148/rg.236035101；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2022/2022-267]]

## 圖像讀回 QA

已核對三圖疊加關係、非特異性提示及 DDx，抽象圖樣明標非真實 CT。未作病因排名。待醫師覆核。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
繁體中文放射科概念圖，白底青綠深藍，橫式大字。標題「Crazy-paving：毛玻璃＋網狀線影」。中央上排3個方形平面圖並列，第一個淡灰底「毛玻璃 GGO」，第二個白底多邊形網線加細線「小葉間隔增厚＋小葉內線影」，中間加號；第三個兩者疊加淡灰底多邊形線網「Crazy-paving」，中間等號。明標「圖樣示意，非真實 CT」。下半兩組常見鑑別簡短文字：「急性情境：水腫、ARDS、肺泡出血、感染（如 PJP）」「其他情境：PAP、機化性肺炎、NSIP、脂質性肺炎」。底部大字「非特異性影像圖樣；不是 PAP 專屬」，下一行「分布＋病程＋臨床，才可縮小 DDx」。頁腳「概念示意｜內容待醫師覆核」。不要病因排名或機率，不寫所有疾病互斥。
```
