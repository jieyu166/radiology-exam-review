---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - US
  - Physics
source_concept: ultrasound-image-orientation
source_sha256: a0b8c2886d846d29100dbb0201a71912457faaceb545b6b190ca0f2431d1c991
date: 2026-09-09
---

# 超音波方向：先確認 marker

![[summary-graphics/images/remaining-other-ultrasound-image-orientation-v1.png]]

來源概念：[[concepts/ultrasound-image-orientation]]

> [!warning] 待醫師覆核
> AI 生成教學示意，非真實病例；本輪圖稿供本機審核。

## 圖中文字

- 探頭 marker 對應螢幕上的方向標記。[^1]
- 一般腹部縱切：marker 朝頭側。[^1]
- 一般腹部橫切：marker 朝病人右側。[^1]
- 螢幕上方較淺，下方較深。[^1]

## 查核來源

[^1]: 本輪公開網頁摘要／段落查核（2026-09-09），未宣稱付費全文已閱讀。[來源 1](https://www.acepnow.com/article/dynamic-ultrasound-guided-peripheral-intravenous-line-placement/2/)

## 醫師覆核提醒

不同專科與機器可反轉顯示；原筆記『永遠左側』不採用。以一般腹部顯示為例，操作仍需確認。

## 相關題目

- [[questions/2016/2016-228]]

## Imagegen prompt

```text
Traditional Chinese teaching concept diagram landscape16:9 white navy teal readable sparse. Title「超音波方向：先確認 marker」. Cards exactly 「探頭 marker 對應螢幕上的方向標記。」 「一般腹部縱切：marker 朝頭側。」 「一般腹部橫切：marker 朝病人右側。」 「螢幕上方較淺，下方較深。」. Visual probeoutlinewithteal dotonleft connected to screenteal dot upperleft, depthdownarrow shallowtop deepbottom. Two textcards longitudinalmarker head and transversemarkerpatientright. Do notdrawcomplexbodyorientation thatcouldinvert. Footeradditional「方向可依設定改變，掃描前先確認」. Footer「教學概念圖｜待醫師覆核」. No unsupported additions.
```

## 圖像讀回 QA

已視覺讀回標題、圖文對應、警語及待覆核頁腳；圖像為示意，不視為醫師核准。

## 校正紀錄摘要

移除互相矛盾的探頭位置示意，改成 marker 與畫面方向文字箭頭。
