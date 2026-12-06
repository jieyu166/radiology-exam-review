---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-25
source_concept: dandy-walker-malformation
source_sha256: beb654dd5362fe1e5ac478733d00421bfe527880b82ae968601995ee14ba1f8d
generation_method: builtin-imagegen
---

# Dandy–Walker malformation

![[summary-graphics/images/batch20-20260925-dandy-walker-malformation-v1.png]]

來源筆記：[[concepts/dandy-walker-malformation]]

圖片管理：[[summary-graphics/assets/asset-67c6a8f9b06549e6]]

相關題目：請由 [[concepts/dandy-walker-malformation]] 底部考題查詢查看。

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；不是醫師核准版本，尚未公開。

## 圖像讀回與覆核重點

已移除初稿多餘的小腦組織；保留單一發育不全蚓部與後顱窩 CSF 示意，蚓部旋轉角度與第四腦室連通需醫師確認。

## 內容取捨

僅呈原文核心影像特徵；不引用過高巨頭比例、最常見說法或簡化所有鑑別預後。

## 來源紀錄

以下保留原概念筆記的引用以供回查；本輪未重新驗證全部醫學主張，原有查證日期與全文閱讀紀錄不代表本輪重新查證。

[^1]: 2019 交換考詳解；RadioGraphics 2015;35:200-220。

## 精確生成提示詞

```text
Use case: scientific-educational. Create ONE polished landscape 16:9 medical Summary infographic for a Traditional Chinese radiology Obsidian vault. White background, navy/teal headings, restrained coral pathological highlights, large crisp Traditional Chinese typography with English medical labels. Attractive anatomically meaningful illustrations occupy at least half; concise text panels. It is a teaching SCHEMATIC, NOT a real scan or diagnosis. No invented facts, statistics, references or extra text. All labels exactly as supplied; no numbered citations. Include small but clearly readable footer verbatim: 「教學示意｜待醫師覆核」. Title verbatim: Dandy–Walker malformation. Composition: Large elegant sagittal brain posteriorfossa schematic comparing normal at left and DWM at right. Show small rotatedupvermis, expanded4thventricle continuouswithretrocerebellarCSF space, brainstem preserved. No percentages.. Text verbatim (one phrase per panel; bars separate labels): 核心：小腦蚓部發育不全|第四腦室呈囊狀擴大|矢狀面 MRI：看蚓部、第四腦室與天幕|同時評估水腦與其他中線異常|勿只憑『後顱窩有囊腫』就診斷. Only clearly drawn medical illustrations; no photorealistic synthetic scans. No extra labels.
```

## 修正提示詞

```text

Make only this focused anatomical correction: in the abnormal RIGHT sagittal brain image remove the isolated extra triangular piece of cerebellar tissue floating high at the back of the posterior fossa (near x66%,y53%). Replace that extra isolated tissue with the same contiguous blue CSF space. Keep the single small vermian remnant beside the brainstem, with upwardrotation, fourthventricle enlarged and opening into posteriorCSF space. Preserve normal LEFT image, all text, footer, layout.
```
