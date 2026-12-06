---
publish: false
subspecialty:
  - CH
source_concept: pulmonary-tb
source_concepts:
  - pulmonary-tb
  - pulmonary-tb-imaging
  - pulmonary-tuberculosis-imaging
source_sha256: 42d52ae4bdd930c05e33a6444c45e3dccd5517711794862066d16986fc8e1314
status: image-generated-needs-physician-review
---

# 肺結核：典型型態與判讀限制

![[summary-graphics/images/remaining-chcv-pulmonary-tb-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/pulmonary-tb]]、[[concepts/pulmonary-tb-imaging]]、[[concepts/pulmonary-tuberculosis-imaging]]

## 範圍與圖中文字

- 初感染型態可見實變、壞死性淋巴結與胸水。[^1]
- 後初感染型態常見上肺空洞及經氣道播散；型態受免疫狀態影響且可重疊。[^1]
- Tree-in-bud 非專屬，活性與病原需臨床及微生物判斷。[^1]

## 來源查核

[^1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC6082770/ ；https://www.idsociety.org/practice-guideline/diagnosis-of-tb-in-adults-and-children/ ；https://pmc.ncbi.nlm.nih.gov/articles/PMC11449295/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2016/2016-047]]
- [[questions/2022/2022-430]]

## 圖像讀回 QA

已逐張視覺讀回：型態示意與診斷限制清楚，未裁切。原筆記 tree-in-bud 近乎診斷性的表述未沿用；保留非專屬提醒。內容待醫師覆核。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
繁體中文放射圖白底深藍青綠大字，標題「肺結核：典型型態與判讀限制」。左卡「初感染常見型態」用純幾何三符號，字「肺實變」「壞死性淋巴結」「胸水」。右卡「後初感染常見型態」用平面上肺空洞環、分枝末端小點，字「上肺優勢空洞」「經氣道播散／tree-in-bud」。不把部位與型態當絕對，不畫未標示左右的淋巴解剖。中下方明顯提醒「型態可重疊，受免疫狀態影響」「Tree-in-bud 不是結核專屬」「單次影像不能確定活性或傳染性：結合臨床與微生物檢驗」。不寫近乎確診、藥物、抗藥性定義。頁腳「概念示意，非真實病例影像｜內容待醫師覆核」。
```
