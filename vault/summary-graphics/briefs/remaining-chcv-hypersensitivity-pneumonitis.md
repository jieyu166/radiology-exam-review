---
publish: false
subspecialty:
  - CH
source_concept: hypersensitivity-pneumonitis
source_concepts:
  - hypersensitivity-pneumonitis
source_sha256: 03e5fe2e387e07be5ba5d23100ea5af1bd6b593ae30b86a27cfe1ae591ecbf0f
status: image-generated-needs-physician-review
---

# 過敏性肺炎：小氣道與肺實質一起看

![[summary-graphics/images/remaining-chcv-hypersensitivity-pneumonitis-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/hypersensitivity-pneumonitis]]

## 範圍與圖中文字

- 非纖維化與纖維化 HP 以纖維化有無分組；結合暴露史。[^1]
- 小葉中心結節、馬賽克衰減與呼氣 air trapping 是小氣道線索。[^1]
- Three-density pattern 為正常、磨玻璃及低衰減低血管區共存；不是每例必有。[^1]

## 來源查核

[^1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC7397797/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目


## 圖像讀回 QA

已視覺讀回：非纖維化／纖維化分組、三密度與呼氣線索清楚；抽象小葉非真實 CT，待醫師覆核。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
繁體中文放射教學圖，白底深藍青綠大字，標題「過敏性肺炎 HP：小氣道＋肺實質」。上方兩卡「非纖維化 HP」「纖維化 HP」，後者加細網狀紋理但不要畫成病程必然箭頭。中間清晰三個抽象小葉色塊並排，標「正常」「磨玻璃」「低衰減／血管減少」，共同括號「Three-density pattern：三種密度共存」。不要做仿真CT，純平面幾何圖。下方三線索「小葉中心結節」「馬賽克衰減」「呼氣 air trapping」。底部提醒「整合暴露史與臨床；air trapping 並非 HP 專有」「分布可變，並非皆以上肺為主」。勿寫過敏原IgG可確診，不加治療，不將三密度說成必然。頁腳「概念示意，非真實病例影像｜內容待醫師覆核」。
```
