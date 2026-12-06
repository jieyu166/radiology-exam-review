---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-23
source_concept: double-contrast-barium-study
source_sha256: 831af8a5e763d61bb2581030fe7e1f9e640d0e27adccb9827648276c2e4062bc
generation_method: builtin-imagegen
---

# 雙重對比：鋇劑與氣體分工

![[summary-graphics/images/batch40-20260923-double-contrast-barium-study-v1.png]]

來源與考題：[[concepts/double-contrast-barium-study]]
圖片管理：[[summary-graphics/assets/asset-f5686d03fc89731d]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

鋇劑薄層勾勒黏膜、氣體撐開管腔，圖文一致。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: Morgan M, Silverstone L. **Double contrast barium enema technique**. Reference article, Radiopaedia.org（rID 58932，Accessed 5 Jul 2026）。https://doi.org/10.53347/rID-58932 ——「Double contrast」指以硫酸鋇（少數用水溶性碘劑）之正性對比，搭配氣體（空氣／CO₂）之負性對比同時成像；與 single contrast 之僅用正性鋇劑相對。
[^2]: Rubesin SE, Levine MS, Laufer I, Herlinger H. **Double-Contrast Barium Enema Examination Technique**. *Radiology* 2000;215(3):661–671. https://doi.org/10.1148/radiology.215.3.r00jn36642 （Tier-1 技術回顧）——影像藉操作病人、鋇池與灌入氣量而成；判讀分析管腔輪廓、barium-coated en face 黏膜面與鋇池三面向；需高密度低黏度鋇劑薄層黏附；CO₂ 較空氣快吸收、不適較少但後段易撐脹不足；適當撐脹以 interhaustral folds 拉直、teniae 相距 2–3 cm 為準。

## 精確生成提示詞

```text
Use case scientific-educational. ONE landscape 16:9 Traditional Chinese medical teaching infographic. White background navy titles teal accents, large readable labels with ample spacing. Title「雙重對比：鋇劑與氣體分工」. Generic hollow GI tube cutaway distended darkaircavity thin whitebarium coating mucosal folds. Two labeled arrows「鋇劑：薄層勾勒黏膜」「氣體：撐開管腔」. Bottom「一個描邊，一個撐開；雙重對比不是兩次曝光。」. STRICT: only specified claims. No invented anatomy, extra text, treatment algorithm or thresholds. All visuals labelled schematics, no simulated patient scans. Footer MUST exactly「教學示意圖｜待醫師覆核」visible with margin.
```

## 圖像修正提示詞

```text
本圖無額外編輯提示詞。
```
