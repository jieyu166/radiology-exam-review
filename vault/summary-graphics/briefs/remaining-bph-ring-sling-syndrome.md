---
publish: false
source_concept: ring-sling-syndrome
source_sha256: a86ad4d974e02b7e8303a9ab4c715309afb8fe3b71d62a9a19aee1d1f6b447f0
status: image-generated-needs-physician-review
---

# Ring–sling complex

![[summary-graphics/images/remaining-bph-ring-sling-syndrome-v1.png]]

> [!warning] 待醫師覆核
> AI 概念示意，非真實病例影像。本輪僅建立本機審核稿。

來源概念：[[concepts/ring-sling-syndrome]]

相關題目：[[2020-261]]、[[2021-306]]

## 圖中文字與來源

- LPA 起自 RPA，經氣管後、食道前到左肺門。[^1]
- 合併完整氣管軟骨環即 ring–sling complex，可有內因性氣管狹窄。[^1]

[^1]: 原概念筆記既有引用；本輪於 2026-09-09 再核對 [Ring–sling complex 相關來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC6435093/)。來源支持核心示意，未追加原文以外數字。

## 視覺 QA

前後位置與 LPA 在氣管食道之間正確；正常 C 形後方膜部與完整 O 形可清楚比較。左圖僅關係示意、不冒充完整血管走向或切面比例。

## 完整 imagegen prompt

```text
Create Traditional Chinese radiology infographic white/navy/teal landscape16:9. Title「Ring–sling complex」 subtitle「肺動脈吊帶＋完整氣管軟骨環」. Left panel titled「Sling：異常左肺動脈」, simple axial relational schematic rather than full heart: at top an orange trachea cross section labeled「氣管」; directly below it a transverse BLUE blood vessel labeled「LPA」; further below pink esophagus cross section labeled「食道」. Clear vertical orientation at left「前」at top「後」at bottom. All three structures separate, LPA truly BETWEEN trachea and esophagus. Text underneath「LPA 起自 RPA」「經氣管後方、食道前方至左肺門」. Right panel titled「Ring：完整軟骨環」show only two airway cross section diagrams side by side: normal teal C-shaped cartilage opening posteriorly at bottom bridged thin membrane label「正常 C 形」; complete teal O-shaped cartilage with smaller lumen label「完整 O 形」. Beneath exact「可合併內因性氣管狹窄」. Bottom banner「判讀同時看血管走向與氣道；不只評估外部壓迫」. Footer「關係示意，非實際切面比例｜待醫師覆核」. No full aortic or pulmonary vascular tree. No extra claims or tiny labels.
```

## 醫師覆核

- [ ] 文字及醫學內容
- [ ] 解剖與影像示意
- [ ] 是否需要此概念圖
