---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - US
  - ABD
source_concept: portal-vein-doppler
source_sha256: 839d9f5744eb9f18905bc360c4bf37d3eefbbeab6762e58acaa004e0db8a3a98
date: 2026-09-09
---

# 門靜脈 Doppler：先看是否流向肝臟

![[summary-graphics/images/remaining-other-portal-vein-doppler-v1.png]]

來源概念：[[concepts/portal-vein-doppler]]

> [!warning] 待醫師覆核
> AI 生成教學示意，非真實病例；本輪圖稿供本機審核。

## 圖中文字

- 正常血流為 hepatopetal：流向肝臟。[^1]
- 波形通常持續，伴輕微起伏。[^1]
- 顯著搏動或逆流須結合臨床判讀。[^1]
- 基線上下與顏色受探頭方向及設定影響。[^1]

## 查核來源

[^1]: 本輪公開網頁摘要／段落查核（2026-09-09），未宣稱付費全文已閱讀。[來源 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC9190062/)；[來源 2](https://www.ncbi.nlm.nih.gov/books/NBK567725/)

## 醫師覆核提醒

原筆記稱正常非continuous與必定基線上方過度簡化；圖修正並不使用原PI>0.5數值。

## 相關題目

- [[questions/2019/2019-149]]

## Imagegen prompt

```text
Traditional Chinese radiology educational concept diagram16:9 white/navy/teal large readable type. Title「門靜脈 Doppler：先看是否流向肝臟」. Exact text cards 「正常血流為 hepatopetal：流向肝臟。」 「波形通常持續，伴輕微起伏。」 「顯著搏動或逆流須結合臨床判讀。」 「基線上下與顏色受探頭方向及設定影響。」. Visual: simpleliveroutlineRIGHT portalveinfromLEFT clear arrowRIGHTinto liver labelled hepatopetal. Beneath abstractgentlecontinuous spectralbandabove baseline illustrative withnote 波形方向依設定. No arterialpeaks no triphasic.. Footer「教學概念圖｜待醫師覆核」. No additional clinical claims.
```

## 圖像讀回 QA

已視覺讀回標題、圖文對應、警語及待覆核頁腳；圖像為示意，不視為醫師核准。

## 校正紀錄摘要

移除不可靠數值座標，保留連續波動示意與流向肝臟的箭頭。
