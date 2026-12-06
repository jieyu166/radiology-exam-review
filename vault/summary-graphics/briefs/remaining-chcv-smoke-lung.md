---
publish: false
subspecialty:
  - CH
source_concept: smoke-lung
source_concepts:
  - smoke-lung
source_sha256: 8edffe4d475d58626c9360e7603673ac2b14cd0ea74e68fa2fc707aea6a3295a
status: image-generated-needs-physician-review
---

# 吸菸相關肺病：常見型態比較

![[summary-graphics/images/remaining-chcv-smoke-lung-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/smoke-lung]]

## 範圍與圖中文字

- RB-ILD 偏小葉中心磨玻璃結節，AMP（原 DIP）較廣泛 GGO。[^1]
- PLCH 結節及不規則囊腫，CPFE 結合氣腫及肺纖維化。[^1]
- 型態可重疊，部分疾病亦有非吸菸原因。[^1]

## 來源查核

[^1]: https://pubs.rsna.org/doi/abs/10.1148/rg.250167 ；https://pubmed.ncbi.nlm.nih.gov/41916427/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2018/2018-039]]

## 圖像讀回 QA

已逐張視覺讀回：核心型態與提醒清楚，待醫師覆核。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
繁體中文放射概念圖白底深藍青綠，標題「吸菸相關肺病：常見型態比較」。四張簡潔卡搭配抽象符號，1「RB-ILD」「小葉中心磨玻璃結節」，小模糊點；2「AMP（原 DIP）」「較廣泛磨玻璃」，淡色斑片；3「PLCH」「結節＋不規則囊腫」，小點與不規則空圈；4「CPFE」「氣腫＋肺纖維化」，上空圈下網線。底部醒目「同一病人可有多種型態」「部分疾病亦有非吸菸原因：需整合臨床」。不用肺病必然進展箭頭，不宣稱吸菸是所有病唯一原因，不畫逼真CT或香菸廣告。頁腳「概念示意，非真實病例影像｜內容待醫師覆核」。
```
