---
publish: false
subspecialty:
  - CH
source_concept: acute-pe-ct-severity
source_concepts:
  - acute-pe-ct-severity
source_sha256: 74763631b1c9a1fef2aecd36a50ceff139894fd7aa30ab8d4b9bb0d9f307df3b
status: image-generated-needs-physician-review
---

# 急性 PE：CT 右心負荷線索

![[summary-graphics/images/remaining-chcv-acute-pe-ct-severity-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/acute-pe-ct-severity]]

## 範圍與圖中文字

- 量測 RV/LV 比值，擴大可提示右心負荷。[^1]
- 室間隔平直、IVC 逆流等為輔助徵象。[^1]
- CT 不能單獨決定高風險或再灌流，須整合血流動力學及生物標記。[^1]

## 來源查核

[^1]: https://doi.org/10.1136/thoraxjnl-2012-202900 ；https://doi.org/10.2214/AJR.09.3717；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2021/2021-147]]

## 圖像讀回 QA

已逐張視覺讀回，核心與限制清楚，待醫師覆核。原稿擅自加入仿真 CT 與錯誤血管示意已刪除，保留抽象量測。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
繁體中文放射教學圖白底深藍青綠，標題「急性 PE：CT 右心負荷線索」。主視覺不是解剖心圖，而是清楚兩個量測示意橢圓，標「RV 右心室」「LV 左心室」，RV較大，兩橢圓內各畫水平雙箭頭代表內徑。旁字「量測 RV/LV 比值」「右心室擴大提示右心負荷」。下方小卡「輔助：室間隔平直／偏移」「輔助：IVC 對比劑逆流」。最底醒目「需整合血流動力學、臨床及生物標記」「不能只憑 CT 決定高風險或再灌流」。不畫假四腔解剖、不寫唯一或最準預測死亡，不寫溶栓方案。頁腳「量測概念示意，非真實心臟切面｜內容待醫師覆核」。

編輯：刪除全部仿真CT背景與小CT影像：1左上橢圓 RV/LV 保留與量測箭頭保留，其後胸腔CT完全刪成白底，補「抽象量測示意」。2下方兩張小CT完全移除，僅保留文字卡『輔助：室間隔平直／偏移』『輔助：IVC 對比劑逆流』，下方既有說明文字保留。不能新增任何假影像或血管示意。其餘文字保留，整理留白。
```
