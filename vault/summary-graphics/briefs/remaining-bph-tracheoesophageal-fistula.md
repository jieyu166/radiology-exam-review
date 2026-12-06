---
publish: false
source_concept: tracheoesophageal-fistula
source_sha256: 7c24dcd42e4afe88ff2d5ac7711336c519a56e9795fc8356f20d9fa3aa400867
status: image-generated-needs-physician-review
---

# 食道閉鎖：有沒有遠端瘻管

![[summary-graphics/images/remaining-bph-tracheoesophageal-fistula-v1.png]]

> [!warning] 待醫師覆核
> AI 概念示意，非真實病例影像。本輪僅建立本機審核稿。

來源概念：[[concepts/tracheoesophageal-fistula]]

相關題目：原筆記未列固定題號，請由來源概念的考題區檢視。

## 圖中文字與來源

- Type A為純食道閉鎖無瘻管，腹部通常無腸氣。[^1]
- Type C為食道閉鎖＋遠端瘻管，最常見，可見遠端腸氣。[^1]
- 管路可盤捲於上端盲袋。[^1]

[^1]: 原概念筆記既有引用；本輪於 2026-09-09 再核對 [食道閉鎖：有沒有遠端瘻管 相關來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC5794017/)。來源支持核心示意，未追加原文以外數字。

## 視覺 QA

兩型上端盲袋、Type C氣管至遠端食道通道可辨；未納入罕見亞型或固定數值。Type A遠端食道頂端採截斷式示意，應由醫師確認不致誤讀。

## 完整 imagegen prompt

```text
Scientific educational radiology infographic, white navy teal landscape 3:2, Traditional Chinese title '食道閉鎖：有沒有遠端瘻管？'. Two simple flat diagrams side by side, color trachea blue, esophagus salmon. Each trachea goes from top straight down then bifurcates into two bronchi; esophagus is adjacent and ends distally in stomach. LEFT 'Type A：純食道閉鎖' proximal esophagus ends in blind pouch, clear gap, distal esophagus connects to stomach but NOT trachea. Label '無遠端瘻管' '腹部通常無腸氣'. RIGHT 'Type C：食道閉鎖＋遠端瘻管' proximal esophagus blind pouch separate; distal esophagus clearly connects to lower trachea via one short communicating branch then down to stomach. Label '最常見型' '可見遠端腸氣'. Show thin feeding tube coiled within proximal blind pouch in both, label only once '管路盤捲於上端盲袋'. Footer '概念示意圖｜待醫師覆核'. Exclude other subtypes, percentages, procedure advice. No fake scan. Ensure closed upper pouch and clear anatomical disconnection in both.
```

## 醫師覆核

- [ ] 文字及醫學內容
- [ ] 解剖與影像示意
- [ ] 是否需要此概念圖
