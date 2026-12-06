---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-25
source_concept: le-fort-fracture
source_sha256: c5d7840b4a5ce6e56a089a9212edcc86b7e2d4405eddc5eedc4b53b3405f8a24
generation_method: builtin-imagegen
---

# Le Fort 骨折｜三種分離層次

![[summary-graphics/images/batch20b-20260925-le-fort-fracture-v1.png]]

來源筆記：[[concepts/le-fort-fracture]]

圖片管理：[[summary-graphics/assets/asset-314add5853c419e1]]

相關題目：[[questions/2018/2018-350|2018-350]]、[[questions/2021/2021-282|2021-282]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；不是醫師核准版本，尚未公開。

## 圖像讀回與覆核重點

已修正 II 型下眶緣路徑；三型為正面簡化圖，請優先檢查骨折線範圍及翼突板。

## 內容取捨

示意非完整手術分型；優先覆核骨折線與翼突板。

## 來源紀錄

以下保留原概念筆記的引用以供回查；本輪未重新驗證全部醫學主張，原有查證日期與全文閱讀紀錄不代表本輪重新查證。

[^1]: *How to simplify the CT diagnosis of Le Fort fracture*. AJR 2005;184:1700-1705（2018 交換考題詳解 p.260 引用；Tier 1 期刊）。Le Fort I水平型(floating palate)骨折線通過齒槽脊/鼻腔外側壁/上頜竇下壁；II錐狀(floating maxilla)通過下眶緣；III橫向(floating face)通過鼻額縫；三型皆累及翼突板。
[^2]: **Tier 1** Dreizin D, Nam AJ, Diaconu SC, et al. *Multidetector CT of Midfacial Fractures: Classification Systems, Principles of Reduction, and Common Complications.* RadioGraphics. 2018;38(1):248-274（DOI [10.1148/rg.2018170074](https://doi.org/10.1148/rg.2018170074)；PMID 29320322；摘要 accessed 2026-07-12）：Le Fort 系列由翼突板自後上頜分離所界定；I/II/III 可並存；非顯影 CT＋3D 為 gold standard；須評估中臉 buttress。
[^3]: *Le Fort fracture classification*. Radiopaedia.org（rID 1317；DOI [10.53347/rID-1317](https://doi.org/10.53347/rID-1317)；搜尋摘要 accessed 2026-07-12）：三型定義與翼突板受累；顴弓單獨骨折屬 ZMC 而非 Le Fort。

## 精確生成提示詞

```text
Create ONE polished landscape 1536x1024 Traditional Chinese Taiwan radiology teaching Summary infographic. White background, navy title, teal accents, clear textbook-style anatomical ILLUSTRATIONS, restrained orange pathological highlights, spacious readable typography. NOT a photograph, NOT simulated diagnostic CT/MRI/US images. No invented facts, no decorative nonsensical labels, no citations to unread websites. Use only the specified medical text. Footer exact「AI 教學示意｜待醫師覆核」. Title「Le Fort 骨折｜三種分離層次」. Three front skull illustrations colored fracture paths: I horizontal low maxilla above tooth roots; II pyramidal nasal bridge inferior orbital rims maxilla; III craniofacial disjunction orbital walls zygomatic arches. Text「I｜水平型：floating palate」「II｜錐狀型：floating maxilla」「III｜顱顏分離：floating face」. Small side inset pterygoid plates labeled. Bottom「三型皆涉及翼突板；可混合存在」「CT 評估骨折範圍與中臉支柱」.
```

## 修正提示詞

```text
Correct middle Le Fort II fracture path: the orange line from nasal bridge must run inferolaterally THROUGH MEDIAL ORBITAL WALL then ACROSS INFERIOR ORBITAL RIM beneath each eye and then down maxilla, not directly down alongside nose medial to infraorbital rim. Preserve title, other panels and footer. Clearly depict pyramidal fracture includes both inferior orbital rims.
```
