---
publish: false
subspecialty:
  - CH
source_concept: ild-distribution-patterns
source_concepts:
  - ild-distribution-patterns
source_sha256: 5efe2c193eb1dfd54ae0d5743ceb0f14003fa0f07b994f0a4b3ed65f1575c4a4
status: image-generated-needs-physician-review
---

# ILD：分布搭配型態

![[summary-graphics/images/remaining-chcv-ild-distribution-patterns-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/ild-distribution-patterns]]

## 範圍與圖中文字

- UIP 常偏肺底及胸膜下；NSIP 常下肺磨玻璃及細網狀，可有胸膜下保留。[^1]
- 纖維化 HP 分布可變，搭配小氣道線索。[^1]
- 分布只是診斷線索，不可孤立定病因。[^1]

## 來源查核

[^1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC9851481/ ；https://pmc.ncbi.nlm.nih.gov/articles/PMC7397797/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2020/2020-389]]

## 圖像讀回 QA

已逐張視覺讀回，核心關係、病灶型態與限制清楚，待醫師覆核。NSIP 原稿空圈過多，已改淡磨玻璃細網狀並讀回。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
繁體中文放射概念圖白底深藍青綠，標題「ILD：分布搭配型態」。三欄簡單平面肺形：左「UIP 型態」下肺外緣小囊網狀，字「肺底＋胸膜下」「蜂窩／牽引性擴張」；中「NSIP 型態」下肺淡斑及細網線，外緣窄帶保留，字「常以下肺為主」「可有胸膜下保留」；右「纖維化 HP」肺內無固定上下梯度散佈網線與深淺幾何區塊，字「分布可變」「搭配 air trapping／小葉中心結節」。底部最大提醒「HP 並非一定上肺；NSIP 保留並非每例皆有」「分布不是確診，須整合暴露與臨床」。不画從NSIP到UIP的必然箭頭、不真實CT。頁腳「概念示意，非真實病例影像｜內容待醫師覆核」。

編輯：只改中間 NSIP 肺內圖案。移除所有空洞蜂窩狀小圈，改成下肺淡霧狀色塊＋細密不規則網線，線細淡，不能有任何封閉囊狀孔洞。最外側窄帶保留白色。上肺乾淨。其餘UIP、HP、全部文字保留。
```
