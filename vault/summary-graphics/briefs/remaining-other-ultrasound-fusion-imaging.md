---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - US
source_concept: ultrasound-fusion-imaging
source_sha256: e882658f416da06259e0ff0562eec136d9e42c4c971940d6e9a83f4d0bc80476
date: 2026-09-09
---

# US 融合影像：即時影像與 CT／MRI 對位

![[summary-graphics/images/remaining-other-ultrasound-fusion-imaging-v1.png]]

來源概念：[[concepts/ultrasound-fusion-imaging]]

> [!warning] 待醫師覆核
> AI 生成教學示意，非真實病例；本輪圖稿供本機審核。

## 圖中文字

- 將既有 CT／MRI 與即時 US 對位。[^1]
- 利用血管分叉等解剖標記確認。[^1]
- 可協助定位 US 不明顯的病灶。[^1]
- 呼吸與探頭壓力可能造成對位誤差。[^1]

## 查核來源

[^1]: 本輪公開網頁摘要／段落查核（2026-09-09），未宣稱付費全文已閱讀。[來源 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC4176112/)；[來源 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC6342754/)

## 醫師覆核提醒

不沿用MRI一定比CT準或US影像永遠不動等跨平台絕對說法。

## 相關題目

- [[questions/2019/2019-249]]

## Imagegen prompt

```text
Traditional Chinese radiology educational concept diagram16:9 white/navy/teal large readable type. Title「US 融合影像：即時影像與 CT／MRI 對位」. Exact text cards 「將既有 CT／MRI 與即時 US 對位。」 「利用血管分叉等解剖標記確認。」 「可協助定位 US 不明顯的病灶。」 「呼吸與探頭壓力可能造成對位誤差。」. Visual: two simple schematicliveroutlines with same vascularYlandmark and targetdot: CT/MRI storedleft, realtimeUSright, then alignedoverlay in middle. Bottom mismatch diagram breathing movesoutlines. Allschematic flat no realisticCT.. Footer「教學概念圖｜待醫師覆核」. No additional clinical claims.
```

## 圖像讀回 QA

已視覺讀回標題、圖文對應、警語及待覆核頁腳；圖像為示意，不視為醫師核准。

## 校正紀錄摘要

CT/MRI 與即時 US 箭頭均指向融合結果，右欄亂字改成即時 US。
