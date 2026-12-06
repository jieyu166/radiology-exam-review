---
publish: false
subspecialty:
  - CH
source_concept: thoracic-inlet-anatomy
source_concepts:
  - thoracic-inlet-anatomy
source_sha256: 702c00981db610fdeeceb0952b4b4e404d0875daea6e806112b458df87a5529d
status: image-generated-needs-physician-review
---

# 胸廓入口與頸肋

![[summary-graphics/images/remaining-chcv-thoracic-inlet-anatomy-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/thoracic-inlet-anatomy]]

## 範圍與圖中文字

- 上胸廓口邊界為前胸骨柄、外側第一肋、後 T1。[^1]
- 頸肋常源自 C7，需椎體計數核對而非只看形狀。[^1]
- 頸肋可能與神經血管壓迫相關，但存在不等同有症候群。[^1]

## 來源查核

[^1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC8057296/ ；https://pmc.ncbi.nlm.nih.gov/articles/PMC7720665/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2017/2017-108]]

## 圖像讀回 QA

已逐張視覺讀回，核心關係與限制清楚，內容待醫師覆核。原頸肋示意誤從 C6 起源，已移除頸肋骨骼圖，改成一般圖示，保留正確文字。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
繁體中文教學圖白底深藍青綠，標題「胸廓入口與頸肋」。左半純幾何環框表示上胸廓口，圖上方標『前：胸骨柄上緣』，兩側標『第一肋』，下方標『後：T1』，不畫假軸切面，不畫神經血管。右半兩張文字＋骨頭簡圖卡「頸肋：常源自 C7」「逐節計數，確認與第一肋區別」。最底提醒「骨性變異不等同胸廓出口症候群」「需配合症狀及神經血管受壓證據」。不用強調CT完整第一肋環是必定金標準，不寫盛行率、手術或未驗證神經走向。頁腳「邊界概念示意，非真實病例影像｜內容待醫師覆核」。

編輯：右側兩张頸肋骨骼示意的起源畫錯，請全部刪除：右上C6/C7與彎曲肋骨圖、右下C6/C7與兩條肋骨圖及其圖內標籤全部刪除，改成右上簡單無椎體骨頭圖示，右下放大鏡圖示，完全不畫椎體或肋骨起點。右側原本標題及說明段落文字原封保留。左側上胸廓口示意保留。不要新增另一組解剖。
```
