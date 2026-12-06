---
publish: false
subspecialty:
  - CV
source_concept: cardiac-mri-lge
source_concepts:
  - cardiac-mri-lge
  - cardiac-mri-delayed-enhancement
source_sha256: 2fa6f76b1fb292de4dbb2e554d3661f3ce5e09bc7412fa7a5e280db0567bd181
status: image-generated-needs-physician-review
---

# 心肌 LGE：先看分布

![[summary-graphics/images/remaining-chcv-cardiac-mri-lge-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/cardiac-mri-lge]]、[[concepts/cardiac-mri-delayed-enhancement]]

## 範圍與圖中文字

- 缺血性常由心內膜下至透壁，依冠脈分布。[^1]
- 常見非缺血性中層或心外膜下，但類澱粉沉積可呈心內膜下。[^1]

## 來源查核

[^1]: https://pubmed.ncbi.nlm.nih.gov/19168838/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2016/2016-114]]
- [[questions/2018/2018-052]]
- [[questions/2022/2022-251]]

## 圖像讀回 QA

已核對四個黃色弧形位置：內緣、全壁、中層、外緣。中層不碰內外緣，避免把非缺血一律排除內膜下。待醫師覆核。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
製作繁體中文放射科概念圖，橫式白底深藍青綠，大字。標題「心肌 LGE：先看分布」。4個心肌短軸圓環示意，同樣厚度深灰心肌，中央灰白腔，亮黄色表示LGE。第一個內緣局部弧形黃色「心內膜下」；第二個同一局部扇形全壁黃色「透壁」；前兩圖放同一框「缺血性：常依冠狀動脈分布」。第三個中間厚度局部弧形黃色「中層」；第四個最外緣局部弧形黃色「心外膜下」；後兩圖同框「常見非缺血性型態」。必須4種黃色位置清楚不同，中層不碰內外緣。底部提醒「非缺血性疾病亦可累及心內膜下，如類澱粉沉積」「LGE 需整合病史、分布與其他序列」。頁腳「訊號分布示意，非真實MRI｜內容待醫師覆核」。不要寫大於50%等於完全透壁，不加治療或預後百分比。
```
