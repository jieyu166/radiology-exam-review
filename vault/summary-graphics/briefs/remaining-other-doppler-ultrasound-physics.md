---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - US
  - Physics
source_concept: doppler-ultrasound-physics
source_sha256: 78eb7d681040a4e471dfa678264bbf4e1300df722ff9737980aef5ec2fbdbbf5
date: 2026-09-09
---

# Doppler 頻移：角度很重要

![[summary-graphics/images/remaining-other-doppler-ultrasound-physics-v1.png]]

來源概念：[[concepts/doppler-ultrasound-physics]]

> [!warning] 待醫師覆核
> AI 生成教學示意，非真實病例；本輪圖稿供本機審核。

## 圖中文字

- 頻移取決於發射頻率、血流速度與夾角。[^1]
- 聲束與血流垂直時，理想頻移為零。[^1]
- 量測速度需正確設定角度。[^1]
- 慢流判讀也須調整 PRF、增益與濾波。[^1]

## 查核來源

[^1]: 本輪公開網頁摘要／段落查核（2026-09-09），未宣稱付費全文已閱讀。[來源 1](https://pubmed.ncbi.nlm.nih.gov/41157819/)；[來源 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC5520338/)

## 醫師覆核提醒

提高頻率不等於所有深度偵測能力必定改善；圖刻意不作此推論。

## 相關題目

- [[questions/2017/2017-269]]

## Imagegen prompt

```text
Traditional Chinese teaching concept diagram landscape16:9 white navy teal readable sparse. Title「Doppler 頻移：角度很重要」. Cards exactly 「頻移取決於發射頻率、血流速度與夾角。」 「聲束與血流垂直時，理想頻移為零。」 「量測速度需正確設定角度。」 「慢流判讀也須調整 PRF、增益與濾波。」. Visual two simple horizontal vessels with bloodflow to right. Left beamdiagonal at45degrees intersectsflow, label 有頻移. Rightbeamvertical intersectsflow90degrees label 理想頻移為零. Explicit angle at beamflowintersection, not surface. All lines clean. Footer「教學概念圖｜待醫師覆核」. No unsupported additions.
```

## 圖像讀回 QA

已視覺讀回標題、圖文對應、警語及待覆核頁腳；圖像為示意，不視為醫師核准。

## 校正紀錄摘要

聲束與血流的角度弧改為正確夾角，非與法線夾角。
