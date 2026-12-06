---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-25
source_concept: temporal-bone-trauma-ossicular
source_sha256: b1b144d336f99f8c15189c0c7c51a5da7a6caac215c519c7d225588d68fe8295
generation_method: builtin-imagegen
---

# 聽小骨外傷｜兩個關節都要看

![[summary-graphics/images/batch20b-20260925-temporal-bone-trauma-ossicular-v1.png]]

來源筆記：[[concepts/temporal-bone-trauma-ossicular]]

圖片管理：[[summary-graphics/assets/asset-bbbc093fcdab8923]]

相關題目：[[questions/2020/2020-282|2020-282]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；不是醫師核准版本，尚未公開。

## 圖像讀回與覆核重點

仿 CT 已移除；ice-cream cone 改為切面圓形槌骨頭及砧骨體。請覆核砧鐙關節與聽小骨比例。

## 內容取捨

不沿用完整顳骨骨折總論；优先覆核聽小骨位置。

## 來源紀錄

以下保留原概念筆記的引用以供回查；本輪未重新驗證全部醫學主張，原有查證日期與全文閱讀紀錄不代表本輪重新查證。

[^1]: **Tier 1（全文已讀）** Nash R 等. *Temporal Bone Trauma: Typical CT and MRI Appearances and Important Points for Evaluation*. RadioGraphics 2020;40(4):1148-1162（doi:10.1148/rg.2020190023，via 個人訂閱 pubs.rsna.org，accessed 2026-07-03）：**聽小骨脫位最常見 incudostapedial joint（構造微小＋hemotympanum 致 CT 難判）、incudomalleolar 脫位第二常見且常伴縱向骨折**；正常 incudomalleolar 於軸位 CT 呈 ice-cream cone；脫位/半脫位比聽小骨骨折常見；縱向骨折（temporoparietal、沿長軸）致 CHL/聽小骨傷/鼓膜破裂/hemotympanum、少累及 otic capsule，橫向骨折（枕部、經 IAC/迷路）致 SNHL/眩暈/顏面麻痺；現代以 otic capsule sparing vs violating 分類較能預後（violating 顏面麻痺 >2 倍、SNHL 約 4 倍），常經 jugular foramen/IAC/foramen lacerum。

## 精確生成提示詞

```text
Create ONE polished landscape 1536x1024 Traditional Chinese Taiwan radiology teaching Summary infographic. White background, navy title, teal accents, clear textbook-style anatomical ILLUSTRATIONS, restrained orange pathological highlights, spacious readable typography. NOT a photograph, NOT simulated diagnostic CT/MRI/US images. No invented facts, no decorative nonsensical labels, no citations to unread websites. Use only the specified medical text. Footer exact「AI 教學示意｜待醫師覆核」. Title「聽小骨外傷｜兩個關節都要看」. Three drawn anatomical panels: malleus/incus/stapes chain with incudostapedial joint orange; axial simplified ice cream cone normal malleus rounded head and incus triangular body; disrupted cone separation. Text「砧鐙關節：常見脫位位置」「砧槌關節：看 ice-cream cone 對位」「中耳出血可能遮蔽細小損傷」「薄切 CT＋多平面觀察」.
```

## 修正提示詞

```text
Remove the three synthetic CT images at bottom right entirely; replace with a single teal line drawing of three perpendicular planes and label「多平面觀察示意」. Change middle two ice cream cone illustrations to true axial sectional outlines: malleus head as circle, incus body as triangular cone adjacent, no long bone handles. Normal touching, abnormal separated. Preserve other labels, title, warning footer.
```
