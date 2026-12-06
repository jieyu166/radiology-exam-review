---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-24
source_concept: talus-anatomy
source_sha256: aa138f7802b97c7fe38e32ab9a1d30782308ec478637918e7d838b4295c9c3f3
generation_method: builtin-imagegen
---

# 距骨：軟骨多，供血要留意

![[summary-graphics/images/batch40-20260924-talus-anatomy-v1.png]]

來源與考題：[[concepts/talus-anatomy]]
圖片管理：[[summary-graphics/assets/asset-ba586734038fa2e0]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

已將不相符的骨折線改為抽象警示圖；保留軟骨、無肌腱附著與移位性頸部骨折供血風險。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: **Tier 1/2** *Talus*. Radiopaedia.org（實際查證 accessed 2026-07-03）：距骨無肌腱附著、約 60% 表面關節軟骨；血供 posterior tibial（內側體與 sinus）／anterior tibial·dorsalis pedis（頭頸）／peroneal（外側體與 sinus），因缺乏肌肉附著故供血 tenuous；三部分＝head/neck/body、saddle 形；單一骨化中心約胎兒 6 個月出現、起自距骨頸。
[^2]: **Tier 1** Talus Fracture, Neck and Head. STATdx（Musculoskeletal, Dx），last updated 2026-02-09. Elsevier（實際查證 accessed 2026-07-03，13 references）：CT 應於所有距骨骨折執行、X 光約 75% 敏感；距骨頸骨折垂直長軸；**Hawkins 分類 I(22%)/II(43%)/III(31%)/IV(4%) → ON 風險 10/30/90/90%**（僅適用 X 光垂直距骨頸骨折，占距骨骨折約 5%）；**Hawkins sign（4–9 週軟骨下透亮帶）出現＝不會 ON、缺席不代表一定 ON**；移位性距骨頸骨折中斷距骨體血供。
[^3]: 官方 2020 詳解（題目所引）；原引 AJR 2010, Radiographic Assessment of Pediatric Foot Alignment——已由上述 [^1][^2] 一手來源查核取代並補強。

## 精確生成提示詞

```text
Create one professional Traditional Chinese radiology teaching Summary infographic, 16:9 landscape, opaque white background, navy headings and teal accents, large legible text, generous margins. Use clean conceptual illustrations, not fake patient scans. Do not add clinical claims, citations, invented source names, numerical thresholds or decorative molecular structures. Title exactly「距骨：軟骨多，供血要留意」. Content and visual specification: Single stylized talus with blue coating covering muchsurface no%numbers. Three iconcards「大量關節軟骨覆蓋」「無肌腱附著」「移位性距骨頸骨折：留意血供與 AVN」. No detailed artery map. Bottom「骨折形態與血供風險一起評估。」 Footer exactly「教學示意圖｜待醫師覆核」. All anatomy schematics must be simplified and accurate; prefer relationship diagrams to uncertain realistic anatomy.
```

## 圖像修正提示詞

```text
Edit this infographic to correct the identified error. Keep Traditional Chinese, 16:9 opaque white background, navy/teal style. Replace fracture illustration with a simple abstract broken-bone warning icon. Do not depict a specific talar fracture line. Preserve all existing text, title and other illustrations. Footer exactly 教學示意圖｜待醫師覆核. Do not add extra claims.
```
