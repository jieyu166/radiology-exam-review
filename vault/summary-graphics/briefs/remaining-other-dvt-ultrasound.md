---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - US
  - CV
source_concept: dvt-ultrasound
source_sha256: 51653bd8d82d2ff8e7d6175be68a3db06c9950a916b6983c724cf12fe3c11d15
date: 2026-09-09
---

# 深部靜脈血栓：加壓超音波

![[summary-graphics/images/remaining-other-dvt-ultrasound-v1.png]]

來源概念：[[concepts/dvt-ultrasound]]

> [!warning] 待醫師覆核
> AI 生成教學示意，非真實病例；本輪圖稿供本機審核。

## 圖中文字

- 正常靜脈：加壓後可完全閉合。[^1]
- 血栓靜脈：加壓後仍無法完全閉合。[^1]
- Doppler 血流是輔助，不能只靠顏色判斷。[^1]
- 既往血栓可留殘餘改變，需比較前次影像。[^1]

## 查核來源

[^1]: 本輪公開網頁摘要／段落查核（2026-09-09），未宣稱付費全文已閱讀。[來源 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC3278048/)；[來源 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC6142443/)

## 醫師覆核提醒

不把所有不可壓縮靜脈都判為急性或復發血栓；不提供抗凝處方。

## 相關題目

- [[questions/2016/2016-103]]

## Imagegen prompt

```text
Scientific-educational Traditional Chinese radiology infographic, landscape16:9 navy/teal/white. Large exact title「深部靜脈血栓：加壓超音波」 and four exact cards 「正常靜脈：加壓後可完全閉合。」 「血栓靜脈：加壓後仍無法完全閉合。」 「Doppler 血流是輔助，不能只靠顏色判斷。」 「既往血栓可留殘餘改變，需比較前次影像。」 Visual: 2x2 conceptual cross-sectional diagrams: normal vein before compression round black lumen, after compression flattened completely; thrombotic vein before round clot, after compression still open clot-filled lumen. Vertical downward arrows probe pressing. Keep artery a small labeled separate neighboring circle that stays round. Footer. Exact footer「教學示意圖｜待醫師覆核」. Only conceptual illustrations, no real scan, no additional medical claims, no decorative slogans. Red/blue Doppler never means artery/vein.
```

## 圖像讀回 QA

已視覺讀回標題、圖文對應、警語及待覆核頁腳；圖像為示意，不視為醫師核准。

## 校正紀錄摘要

正常靜脈受壓的管腔已改成塌陷，避免正常示意仍呈圓形。
