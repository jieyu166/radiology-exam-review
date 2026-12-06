---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-24
source_concept: hepatic-lymphatic-drainage
source_sha256: b8a71f5f1a7a07caf9bf2d6232dfff765e4c575bd0926571a09ecbdaffec3e4e
generation_method: builtin-imagegen
---

# 肝淋巴：沿門脈與肝靜脈分路

![[summary-graphics/images/batch40-20260924-hepatic-lymphatic-drainage-v1.png]]

來源與考題：[[concepts/hepatic-lymphatic-drainage]]
圖片管理：[[summary-graphics/assets/asset-27672d092a098615]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

讀回確認肝門／腹腔與肝靜脈／橫膈方向的淋巴引流關係；未使用固定比例。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: *Liver*（gross anatomy → Lymphatic drainage）. Radiopaedia.org, rID-5726. DOI: https://doi.org/10.53347/rID-5726（實查 2026-07-10）——「The majority of the lymph from the liver drains into nodes that lie in the porta hepatis. Drainage channels ... follow the hepatic artery to reach the retropyloric and then the celiac lymph nodes. The superior surface ... communicates with extraperitoneal lymphatics that perforate the diaphragm and drain into mediastinal lymph nodes.」——確認 hepatic hilar → celiac 為（深層）主幹、上表面經橫膈→縱膈為淺層路徑。
[^2]: 官方 2021 詳解（題目 2021-353，僅列 superficial/deep 標題、含未匯入影像 PDF p.371）＋標準肝臟解剖（深層沿門脈/肝靜脈：hepatic hilar、celiac、juxtaphrenic/pericaval；lateral diaphragmatic 屬橫膈表面淺層系統）。⚠️ 見下方 flag：juxtaphrenic 與 lateral diaphragmatic 之 deep/superficial 精確歸屬未能於 Radiopaedia 明文或可存取之 Tier-1 逐字確認。
[^3]: **同儕審查（非題目白名單）** *Liver lymphatic anatomy and role in systemic lymphatic disease.* Eur Radiol 2021（DOI [10.1007/s00330-021-08098-z](https://doi.org/10.1007/s00330-021-08098-z)；需登入未讀全文，citation 級 accessed 2026-07-12）——肝淋巴解剖之深／淺層路徑與系統性淋巴疾病關聯。⚠️ 屬非白名單來源，僅供框架佐證。
[^4]: **同儕審查（非題目白名單）** Tanaka M, Iwakiri Y. *The Hepatic Lymphatic Vascular System.* Cell Mol Gastroenterol Hepatol 2016;2(6):733-749（PMC5240041，全文 accessed 2026-07-12）——深層 periportal 約占肝淋巴 80%→肝門→celiac；沿肝靜脈匯 5–6 條大管沿 IVC 穿橫膈至後縱膈；肝占胸管淋巴 25–50%。屬非白名單來源。白名單（STATdx/Radiopaedia/RG/AJR/ClinicalKey）無此冷門解剖之專篇，故誠實退用 Radiopaedia（rID-5726）＋同儕審查佐證。

## 精確生成提示詞

```text
Create one professional Traditional Chinese radiology teaching Summary infographic, 16:9 landscape, opaque white background, navy headings and teal accents, large legible text, generous margins. Use clean conceptual illustrations, not fake patient scans. Do not add clinical claims, citations, invented source names, numerical thresholds or decorative molecular structures. Title exactly「肝淋巴：沿門脈與肝靜脈分路」. Content and visual specification: Two abstract flow paths, no realistic anatomy.「門脈周圍路徑 → 肝門淋巴結 → 腹腔淋巴結」and「肝靜脈／IVC 周圍路徑 → 穿越橫膈 → 縱膈淋巴結」. Label「深層引流概念圖」. Bottom「淋巴引流有多條路徑，非單一方向。」No percentages. Footer exactly「教學示意圖｜待醫師覆核」. All anatomy schematics must be simplified and accurate; prefer relationship diagrams to uncertain realistic anatomy.
```

## 圖像修正提示詞

```text
本圖無額外編輯提示詞。
```
