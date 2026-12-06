---
publish: false
subspecialty:
  - CH
source_concept: bronchial-atresia
source_sha256: 55d6fd3120dc6096ff6d50dc451c221b6abc6156bbffea74c608bb3d41df437e
status: image-generated-needs-physician-review
---

# Bronchial atresia｜支氣管閉鎖

![[summary-graphics/images/remaining-chcv-bronchial-atresia-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/bronchial-atresia]]

## 範圍與判定

單一疾病核心影像線索，適合精簡概念圖。

## 圖中文字

- 支氣管局部中斷[^1]
- Bronchocele：分支狀黏液嵌塞[^1]
- 周圍過度充氣＋血管稀少[^1]
- 呼氣相：air trapping 更明顯[^1]
- 常見於左上肺葉[^1]
- 須排除腔內腫瘤、異物等阻塞原因[^1]

## 來源查核

[^1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC7863713/；2026-09-09 公開文章索引摘要查核，並交叉閱讀既有概念筆記來源。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2020/2020-306]]

## 圖像讀回 QA

支氣管中斷、分支黏液嵌塞、稀少血管及文字可辨識；氣道中斷以示意呈現，非病例 CT，仍須醫師確認解剖簡化。

## 生成方式

內建 imagegen，每張獨立生成；白底、深藍標題、青綠重點；示意解剖搭配上述文字，頁尾標示「概念示意圖｜內容待醫師覆核」。

## 精確生成 prompt

```text
Use case scientific-educational. Create a professional radiology teaching concept summary infographic, landscape 1536x1024, white background, navy headings and teal accents, clear Traditional Chinese text. Title exactly 'Bronchial atresia｜支氣管閉鎖'. Central large clean medical schematic (NOT simulated CT or real patient image): show a segmental bronchus ending blindly proximally, a separate distal branching mucus-filled bronchocele, and surrounding hyperinflated lung with sparse small vessels. Anatomical continuity must show actual interruption; do not connect proximal airway to mucocele. Three short labeled panels with exact text: '支氣管局部中斷' ; 'Bronchocele：分支狀黏液嵌塞' ; '周圍過度充氣＋血管稀少'. Bottom small teaching strip exact text '呼氣相：air trapping 更明顯' and '常見於左上肺葉'. Small caution: '須排除腔內腫瘤、異物等阻塞原因'. Footer exactly '概念示意圖｜內容待醫師覆核'. Avoid other facts, percentages, treatment recommendations, institution logos. Generous spacing, readable text, simplified precise shapes, arrows point to relevant illustrated structures.
```
