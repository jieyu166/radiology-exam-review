---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-24
source_concept: xenon-ct-perfusion
source_sha256: b6db5104d0127d9c16558bf444c2d877b34b7b6aa7e247306076f3ce971d21ec
generation_method: builtin-imagegen
---

# Xenon CT：從吸入示蹤到腦血流

![[summary-graphics/images/batch40-20260924-xenon-ct-perfusion-v1.png]]

來源與考題：[[concepts/xenon-ct-perfusion]]
圖片管理：[[summary-graphics/assets/asset-d6d11232fb693464]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

讀回確認氙氣混合吸入、肺血流、腦部 CT 變化與 CBF 估計流程；無濃度或操作方案。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: *Neurosurg Clin N Am*. 1996 Oct;7(4):605-16（2018 交換考題詳解 p.60 引用；Tier 2）。Xe/CT 吸入標準為氙氣與氧氣混合（常見比例約 28%氙+40%氧+32%室內空氣）；氙為快速擴散惰性氣體，不需動脈導管取樣；用於定量腦血流、缺血範圍、側枝循環與腦血管儲備評估。

## 精確生成提示詞

```text
Create one professional Traditional Chinese radiology teaching Summary infographic, 16:9 landscape, opaque white background, navy headings and teal accents, large legible text, generous margins. Use clean conceptual illustrations, not fake patient scans. Do not add clinical claims, citations, invented source names, numerical thresholds or decorative molecular structures. Title exactly「Xenon CT：從吸入示蹤到腦血流」. Content and visual specification: Abstractflow「氙氣混合吸入 → 肺部／血流 → 腦部 CT 變化 → CBF 估計」. Usemask lung bloodstream brainheatmapicons clearlyschematic. Bottom「功能性灌注方法示意；不提供吸入濃度或操作方案。」No percentages orreversibletissueclaims. Footer exactly「教學示意圖｜待醫師覆核」. All anatomy schematics must be simplified and accurate; prefer relationship diagrams to uncertain realistic anatomy.
```

## 圖像修正提示詞

```text
本圖無額外編輯提示詞。
```
