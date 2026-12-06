---
publish: false
subspecialty:
  - CH
source_concept: interlobular-septal-thickening
source_concepts:
  - interlobular-septal-thickening
source_sha256: f0fa65a4b7105039d302b1fa776713db11e78b129c20880e07f5f59589fc5bdb
status: image-generated-needs-physician-review
---

# 小葉間隔增厚：三型比較

![[summary-graphics/images/remaining-chcv-interlobular-septal-thickening-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/interlobular-septal-thickening]]

## 範圍與圖中文字

- 平滑型常見水腫，亦有其他病因。[^1]
- 結節串珠型常見癌性淋巴管炎、sarcoidosis 或塵肺。[^1]
- 不規則增厚合併結構扭曲提示纖維化；各型並非互斥確診。[^1]

## 來源查核

[^1]: https://doi.org/10.3390/tomography10040045 ；https://pubs.rsna.org/doi/full/10.1148/radiol.232558；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2016/2016-112]]

## 圖像讀回 QA

已逐張視覺讀回：主要型態與限制清楚，未裁切；非真實病例影像，待醫師覆核。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
繁體中文放射概念圖白底深藍青綠，標題「小葉間隔增厚：看線條型態」。三欄抽象多邊形網格並排：左網格均勻平滑粗線，標「平滑 Smooth」「肺水腫常見」「亦可有其他原因」；中網格線上等距小節點，標「結節／串珠 Nodular」「癌性淋巴管炎」「Sarcoidosis／塵肺」；右網格不規則扭曲線，標「不規則 Irregular」「結合結構扭曲」「考慮纖維化」。下方提醒「型態是線索：再看分布、積液、淋巴結與病史」「不能憑單一型態確診」。不畫CT照片、不把任何病因寫成唯一。頁腳「概念示意，非真實病例影像｜內容待醫師覆核」。
```
