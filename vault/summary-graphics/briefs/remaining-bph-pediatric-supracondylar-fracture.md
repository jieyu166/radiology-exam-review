---
publish: false
source_concept: pediatric-supracondylar-fracture
source_sha256: 46953736bf303fb0222585ffb824b93d1da9914a1fdf7b04ed46e741246b621c
status: image-generated-needs-physician-review
---

# 兒童肘部骨折：髁上 vs 外髁

![[summary-graphics/images/remaining-bph-pediatric-supracondylar-fracture-v1.png]]

> [!warning] 待醫師覆核
> AI 概念示意，非真實病例影像。本輪僅建立本機審核稿。

來源概念：[[concepts/pediatric-supracondylar-fracture]]

相關題目：[[2022-374]]

## 圖中文字與來源

- 髁上骨折最常見，評估脂肪墊與前肱骨線時考慮年齡與側位品質。[^1]
- 外髁骨折可進入關節，軟骨成分使 X 光低估範圍，斜位有助判讀。[^1]
- 另核對 Royal Children’s Hospital 的兩種骨折臨床指引；本圖不涵蓋分型處置。[^1]

[^1]: 原概念筆記既有引用；本輪於 2026-09-09 再核對 [兒童肘部骨折：髁上 vs 外髁 相關來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC5337779/)。來源支持核心示意，未追加原文以外數字。

## 視覺 QA

初版外側標記落在滑車樣結構且骨折軟骨延伸不清楚，已用 imagegen 改為外側圓形肱骨小頭、紅虛線延伸至關節面。髁上線位於關節上方；文字及頁腳可讀。此圖為簡化位置DDx、不作 AHL 實測示範。

## 完整 imagegen prompt

```text
Traditional Chinese pediatric radiology infographic landscape16:9 white/navy/teal title「兒童肘部骨折：髁上 vs 外髁」. Two columns. Left heading「髁上骨折 Supracondylar」with simple distal humerus frontal conceptual drawing: fracture line traverses metaphysis ABOVE both condyles, never extends into articular surface. Label「關節上方」. Three short text cards「兒童最常見肘部骨折」「注意脂肪墊徵與前肱骨線」「前肱骨線須考量年齡及側位品質」. Right heading「外髁骨折 Lateral condyle」with simple matching distal humerus frontal drawing, lateral side explicitly labeled「外側」, fracture line from lateral metaphysis through pale blue cartilage into joint, small bony fragment but larger cartilage portion delineated dotted line. Label「軟骨成分不易在 X 光顯現」. Three text cards「關節內骨折」「小骨片可能低估範圍」「斜位有助顯示移位」. Draw no radius/ulna, only distal humerus, no Gartland or Salter Harris classification. Bottom banner「找不到明顯骨折線仍須看間接徵象；同步注意神經血管狀態」 footer「骨折位置示意，非真實 X 光｜待醫師覆核」. Large readable text, anatomically clear distinct fracture sites.

Edit prompt:
Correct ONLY the right-column bone anatomy: make the lateral CAPITELLUM a single smooth ROUND articular knob on screen RIGHT, and the medial TROCHLEA a spool-shaped articular surface screen LEFT. Existing 外側 label remains screen right. Show fracture starting lateral metaphysis above round capitellum and continuing obliquely THROUGH the pale blue unossified cartilage to the inferior articular surface just medial to the capitellum. Use continuous red dashed line through cartilage so intra-articular extension is unmistakable; remove old confusing blue dotted blob. Keep cartilage area light blue with label 軟骨成分不易在 X 光顯現. Also replace irrelevant chest X-ray icon in left column with generic magnifying glass and remove both top corner slogans and child cartoon. Preserve all other exact text, layout and footer.
```

## 醫師覆核

- [ ] 文字及醫學內容
- [ ] 解剖與影像示意
- [ ] 是否需要此概念圖

## 共用來源概念

- [[concepts/pediatric-lateral-condyle-fracture]]：[[2022-375]]
