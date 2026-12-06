---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-25
source_concept: tibial-plateau-fracture-classification
source_sha256: 85ba3ecbdfa0b9d86d38d980483c92b5d3fa6d5461311a7868435a70f443cb12
generation_method: builtin-imagegen
---

# 脛骨平台骨折｜三柱觀點

![[summary-graphics/images/batch20b-20260925-tibial-plateau-fracture-classification-v1.png]]

來源筆記：[[concepts/tibial-plateau-fracture-classification]]

圖片管理：[[summary-graphics/assets/asset-d0f75a3ac657ceb3]]

相關題目：[[questions/2021/2021-204|2021-204]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；不是醫師核准版本，尚未公開。

## 圖像讀回與覆核重點

已標示分區概念示意；三柱分界與 2／3 柱骨塊僅概念，請對照 CT 定義覆核。

## 內容取捨

不畫精準 O/A/B/C/D 柱界，不提供固定手術方案或過度一對一 Schatzker 對應。

## 來源紀錄

以下保留原概念筆記的引用以供回查；本輪未重新驗證全部醫學主張，原有查證日期與全文閱讀紀錄不代表本輪重新查證。

[^1]: **Tier 1** Bryson WN, Fischer EJ, Jennings JW, Hillen TJ, Friedman MV, Baker JC. *Three-Column Classification System for Tibial Plateau Fractures: What the Orthopedic Surgeon Wants to Know.* RadioGraphics 2021;41(1)（正文查證）。DOI 10.1148/rg.2021200106：三柱分型 2010 年提出、依術前 CT 分內／外／後柱；0 柱純關節面壓陷無皮質破裂（對應 Schatzker III）、1 柱單柱單一分離骨塊、2 柱兩柱各一分離骨塊（後外側骨塊需 dorsal plating）、3 柱三柱皆受累每柱皆有分離骨塊（Schatzker V/VI）；軸向 CT 以 O/A/B/C/D 點畫柱界。
[^2]: **Radiopaedia** Radswiki T, Weerakkody Y, et al. *Tibial plateau fracture.* Radiopaedia.org rID 15615，DOI 10.53347/rID-15615（accessed 2026-07-10）：常用分型 Schatzker、AO-OTA、Hohl，另列「3-column classification by Luo et al.」；平片常低估、應見 lipohemarthrosis；CT 精確界定骨性損傷、利術前計畫；MRI 評估軟組織；韌帶 ~25%、半月板 ~30% 合併損傷。

## 精確生成提示詞

```text
Create ONE polished landscape 1536x1024 Traditional Chinese Taiwan radiology teaching Summary infographic. White background, navy title, teal accents, clear textbook-style anatomical ILLUSTRATIONS, restrained orange pathological highlights, spacious readable typography. NOT a photograph, NOT simulated diagnostic CT/MRI/US images. No invented facts, no decorative nonsensical labels, no citations to unread websites. Use only the specified medical text. Footer exact「AI 教學示意｜待醫師覆核」. Title「脛骨平台骨折｜三柱觀點」. Stylized axial tibial plateau overview with anterior at top, fibula lateral; medial lateral posterior regions schematic not precise boundary. Four conceptual blocks「0 柱：純壓陷，柱壁完整」「1 柱：單柱皮質破裂」「2 柱：兩柱分離骨塊」「3 柱：三柱皆受累」. Bottom「CT 務必描述後柱骨塊、關節面壓陷與分離程度」. Mark region diagram「分區概念示意」.
```

## 修正提示詞

```text
無額外修正提示詞。
```
