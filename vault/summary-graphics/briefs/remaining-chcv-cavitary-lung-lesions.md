---
publish: false
subspecialty:
  - CH
source_concept: cavitary-lung-lesions
source_concepts:
  - cavitary-lung-lesions
  - cavitary-lung-nodule
  - cavitating-lung-nodule
source_sha256: 7a025f885212bf95f69e166f1141f8824f97ab9c52794a8142d3a83b7b3ed357
status: image-generated-needs-physician-review
---

# 空洞性肺病灶：常見 DDx

![[summary-graphics/images/remaining-chcv-cavitary-lung-lesions-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/cavitary-lung-lesions]]、[[concepts/cavitary-lung-nodule]]、[[concepts/cavitating-lung-nodule]]

## 範圍與圖中文字

- 比較感染、敗血性栓塞、GPA／類風濕結節、癌與轉移。[^1]
- 數目、分布、壁形與臨床整合；薄壁不能排除惡性。[^1]

## 來源查核

[^1]: https://pubmed.ncbi.nlm.nih.gov/26876879/ ；https://pmc.ncbi.nlm.nih.gov/articles/PMC10902601/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目


- [[questions/2016/2016-111]]
- [[questions/2018/2018-418]]
- [[questions/2019/2019-520]]

## 圖像讀回 QA

四欄已讀回，周邊多發、衛星結節、不規則內壁皆以示意呈現。未畫氣液平但文字僅說可見。沒有固定壁厚門檻或單徵象確診。待醫師覆核。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
繁體中文放射DDx概念圖，白底深藍青綠，標題「空洞性肺病灶：常見 DDx」。四欄以簡單示意配關鍵文字：1「TB／肺膿瘍」灰色結節含黑腔，少量衛星小點，文字「TB：衛星結節、tree-in-bud」「膿瘍：可見氣液平」；2「敗血性栓塞」雙肺多發周邊小空洞，文字「周邊多發＋感染證據」；3「GPA／類風濕結節」多發不規則空洞結節，文字「整合上呼吸道、腎臟或關節線索」；4「肺癌／轉移」結節厚不規則壁內空洞，文字「內壁結節、增大需警覺」。底部「看數目、壁形、分布與伴隨所見」「薄壁仍可能惡性；不能單靠壁厚排除」。頁腳「概念示意｜內容待醫師覆核」。不加固定壁厚閾值，不說氣液平或feeding vessel專屬，不加複雜真實CT。
```

## 公開版本紀錄（2026-10-18）

- 經醫師授權，以專案 `Manager.upload()` 上傳 v1：[公開 v1](https://img-hosting.jieyu166.workers.dev/i/Yg2y7OY.png)（資產 [[summary-graphics/assets/asset-6a752c45c542e75c]]）。
- 下載公開圖 SHA256 `ebcdf6b53eb0105694ec289696edf7cda0981b4e515b449a53df1a9baa016b90`，與本機 v1 相符。
- concept callout 改為公開 URL，移除 brief 連結，維持「待醫師覆核」；上傳發布不等於醫師覆核。
- 部署：commit `83c0b925`，[Actions run 39049637914](https://github.com/jieyu166/radiology-exam-review/actions/runs/39049637914) build／deploy 成功；線上確認圖片正常顯示。
