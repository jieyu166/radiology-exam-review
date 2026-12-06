---
publish: false
subspecialty:
  - CV
  - IR
source_concept: may-thurner
source_concepts:
  - may-thurner
source_sha256: a00f6bb6a83a0cc884d3ff45956e69561c2312615aac2d33277ae1ed9b5c5b6c
status: image-generated-needs-physician-review
---

# May–Thurner：右動脈壓左靜脈

![[summary-graphics/images/remaining-chcv-may-thurner-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/may-thurner]]

## 範圍與圖中文字

- 右髂總動脈自前方壓迫左髂總靜脈，後方為 L5。[^1]
- 須整合左下肢症狀、血栓、側枝；單純壓迫形態不等於症候群。[^1]

## 來源查核

[^1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC8569277/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2016/2016-099]]
- [[questions/2018/2018-149]]

## 圖像讀回 QA

已核對前後與動靜脈左右名稱，靜脈被夾於動脈和椎體之間。無閾值或治療建議。待醫師覆核。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
製作繁體中文醫學概念圖白底深藍青綠，標題「May–Thurner：右動脈壓左靜脈」。中心單一局部側面剖面示意，上方為「前」，下方為「後」。由前到後三層依序：紅色圓形右髂總動脈、扁平藍色左髂總靜脈、米色 L5 椎體。務必明確標「右髂總動脈」「左髂總靜脈受壓」「L5 椎體」，箭頭僅由動脈向後方靜脈施壓，不畫血流逆向。右側三卡「症狀：左下肢腫脹或 DVT」「影像：靜脈變扁、血栓、側枝」「判讀：壓迫形態需結合症狀」。底部「單純影像壓迫，不等於症候群」，頁腳「局部解剖示意｜內容待醫師覆核」。不畫完整骨盆複雜血管，不給壓迫百分比或治療規範。
```
