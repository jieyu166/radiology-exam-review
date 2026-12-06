---
publish: false
subspecialty:
  - CH
source_concept: pulmonary-interstitial-emphysema
source_concepts:
  - pulmonary-interstitial-emphysema
source_sha256: ddc5d8cdfe2c49ffc479e7a54f7c9ee1b5c6fd24a3978b9781021d9d9b1b7a3e
status: image-generated-needs-physician-review
---

# PIE：氣體進入肺間質

![[summary-graphics/images/remaining-chcv-pulmonary-interstitial-emphysema-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/pulmonary-interstitial-emphysema]]

## 範圍與圖中文字

- 早產兒及正壓通氣背景是重要線索。[^1]
- 線狀或囊狀透亮代表間質氣體；可伴氣胸或縱膈氣腫。[^1]
- 結合臨床與走向，區別正常氣道透亮。[^1]

## 來源查核

[^1]: https://pubmed.ncbi.nlm.nih.gov/10350307/ ；https://pubmed.ncbi.nlm.nih.gov/41323182/；既有 STATdx 來源筆記；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2017/2017-150]]

## 圖像讀回 QA

已逐張視覺讀回：核心型態與提醒清楚，待醫師覆核。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
繁體中文醫師放射概念圖白底深藍青綠，標題「PIE：氣體進入肺間質」。上方「早產兒／正壓通氣背景」。中央純平面機制圖，肺泡小囊壁有一個破口，淡藍氣體泡從破口移到外側間質，清楚標「肺泡」「肺間質氣體」，不可氣體沿正常管腔當間質。右側簡單線狀與小囊狀符號，文字「線狀／囊狀透亮」「可伴氣胸或縱膈氣腫」。底部提醒「與正常氣道透亮區別：整合走向與臨床」「分布可局部或廣泛」。不用dotdash特異性百分比，不畫假X光、不提供通氣處置。頁腳「概念示意，非真實病例影像｜內容待醫師覆核」。
```
