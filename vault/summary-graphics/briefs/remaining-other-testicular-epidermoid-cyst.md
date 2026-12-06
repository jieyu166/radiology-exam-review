---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - US
source_concept: testicular-epidermoid-cyst
source_sha256: 732bff8984156cb1d09f4faacfda305ffb9a45aa2172120a2b5648c32ca2d1ff
date: 2026-09-09
---

# 睪丸表皮樣囊腫

![[summary-graphics/images/remaining-other-testicular-epidermoid-cyst-v1.png]]

來源概念：[[concepts/testicular-epidermoid-cyst]]

> [!warning] 待醫師覆核
> AI 生成教學示意，非真實病例；本輪圖稿供本機審核。

## 圖中文字

- 邊界清楚的睪丸內病灶，可見 onion-ring 同心層狀回音。[^1]
- 典型病灶內 Doppler 無血流。[^1]
- 影像可提示診斷，仍需結合臨床及病理；無血流不等於必然良性。[^1]

## 查核來源

[^1]: 本輪公開網頁摘要／段落查核（2026-09-09），未宣稱付費全文已閱讀。[來源 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC6561757/)；[來源 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC3921748/)

## 醫師覆核提醒

原筆記『唯一可保留睪丸的良性腫塊』過度絕對，未採入圖；『非真正囊腫／畸胎樣』分類措辭亦未採用。原筆記保留，請醫師覆核。

## 相關題目

- [[questions/2017/2017-111]]

## Imagegen prompt

```text
Use case: scientific-educational. Create a polished Traditional Chinese radiology Summary infographic, landscape 16:9, navy title, teal accents, white background, large legible labels, sparse text. Title exactly「睪丸表皮樣囊腫」subtitle「Testicular epidermoid cyst」. Central schematic (not real patient ultrasound): oval testis with small well-defined round intratesticular lesion showing concentric alternating light/dark onion rings; label「Onion-ring：層狀角質」. Right smaller paired Doppler schematic clearly no color inside lesion while surrounding testis has a few red/blue flow dots, label「病灶內無血流」. Three short cards exact text「邊界清楚，圓形病灶」「典型呈同心層狀回音」「影像提示診斷，仍需臨床與病理確認」. Bottom caution exact「無血流不等於必然良性；非典型病灶仍需鑑別」. Footer exact「教學示意圖｜待醫師覆核」. Accuracy constraints: no assertion this is the only benign testicular tumor, no surgery recommendation, no invented numerical incidence, no diagnostic certainty, no fake real radiology scan. All artwork must be clean labeled conceptual drawings, minimal balanced composition. Source basis: published Testicular epidermoid cysts reevaluation PMC6561757 and PMC3921748.

```

## 圖像讀回 QA

已視覺讀回標題、圖文對應、警語及待覆核頁腳；圖像為示意，不視為醫師核准。
首版錯把 Doppler 顏色對應動靜脈，已修正為相對探頭血流方向；補回待覆核頁腳後選用。
