---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - Physics
source_concept: ct-attenuation-hounsfield-units
source_sha256: 69504b648d634ea4407594e05326fb9c4e4e6433f5d9b9b4fb7e3ff724bd4b60
date: 2026-09-09
---

# CT 值：Hounsfield units

![[summary-graphics/images/remaining-other-ct-attenuation-hounsfield-units-v1.png]]

來源概念：[[concepts/ct-attenuation-hounsfield-units]]

> [!warning] 待醫師覆核
> AI 生成教學示意，非真實病例；本輪圖稿供本機審核。

## 圖中文字

- CT 重建的是 X 光衰減分布。[^1]
- 水：0 HU。[^1]
- 空氣：−1000 HU。[^1]
- HU 受物質與光子能量影響，不等於物理密度。[^1]

## 查核來源

[^1]: 本輪公開網頁摘要／段落查核（2026-09-09），未宣稱付費全文已閱讀。[來源 1](https://pub.iaea.org/MTCD/Publications/PDF/Pub1557_web.pdf)

## 醫師覆核提醒

不加入固定脂肪/血液/骨HU範圍；保留衰減與密度之區別。

## 相關題目

- [[questions/2020/2020-307]]
- [[questions/2021/2021-107]]
- [[questions/2022/2022-297]]
- [[questions/2022/2022-351]]
- [[questions/2022/2022-405]]

## Imagegen prompt

```text
Create clear Traditional Chinese scientific educational concept infographic 16:9 landscape white/navy/teal, 4 concise cards, large title「CT 值：Hounsfield units」. Exact card text 「CT 重建的是 X 光衰減分布。」 「水：0 HU。」 「空氣：−1000 HU。」 「HU 受物質與光子能量影響，不等於物理密度。」 Visualization: simple grayscale scale with air dark swatch at -1000 and water gray swatch at0; brighter high attenuation unlabeled numerical endpoint. A water bottle and air bubble illustrative icons. No invented HU for other tissues. Footer exact「教學概念圖｜待醫師覆核」. No extra assertions or percentages/formula. Use schematic diagrams, no decorative English slogans.
```

## 圖像讀回 QA

已視覺讀回標題、圖文對應、警語及待覆核頁腳；圖像為示意，不視為醫師核准。
