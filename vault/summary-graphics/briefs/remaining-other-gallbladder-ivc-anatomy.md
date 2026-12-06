---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - US
  - ABD
source_concept: gallbladder-ivc-anatomy
source_sha256: 6fc1addc9e131d97676e377d90227a38bd05f957468ce993ffc1ca4d8fcb1065
date: 2026-09-09
---

# Cantlie plane：膽囊窩到 IVC

![[summary-graphics/images/remaining-other-gallbladder-ivc-anatomy-v1.png]]

來源概念：[[concepts/gallbladder-ivc-anatomy]]

> [!warning] 待醫師覆核
> AI 生成教學示意，非真實病例；本輪圖稿供本機審核。

## 圖中文字

- 假想平面連接膽囊窩與 IVC。[^1]
- 用來區分功能性右肝與左肝。[^1]
- 中肝靜脈是重要分界標記。[^1]
- 超音波須配合切面確認位置。[^1]

## 查核來源

[^1]: 本輪公開網頁摘要／段落查核（2026-09-09），未宣稱付費全文已閱讀。[來源 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC2826664/)；[來源 2](https://ncbi.nlm.nih.gov/books/NBK569802/?report=printable)

## 醫師覆核提醒

不沿用膽囊隨體位移動等說法；mainlobarfissure超音波高回音線與功能分界勿混成同一條血管。

## 相關題目

- [[questions/2017/2017-268]]

## Imagegen prompt

```text
Create Traditional Chinese radiology educational schematic infographic 16:9 white/navy/teal big legible text. Title「Cantlie plane：膽囊窩到 IVC」. Exactfourcards 「假想平面連接膽囊窩與 IVC。」 「用來區分功能性右肝與左肝。」 「中肝靜脈是重要分界標記。」 「超音波須配合切面確認位置。」. Visual:flat superior liverdiagram with biggerpatientrightlobe onimageLEFT smallerleftlobeimageRIGHT, posteriorIVCbluecircleTOP, gallbladdergreenoval anteriorBOTTOM atboundary, dashedplane connectingtwo with MHVblue adjacent line endingIVC. PatientR/L explicit, anteriorbottom posteriorTOP. No extrahepaticvessels.. Footer「教學概念圖｜待醫師覆核」. No unsupported extras or realisticpatientscans.
```

## 圖像讀回 QA

已視覺讀回標題、圖文對應、警語及待覆核頁腳；圖像為示意，不視為醫師核准。
