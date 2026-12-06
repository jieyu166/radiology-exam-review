---
publish: false
subspecialty:
  - CV
source_concept: acute-aortic-syndrome
source_concepts:
  - acute-aortic-syndrome
source_sha256: 5f84f8e68ef25920036751b57cd64b71ce692dad69d9725cbeae3b36ae97892d
status: image-generated-needs-physician-review
---

# Acute aortic syndrome｜三大影像型態

![[summary-graphics/images/remaining-chcv-acute-aortic-syndrome-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/acute-aortic-syndrome]]

## 範圍與圖中文字

- AD：intimal flap 分隔真腔與假腔[^1]
- IMH：未顯影 CT 壁內新月形高密度；典型無可見灌流假腔[^1]
- PAU：粥狀斑塊潰瘍深入管壁；CTA 局部對比劑外凸[^1]
- 同時評估累及範圍、分支灌流、破裂徵象[^1]

## 來源查核

[^1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC3505562/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11933030/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2022/2022-358]]

## 圖像讀回 QA

三型形態與文字可辨識，IMH 保留『典型』避免絕對否定微小破口。初稿 PAU 下方 CTA 標註線偏向斑塊，已用 imagegen 局部編輯改指潰瘍腔；讀回確認已移動。仍待醫師覆核。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
Use case scientific-educational. Create landscape white-background radiology DDx concept infographic navy teal. Title 'Acute aortic syndrome｜三大影像型態'. Three equal columns each with a large simple cross-section of aortic lumen and wall, schematic NOT fake CT. 1 'AD｜主動脈剝離': thin intimal flap divides lumen into true and false channels; labels 'Intimal flap' '真腔／假腔'. 2 'IMH｜壁內血腫': crescent-shaped dark red hematoma contained within thickened vessel wall, smooth residual lumen with no visible flap. Labels '未顯影 CT：壁內新月形高密度' and '典型無可見灌流假腔'. 3 'PAU｜穿透性粥狀潰瘍': yellow atherosclerotic plaque at inner wall and small crater extending from lumen into wall media, remaining external adventitia intact. Labels '粥狀斑塊潰瘍深入管壁' and 'CTA：局部對比劑外凸'. Lower shared strip '同時評估：累及範圍、分支灌流、破裂徵象'. Footer '概念示意圖｜內容待醫師覆核'. Do not add treatment algorithms, percentages, wall thickness thresholds or claim these are mutually exclusive. Red vessel wall and teal labels, minimal precisely labeled shapes. Large legible Traditional Chinese.
```


局部編輯 prompt：
Edit only the lower annotation leader line in the RIGHT PAU panel. The box 'CTA：局部對比劑外凸' currently points its teal dot at the yellow plaque below the ulcer. Move just the upper endpoint of that leader line and its dot into the red ulcer crater, the same crater already correctly indicated by the top label. Keep everything else including ALL text, three diagrams, title and footer exactly unchanged. Do not modify the top leader line.
