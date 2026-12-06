---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-25
source_concept: craniosynostosis-suture-fusion
source_sha256: 629459ce2356cdb7ff32a5c2cb3ac8b4ee122cd954e1c60644e1f9c55aae609a
generation_method: builtin-imagegen
---

# 顱縫早閉｜縫線對應頭型

![[summary-graphics/images/batch20b-20260925-craniosynostosis-suture-fusion-v1.png]]

來源筆記：[[concepts/craniosynostosis-suture-fusion]]

圖片管理：[[summary-graphics/assets/asset-1969fdf23537d48c]]

相關題目：[[questions/2021/2021-209|2021-209]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；不是醫師核准版本，尚未公開。

## 圖像讀回與覆核重點

已修正左圖將額縫誤塗為矢狀縫的上色。頭型變形幅度及前部斜頭形態仍需醫師覆核。

## 內容取捨

範圍限四種常見配對；優先覆核縫線位置及頭型。

## 來源紀錄

以下保留原概念筆記的引用以供回查；本輪未重新驗證全部醫學主張，原有查證日期與全文閱讀紀錄不代表本輪重新查證。

[^1]: **Radiopaedia（公開）**：*Craniosynostosis*. rID-1179（DOI [10.53347/rID-1179](https://doi.org/10.53347/rID-1179)），https://radiopaedia.org/articles/craniosynostosis （accessed 2026-07-10）。生長受限垂直於受累縫；1/2000–2500、男:女 3:1、8% 症候群；分型：brachycephaly（bicoronal±bilambdoid）、scaphocephaly/dolichocephaly（sagittal，最常見）、plagiocephaly（單側 coronal→frontal；單側 lambdoid→occipital）、trigonocephaly（metopic）、pachycephaly（lambdoid）、oxycephaly（矢+冠+人字）、cloverleaf、harlequin eye（同側 coronal）、progressive postnatal pansynostosis；CT 低劑量3D 為最佳、US 可篩檢。
[^2]: **Tier 1（RadioGraphics）**：Glass RB, Fernbach SK, Norton KI, et al. *The Infant Skull: A Vault of Information.* RadioGraphics. 2004;24(2):507-22. [DOI](https://doi.org/10.1148/rg.242035105)（PMID 15026597，據 Radiopaedia 參考書目，accessed 2026-07-10）。佐證嬰兒顱骨縫線正常發育與顱縫早閉之影像評估；另 AJR Benson ML et al. *Primary craniosynostosis: imaging features.* AJR 1996;166(3):697-703 描述各縫早閉之影像特徵。

## 精確生成提示詞

```text
Create ONE polished landscape 1536x1024 Traditional Chinese Taiwan radiology teaching Summary infographic. White background, navy title, teal accents, clear textbook-style anatomical ILLUSTRATIONS, restrained orange pathological highlights, spacious readable typography. NOT a photograph, NOT simulated diagnostic CT/MRI/US images. No invented facts, no decorative nonsensical labels, no citations to unread websites. Use only the specified medical text. Footer exact「AI 教學示意｜待醫師覆核」. Title「顱縫早閉｜縫線對應頭型」. Four top-view skull cartoons, anterior clearly top: sagittal fused long narrow scaphocephaly; metopic fused triangular forehead; unilateral coronal fused asymmetric anterior plagiocephaly; bilateral coronal fused short broad brachycephaly. Text「矢狀縫 → 舟狀長頭」「額縫 → 三角頭」「單側冠狀縫 → 前部斜頭」「雙側冠狀縫 → 短頭」. Highlight fused sutures orange and other sutures gray; legend「橘線：早閉縫線」.
```

## 修正提示詞

```text
Correct ONLY leftmost skull highlight: sagittal suture orange must start at bregma where coronal suture intersects center, and end at lambda posteriorly. Its current orange extension anterior to coronal suture is metopic and MUST be gray. Make second skull forehead more triangular and third skull asymmetric anterior flattening ipsilateral fused coronal. Preserve all text.
```
