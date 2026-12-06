---
publish: false
subspecialty:
  - CH
source_concept: bronchiectasis
source_concepts:
  - bronchiectasis
source_sha256: b5d6c518143a26e19976818b810bed9b42a462b0b1329585db5033364a035f6a
status: image-generated-needs-physician-review
---

# Bronchiectasis｜支氣管擴張

![[summary-graphics/images/remaining-chcv-bronchiectasis-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/bronchiectasis]]

## 範圍與圖中文字

- 支氣管較伴行動脈粗（signet ring sign）[^1]
- 缺乏向遠端漸窄；周邊近胸膜仍見支氣管[^1]
- Cylindrical、varicose、cystic 三種形態[^1]
- 急性感染可有暫時性擴張，須結合病程判讀[^1]

## 來源查核

[^1]: https://publications.ersnet.org/highwire_display/entity_view/node/479833/full；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2016/2016-011]]
- [[questions/2017/2017-156]]
- [[questions/2020/2020-223]]

## 圖像讀回 QA

六格文字與形態可辨識；印戒徵之支氣管較動脈粗、三形態一致。僅涵蓋核心診斷形態，未覆蓋來源筆記所有病因分布。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
Use case scientific-educational. Create professional radiology concept infographic landscape white background navy and teal. Traditional Chinese clear typography. Title 'Bronchiectasis｜支氣管擴張'. Top row three large clear schematic panels. 1 Cross-section of enlarged hollow bronchus beside smaller solid artery, label 'Signet ring sign' plus '支氣管較伴行動脈粗'. 2 normal tapering bronchus versus bronchus staying wide distally, label '缺乏向遠端漸窄'. 3 branch visible close to pleural line, label '周邊近胸膜仍見支氣管'. Bottom row three labeled schematic forms 'Cylindrical｜圓柱形' smooth parallel tube ; 'Varicose｜粗細交替' beaded dilated tube ; 'Cystic｜囊狀' clusters of connected dilated airway sacs. Bottom small caution exact '急性感染可有暫時性擴張，須結合病程判讀'. Footer exact '概念示意圖｜內容待醫師覆核'. No real CT, no raw patient images, no extra numeric thresholds or treatment claims. Elegant educational diagram, enough white space and no overlapping arrows.
```
