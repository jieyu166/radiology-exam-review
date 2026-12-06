---
publish: false
subspecialty:
  - CH
source_concept: air-bronchogram
source_concepts:
  - air-bronchogram
source_sha256: f70a4f28e7145fadd73525dbe076587cada908a648966262a8894c4a8150d59f
status: image-generated-needs-physician-review
---

# Air bronchogram：含氣支氣管

![[summary-graphics/images/remaining-chcv-air-bronchogram-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/air-bronchogram]]

## 範圍與圖中文字

- 含氣支氣管在較高密度肺實質背景中顯示。[^1]
- 病因包含肺炎、水腫、非阻塞性塌陷及腫瘤，不能只靠徵象定因。[^1]

## 來源查核

[^1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC10902601/ （2024 Fleischner glossary）；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2020/2020-226]]
- [[questions/2021/2021-155]]
- [[questions/2022/2022-256]]

## 圖像讀回 QA

已讀回深色分枝對比淺灰背景，兩引線指向正確。灰階圖明標非真實 CT，未把徵象視為良性證據。待醫師覆核。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
繁體中文放射教學圖，白底深藍青綠，標題「Air bronchogram：亮背景中的含氣支氣管」。左大圖為抽象灰階局部肺區方框，淺灰白不透光肺實質裡有深黑色分枝支氣管，箭頭標「含氣支氣管」「周圍肺實質密度增加」。明標「灰階概念示意，非真實CT」。右三卡「常見：肺炎、肺水腫」「亦可見：非阻塞性塌陷、腫瘤等」「持續病灶：结合病程排查原因」。底部「是影像徵象，不是單一診斷」「不可據此認定良性或排除腫瘤」。頁腳「內容待醫師覆核」。不要肺外背景、真實CT或數字，不說所有支氣管徵必然無近端狹窄，不畫含氣支氣管成白色。
```
