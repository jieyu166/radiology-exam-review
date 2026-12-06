---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-25
source_concept: persistent-stapedial-artery
source_sha256: ba4e56abd82ea47bf19bbb2977c6d9c86a7cac308b44a3997f1b4f2d7523722f
generation_method: builtin-imagegen
---

# 持續性鐙動脈｜中耳血管變異

![[summary-graphics/images/batch20b-20260925-persistent-stapedial-artery-v1.png]]

來源筆記：[[concepts/persistent-stapedial-artery]]

圖片管理：[[summary-graphics/assets/asset-b6d2b34c2c406173]]

相關題目：[[questions/2020/2020-287|2020-287]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；不是醫師核准版本，尚未公開。

## 圖像讀回與覆核重點

已修正 PSA 在鐙骨窗附近路徑，仍為簡化圖；請優先覆核完整血管連續性、鐙骨及顏面神經管關係。

## 內容取捨

不納入罕見症候群列表；優先覆核細小血管路徑。

## 來源紀錄

以下保留原概念筆記的引用以供回查；本輪未重新驗證全部醫學主張，原有查證日期與全文閱讀紀錄不代表本輪重新查證。

[^1]: **Tier 1** Winegar BA, Harnsberger HR, Chapman PR. *Persistent Stapedial Artery*（Head and Neck, Temporal Bone, Dx）. STATdx，last updated 2025-07-15. Elsevier（實際查證 accessed 2026-07-03，15 references）：胚胎鐙動脈（正常第 10 週退化）未退化之罕見變異（0.02–0.48%）；**診斷組合＝棘孔缺如＋前鼓室 CNVII 管擴大**；走行岬部→鐙骨閉孔→CNVII 管→前出成 MMA、CTA 近端 MMA 缺如；N sign／3-eyed snail sign；常雙側、常合併 aberrant ICA（及 trisomy/Paget/otosclerosis/NF/PHACE）；多無症狀、可搏動性耳鳴/傳導性聽損；手術前辨識重要（限制鐙骨暴露/出血）；不處理為佳。
[^2]: 官方 2020 詳解（題目所引）；原引 Thiers FA, Sakai O, Poe DS 等. *Persistent Stapedial Artery: CT Findings*. AJNR 2000;21:1551-4——PSA 可致傳導性聽損/搏動性耳鳴、可單獨或合併 aberrant ICA、**PSA 病例無 foramen spinosum（因 MMA 血流改道），與 vidian canal 無關**，已由 [^1] STATdx 一手來源查核並補強走行、徵象與 DDx。

## 精確生成提示詞

```text
Create ONE polished landscape 1536x1024 Traditional Chinese Taiwan radiology teaching Summary infographic. White background, navy title, teal accents, clear textbook-style anatomical ILLUSTRATIONS, restrained orange pathological highlights, spacious readable typography. NOT a photograph, NOT simulated diagnostic CT/MRI/US images. No invented facts, no decorative nonsensical labels, no citations to unread websites. Use only the specified medical text. Footer exact「AI 教學示意｜待醫師覆核」. Title「持續性鐙動脈｜中耳血管變異」. Simplified middle ear anatomy diagram with ICA branch through stapes obturator foramen toward facial canal and MMA, clean labels ICA PSA MMA stapes. Separate bony canal icons「棘孔缺如」「前鼓室段顏面神經管擴大」. Text「可無症狀；亦可有搏動性耳鳴或傳導性聽損」「不是 vidian canal 缺如」.
```

## 修正提示詞

```text
Correct the red PSA vessel at stapes: it must pass THROUGH THE CENTRAL OPEN SPACE BETWEEN THE TWO STAPES CRURA, not across the top/head of stapes. Stapes label remains on bone. Red artery then continues toward facial canal and MMA. Make the stapes open space slightly larger to visibly show the artery through it. Preserve all text and other content.
```
