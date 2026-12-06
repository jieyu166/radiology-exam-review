---
publish: false
subspecialty:
  - CV
source_concept: hypertrophic-cardiomyopathy
source_concepts:
  - hypertrophic-cardiomyopathy
source_sha256: 45a12c0e9c93ce35cb88c26c1e985f7678208407d492e9966c54bcba48a7eaa5
status: image-generated-needs-physician-review
---

# HCM：肥厚部位與纖維化

![[summary-graphics/images/remaining-chcv-hypertrophic-cardiomyopathy-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/hypertrophic-cardiomyopathy]]

## 範圍與圖中文字

- 不對稱中隔型與心尖型形態；LGE 常見肥厚區中層斑片。[^1]
- 舒張末期量壁厚，評估 LVOT/SAM 並排除其他負荷或儲積病因。[^1]

## 來源查核

[^1]: https://pubmed.ncbi.nlm.nih.gov/26963450/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2017/2017-163]]

## 圖像讀回 QA

已核對中隔及心尖引線，心尖型尖端腔變窄。短軸為示意中層斑片，不對應逐節段真實個案。未採原文過時猝死排名或風險分層。待醫師覆核。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
繁體中文放射科概念圖，白底深藍青綠。標題「HCM：肥厚的部位與纖維化」。兩個平面灰色左心室長軸示意並排，不要仿真MRI。第一「不對稱中隔型」：室間隔侧明顯較厚；第二「心尖型」：心尖部壁厚，腔室尖端變窄、黑桃樣。每圖清楚用引線標肥厚部分，旁边一張短軸灰色圓環內有中層黃色斑點，標「LGE 常見肥厚區、中層斑片」。下方三卡「量壁厚：舒張末期」「功能：評估 LVOT 阻塞與 SAM」「鑑別：排除高血壓、瓣膜與儲積疾病」。底部「形態＋組織＋功能，避免只看單一壁厚」。頁腳「簡化示意，非真實MRI｜內容待醫師覆核」。不要疾病占比、閾值、治療門檻或猝死排名，注意心尖為腔室最下端。
```
