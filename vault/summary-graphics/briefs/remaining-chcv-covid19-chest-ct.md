---
publish: false
subspecialty:
  - CH
source_concept: covid19-chest-ct
source_concepts:
  - covid19-chest-ct
  - influenza-pneumonia-imaging
source_sha256: bab622e518e6dc8d733bf991c09729b2f8665627883ab13c1aa526a35bdc288b
status: image-generated-needs-physician-review
---

# 病毒性肺炎：COVID-19 與流感

![[summary-graphics/images/remaining-chcv-covid19-chest-ct-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/covid19-chest-ct]]、[[concepts/influenza-pneumonia-imaging]]

## 範圍與圖中文字

- COVID-19 常見雙側周邊磨玻璃與 OP 樣型態，流感可見斑片磨玻璃及實變。[^1]
- 兩者影像重疊，CT 不可獨立判定病原。[^1]
- 新空洞或明顯積液須評估合併感染或其他病因。[^1]

## 來源查核

[^1]: https://pubs.rsna.org/doi/10.1148/ryct.2020200152 ；https://pubs.rsna.org/doi/abs/10.1148/rg.2020200159；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2020/2020-289]]
- [[questions/2020/2020-352]]
- [[questions/2021/2021-136]]
- [[questions/2021/2021-176]]
- [[questions/2021/2021-179]]
- [[questions/2021/2021-180]]
- [[questions/2021/2021-181]]
- [[questions/2021/2021-224]]
- [[questions/2021/2021-225]]

## 圖像讀回 QA

已逐張視覺讀回，核心與限制清楚，待醫師覆核。雙側繁體字已更正。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
繁體中文教學圖白底深藍青綠，標題「病毒性肺炎：COVID-19 與流感」。兩欄，左「COVID-19」平面肺圖外緣淡色斑塊，字「常見双側周邊磨玻璃」「可呈 OP 樣型態」；右「流感」平面肺圖不規則淡深斑塊，字「斑片 GGO／實變」「分布與型態可變」。中下方最大提醒「影像高度重疊：CT 不能獨立判定病原」「結合臨床與病原檢驗」。底部小卡「新空洞、明顯積液或不尋常惡化：評估合併感染／其他原因」。不給三週必消退或固定高峰期，不寫treeinbud可確診流感，不宣稱任何CT可排除病毒。頁腳「概念示意，非真實病例影像｜內容待醫師覆核」。

編輯：只修改全圖簡體字「双」為繁體字「雙」，含『常見双側周邊磨玻璃』改『常見雙側周邊磨玻璃』及下方『多為双側』改『多為雙側』。其餘不變。
```
