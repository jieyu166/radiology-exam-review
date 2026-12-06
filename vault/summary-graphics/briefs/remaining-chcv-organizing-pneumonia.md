---
publish: false
subspecialty:
  - CH
source_concept: organizing-pneumonia
source_concepts:
  - organizing-pneumonia
source_sha256: a7785b1a16fff280bc25c9aa1cee95bf5b8b89da99efedf7f9e0c0c93acecdce
status: image-generated-needs-physician-review
---

# 機化性肺炎 OP：分布與移行性

![[summary-graphics/images/remaining-chcv-organizing-pneumonia-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/organizing-pneumonia]]

## 範圍與圖中文字

- 常見周邊或支氣管血管周圍實變，可伴磨玻璃及小葉周邊陰影。[^1]
- Reversed halo 為中央磨玻璃、周圍實變，並非 OP 專屬。[^1]
- 可呈移行性；須查次發原因，持續病灶不宜僅憑型態定診。[^1]

## 來源查核

[^1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC4541758/ ；https://pubmed.ncbi.nlm.nih.gov/22539645/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2021/2021-231]]

## 圖像讀回 QA

已逐張視覺讀回，圖文未裁切，核心分布與限制清楚；示意非真實病例，內容待醫師覆核。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
繁體中文放射概念圖，白底深藍青綠大字，標題「機化性肺炎 OP：分布＋移行性」。三個主要圖塊：1平面肺形沿外緣及中央分枝旁散布淡藍斑塊，文字「周邊／支氣管血管周圍實變」「可伴磨玻璃與 perilobular 陰影」。2平面同心環：淡色中央標「中央 GGO」，深色外環標「周圍 consolidation」，標題「Reversed halo」。3前後兩個簡單肺形，在不同部位畫斑塊，文字「追蹤可見移行性」。底部三提醒「Reversed halo 並非 OP 專屬」「查感染、藥物、CTD 等次發原因」「持續不消退病灶需再評估」。不寫必然類固醇有效、不寫定量閾值、不仿真CT。頁腳「概念示意，非真實病例影像｜內容待醫師覆核」。
```
