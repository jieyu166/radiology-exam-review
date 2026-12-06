---
publish: false
subspecialty:
  - CH
source_concept: honeycombing-lung
source_concepts:
  - honeycombing-lung
  - honeycombing-interstitial-lung-disease
  - pulmonary-fibrosis-signs
source_sha256: 4a7a7f302737d688cc9601336b42f90f7a074e41227e8cf66f5c87dc3a7a8aaf
status: image-generated-needs-physician-review
---

# 肺纖維化：蜂窩與牽引性擴張

![[summary-graphics/images/remaining-chcv-honeycombing-lung-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/honeycombing-lung]]、[[concepts/honeycombing-interstitial-lung-disease]]、[[concepts/pulmonary-fibrosis-signs]]

## 範圍與圖中文字

- 纖維化線索包括牽引性支氣管擴張、蜂窩肺、結構扭曲與容積減少。[^1]
- 蜂窩肺為胸膜下成群囊狀氣腔，應搭配周圍纖維化。[^1]
- 換平面追蹤管狀連續性，避免將擴張氣道或肺氣腫當蜂窩。[^1]

## 來源查核

[^1]: https://pubs.rsna.org/doi/full/10.1148/radiol.232558 ；https://pmc.ncbi.nlm.nih.gov/articles/PMC9851481/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2020/2020-224]]

## 圖像讀回 QA

已逐張視覺讀回：主要型態與限制清楚，未裁切；非真實病例影像，待醫師覆核。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
繁體中文放射圖白底深藍青綠，標題「肺纖維化：蜂窩與牽引性擴張」。左卡純平面多排共壁小囊群緊鄰一條胸膜線，標「蜂窩肺：胸膜下成群囊狀氣腔」。右卡純幾何不規則擴張分枝管道被周圍細纖維線牽拉，標「牽引性支氣管擴張：沿氣道連續」。底部列「結構扭曲」「容積減少」「合併網狀影」，並提醒「多平面追蹤，避免把擴張氣道或肺氣腫當作蜂窩」「蜂窩不等同 IPF：仍需整合型態與原因」。不設定囊尺寸或層數硬閾值、不畫仿真CT。頁腳「概念示意，非真實病例影像｜內容待醫師覆核」。
```
