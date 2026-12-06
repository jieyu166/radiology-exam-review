---
publish: false
subspecialty:
  - CH
source_concept: bronchiolitis-imaging
source_concepts:
  - bronchiolitis-imaging
  - bronchiolitis-classification
  - small-airway-disease-imaging
source_sha256: 75f7e574d954f00035a07b07aa70504ccf499a124c3b1d6cda056d70ecfa3e77
status: image-generated-needs-physician-review
---

# 細支氣管炎：直接與間接徵象

![[summary-graphics/images/remaining-chcv-bronchiolitis-imaging-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/bronchiolitis-imaging]]、[[concepts/bronchiolitis-classification]]、[[concepts/small-airway-disease-imaging]]

## 範圍與圖中文字

- 直接徵象為小葉中心結節及 tree-in-bud；感染與誤吸常見。[^1]
- 間接徵象含 mosaic attenuation、呼氣 air trapping；結合病史考慮 constrictive bronchiolitis。[^1]
- Mosaic 尚有血管及實質原因，單一徵象不定病因。[^1]

## 來源查核

[^1]: https://pubs.rsna.org/doi/10.1148/rg.2017160131 ；https://doi.org/10.1016/j.rcl.2022.06.009；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2018/2018-029]]
- [[questions/2018/2018-030]]
- [[questions/2019/2019-307]]

## 圖像讀回 QA

已逐張視覺讀回：核心型態與提醒清楚，待醫師覆核。初稿將呼氣低衰減誤寫高密度，已經 imagegen 修正並讀回確認。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
繁體中文放射教學圖白底深藍青綠，標題「細支氣管炎：直接＋間接徵象」。左卡簡明分枝線末端小點示意，標「直接徵象」「小葉中心結節／tree-in-bud」「感染與誤吸常見」。右卡幾何肺小葉馬賽克圖，呼氣後部分區維持深色、其餘變淺，標「間接徵象」「Mosaic attenuation／呼氣 air trapping」「結合病史考慮 constrictive bronchiolitis」。底部「病史：移植、CTD、吸入暴露等」「Mosaic 亦有血管／肺實質原因」「單一徵象不能定病因」。不寫CT必然正常或異常、不把airtrapping當唯一診斷。頁腳「概念示意，非真實病例影像｜內容待醫師覆核」。

編輯：只更正右欄 air trapping 相關錯誤文字與圖例。深色小葉代表較低 CT 衰減：深色色塊圖例改成「呼氣後仍低衰減（air trapping）」；淺色圖例改「正常呼氣肺密度上升」。右側條列原『呼氣後部分肺小葉維持較高密度，其他區域相對變淡』完整替换為「呼氣後受累區仍低衰減，正常肺密度上升，對比更明顯」。保留其餘全部版面文字。不要新增較高密度airtrapping的錯誤，色調深淺不等同物理密度高低。
```
