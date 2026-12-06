---
publish: false
source_concept: branchial-cleft-cyst
source_sha256: 2cf43d8ab03d8f76a6d35b7baf7a36e46d5767995c88fd022544c68d788b770f
status: image-generated-needs-physician-review
---

# 第二鰓裂囊腫

![[summary-graphics/images/remaining-bph-branchial-cleft-cyst-v1.png]]

> [!warning] 待醫師覆核
> AI 概念示意，非真實病例影像。本輪僅建立本機審核稿。

來源概念：[[concepts/branchial-cleft-cyst]]

相關題目：[[2017-057]]

## 圖中文字與來源

- 兒童／年輕成人頸側囊性腫塊，典型位於 SCM 前緣。[^1]
- 部分病例有 beak sign 伸入 ICA/ECA 之間；感染時可有 debris 或囊壁增厚。[^1]
- 成人新發囊性頸部腫塊須排除轉移淋巴結（另核對 https://pmc.ncbi.nlm.nih.gov/articles/PMC4542795/）。[^1]

[^1]: 原概念筆記既有引用；本輪於 2026-09-09 再核對 [第二鰓裂囊腫 相關來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC6377693/)。來源支持核心示意，未追加原文以外數字。

## 視覺 QA

初版誤把ICA畫成藍色已棄用；修訂後ICA/ECA均為紅色動脈分支，beak inset為非比例示意。成人轉移警語保留。需醫師覆核精密空間關係。

## 完整 imagegen prompt

```text
Scientific educational radiology concept infographic, landscape, white navy teal, clean readable Traditional Chinese. Title '第二鰓裂囊腫'. Main schematic: a thin-walled fluid-filled cyst beside the anterior border of the sternocleidomastoid, with optional small extension between ICA and ECA displayed as a separate simplified inset (no patient scan). Labels '頸側囊性腫塊' 'SCM 前緣' and inset 'Beak sign：可伸入 ICA／ECA 之間'. Three short cards '兒童或年輕成人：常為無痛腫塊'; '感染時可有 debris 或囊壁增厚'; '成人新發囊性頸部腫塊：須排除轉移淋巴結'. Footer exactly '概念示意圖｜待醫師覆核'. No other words, no logo, no slogans, no numerical statistics. Do not imply every cyst has the beak sign. Schematic anatomical relationships should be simple and coherent.

修訂：Correct top right inset: use two red ICA/ECA branches from red common carotid, cyst beak extends between them; remove blue veins. Keep rest unchanged.
```

## 醫師覆核

- [ ] 文字及醫學內容
- [ ] 解剖與影像示意
- [ ] 是否需要此概念圖
