---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - US
source_concept: fast-exam
source_sha256: 7bea1faeb3c06bacaca85c2b131ffb7a0f7f4580ea51f543d55f3e2ff278b3d3
date: 2026-09-09
---

# FAST／E-FAST：創傷床邊檢查

![[summary-graphics/images/remaining-other-fast-exam-v1.png]]

來源概念：[[concepts/fast-exam]]

> [!warning] 待醫師覆核
> AI 生成教學示意，非真實病例；本輪圖稿供本機審核。

## 圖中文字

- FAST 尋找腹腔與心包游離液體。[^1]
- 常用心包、右上腹、左上腹與骨盆視窗。[^1]
- E-FAST 加入胸部氣胸與血胸評估。[^1]
- 陰性結果不能排除所有損傷。[^1]

## 查核來源

[^1]: 本輪公開網頁摘要／段落查核（2026-09-09），未宣稱付費全文已閱讀。[來源 1](https://onlinelibrary.wiley.com/doi/10.1002/jum.16027)

## 醫師覆核提醒

不提供陽性立即開刀的單一步驟指示；流程需結合血流動力學與機轉。

## 相關題目

- [[questions/2016/2016-014]]
- [[questions/2016/2016-206]]
- [[questions/2018/2018-338]]

## 本次生成／校正提示詞

```text
Edit educational FAST infographic. Remove all six probe illustrations and replace each with simple filled circular location marker. Keep R on image left and L on image right. Use heart view marker at subxiphoid epigastrium, RUQ/LUQ lateral upper abdomen, pelvic suprapubic, chest bilateral anterior chest. Label these only approximate 掃描視窗位置示意 (not probe orientation). Preserve four informational cards exactly and footer; remove unrequested slogan at upper right. No added detailed technique.
Second correction: Precise edit ONLY pink heart window marker and its darkblue label: move BOTH downward to the epigastrium just inferior to the xiphoid between the right and left upper abdominal markers, slightly superior to them. It must not be on the sternum between breasts. All five other location dots, body outline, cards, right/left labels and footer unchanged. Rename pink label 心包視窗（劍突下）. Do not add probes.
```

## Imagegen prompt

```text
Create Traditional Chinese radiology educational schematic infographic 16:9 white/navy/teal big legible text. Title「FAST／E-FAST：創傷床邊檢查」. Exactfourcards 「FAST 尋找腹腔與心包游離液體。」 「常用心包、右上腹、左上腹與骨盆視窗。」 「E-FAST 加入胸部氣胸與血胸評估。」 「陰性結果不能排除所有損傷。」. Visual:simple front torso outline labels patientR atimageLEFT andL atimageRIGHT, 4 clearregions heartcenterleftanatomic / RUQimageLEFT / LUQimageRIGHT / suprapubiccenterlow. chestadditional symmetricmarkers. No fakefluidscan no numericalsequence.. Footer「教學概念圖｜待醫師覆核」. No unsupported extras or realisticpatientscans.
```

## 圖像讀回 QA

已視覺讀回標題、圖文對應、警語及待覆核頁腳；圖像為示意，不視為醫師核准。

## 校正紀錄摘要

探頭改為視窗位置圓點，非操作角度或精確探頭放置示範。
