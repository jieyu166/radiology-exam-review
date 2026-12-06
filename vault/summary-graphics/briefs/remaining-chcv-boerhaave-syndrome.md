---
publish: false
subspecialty:
  - CH
source_concept: boerhaave-syndrome
source_concepts:
  - boerhaave-syndrome
source_sha256: 7fd066bfcc6e62217d86b97b5382d770c3ffb8fc711a12ecff9b7dfd10a65a23
status: image-generated-needs-physician-review
---

# Boerhaave syndrome：自發性食道破裂

![[summary-graphics/images/remaining-chcv-boerhaave-syndrome-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/boerhaave-syndrome]]

## 範圍與圖中文字

- 遠端食道破裂、食道周圍積氣積液；直接證據為壁缺損或對比劑外漏。[^1]
- 嘔吐、胸痛、皮下氣腫三聯徵不一定齊全。[^1]

## 來源查核

[^1]: https://pubmed.ncbi.nlm.nih.gov/15290523/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目



## 圖像讀回 QA

已確認破口在橫膈上、胃在橫膈下；氣液在食道周圍。示意未主張確切三維左右方位。文字及臨床警覺可讀，待醫師覆核。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
繁體中文醫學資訊圖，白底深藍青綠大字。標題「Boerhaave syndrome：自發性食道破裂」。左側簡化食道接胃的剖面示意，橫膈明確畫水平弧線，胃在橫膈下；破口在橫膈上方遠端食道，食道腔內青綠液從破口漏向食道周圍，旁有少量氣泡。標「遠端食道破口」「食道周圍氣體與液體」「橫膈」。不要假造CT。右側三卡「線索：劇烈嘔吐後突發胸痛」「CT：食道周圍積氣、积液，可能胸水」「直接證據：壁缺損或對比劑外漏」。下方「Mackler 三聯徵：嘔吐＋胸痛＋皮下氣腫」「三聯徵不一定齊全；高度懷疑時需緊急評估」。頁腳「局部解剖示意｜內容待醫師覆核」。不要擅增對比劑選擇或治療規範。
```
