---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - Physics
source_concept: dce-mri-perfusion
source_sha256: c53fc555b17d7ec1a98c78fc8a0ab5dea6203419dbb5dffed0669e5cfc8d92a7
date: 2026-09-09
---

# DCE-MRI：追蹤強化隨時間變化

![[summary-graphics/images/remaining-other-dce-mri-perfusion-v1.png]]

來源概念：[[concepts/dce-mri-perfusion]]

> [!warning] 待醫師覆核
> AI 生成教學示意，非真實病例；本輪圖稿供本機審核。

## 圖中文字

- 對比劑前後重複取得 T1 加權影像。[^1]
- 形成時間－訊號強度曲線。[^1]
- 反映灌流與血管通透等動力學。[^1]
- 曲線與參數須依模型和組織解讀。[^1]

## 查核來源

[^1]: 本輪公開網頁摘要／段落查核（2026-09-09），未宣稱付費全文已閱讀。[來源 1](https://arxiv.org/abs/2304.09128)；[來源 2](https://arxiv.org/abs/2405.12360)

## 醫師覆核提醒

不把Ktrans當純通透性，也不把DWI直接等同細胞密度。

## 相關題目

- [[questions/2022/2022-424]]

## 本次生成／校正提示詞

```text
Traditional Chinese educational concept infographic landscape16:9 white navyteal, bigcleartext. Title「DCE-MRI：追蹤強化隨時間變化」. Exactcards 「對比劑前後重複取得 T1 加權影像。」 「形成時間－訊號強度曲線。」 「反映灌流與血管通透等動力學。」 「曲線與參數須依模型和組織解讀。」. Visual timeline four identicalabstracttissuetiles increasingbrightness thenplateau, graph x時間y訊號強度 smoothrisepeakmilddecline labeled 曲線示意 not specificdiagnosis. No DSCsignal-dropcurve.. Footer「教學概念圖｜待醫師覆核」. No extra claims, no slogans, no fabricated patientimages.
Correction: Scientific precise edit: replace ONLY bottom left four simulated MRI images with four identical plain gray square tissue tiles, each containing a central circle. No organ or patient appearance. Timepoint 1 circle dark gray, timepoint 2 medium-light gray, timepoint 3 brightest white, timepoint 4 slightly darker than timepoint 3 but brighter than timepoint 2. This must match right curve with peak then mild decrease. Add small text 訊號變化示意 above tiles. Preserve timeline labels, graph, top cards and footer exactly.
```

## Imagegen prompt

```text
Traditional Chinese educational concept infographic landscape16:9 white navyteal, bigcleartext. Title「DCE-MRI：追蹤強化隨時間變化」. Exactcards 「對比劑前後重複取得 T1 加權影像。」 「形成時間－訊號強度曲線。」 「反映灌流與血管通透等動力學。」 「曲線與參數須依模型和組織解讀。」. Visual timeline four identicalabstracttissuetiles increasingbrightness thenplateau, graph x時間y訊號強度 smoothrisepeakmilddecline labeled 曲線示意 not specificdiagnosis. No DSCsignal-dropcurve.. Footer「教學概念圖｜待醫師覆核」. No extra claims, no slogans, no fabricated patientimages.
```

## 圖像讀回 QA

已視覺讀回標題、圖文對應、警語及待覆核頁腳；圖像為示意，不視為醫師核准。
