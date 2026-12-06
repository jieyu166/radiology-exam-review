---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - US
  - H&N
source_concept: thyroid-nodule-us
source_sha256: 5abbcb81fad33c510d4f1ab68057ba7cfcc16c0716fd473f6b7f1ada8a6903d5
date: 2026-09-09
---

# 甲狀腺結節 US：可疑形態線索

![[summary-graphics/images/remaining-other-thyroid-nodule-us-v1.png]]

來源概念：[[concepts/thyroid-nodule-us]]

> [!warning] 待醫師覆核
> AI 生成教學示意，非真實病例；本輪圖稿供本機審核。

## 圖中文字

- 明顯低回音。[^1]
- 橫切面 taller-than-wide。[^1]
- 不規則邊緣或點狀高回音。[^1]
- 需依完整 TI-RADS 與大小綜合評估。[^1]

## 查核來源

[^1]: 本輪公開網頁摘要／段落查核（2026-09-09），未宣稱付費全文已閱讀。[來源 1](https://www.acr.org/-/media/ACR/Files/RADS/TI-RADS/ACR-TI-RADS-Atlas.pdf)

## 醫師覆核提醒

圖非完整計分表，不單憑一徵象決定FNA；點狀高回音不全部等同微鈣化。

## 相關題目

- [[questions/2016/2016-191]]
- [[questions/2017/2017-216]]
- [[questions/2018/2018-341]]
- [[questions/2020/2020-211]]

## 本次生成／校正提示詞

```text
Edit target infographic only first column and add small 示意非真實影像 beneath each simulated US image. First-column title change 明顯低回音 to 低回音 (delete 明顯). First bottom sentence exact 結節回音低於周圍甲狀腺組織。 This represents hypoechoic, NOT markedly hypoechoic; do not mention markedly anywhere. Keep other columns including taller-than-wide dimensions, irregular margins, TI-RADS warning unchanged, preserve footer.
```

## Imagegen prompt

```text
Create Traditional Chinese radiology educational schematic infographic 16:9 white/navy/teal big legible text. Title「甲狀腺結節 US：可疑形態線索」. Exactfourcards 「明顯低回音。」 「橫切面 taller-than-wide。」 「不規則邊緣或點狀高回音。」 「需依完整 TI-RADS 與大小綜合評估。」. Visual:three FLAT grayscale nodulecartoons rectangularpanels first verydark nodule relativebackground, second verticaloval APheightGREATERhorizontalwidth labelled 橫切面, third irregularnodule withtinywhitespots. Clearly示意 notpatientUS. No pointscore/size thresholds.. Footer「教學概念圖｜待醫師覆核」. No unsupported extras or realisticpatientscans.
```

## 圖像讀回 QA

已視覺讀回標題、圖文對應、警語及待覆核頁腳；圖像為示意，不視為醫師核准。

## 校正紀錄摘要

圖改為低回音與正常甲狀腺比較；不稱明顯低回音。明顯低回音應依正確肌肉參照判讀。
