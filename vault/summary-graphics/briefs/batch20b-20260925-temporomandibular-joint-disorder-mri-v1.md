---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-25
source_concept: temporomandibular-joint-disorder-mri
source_sha256: 9d8cffc02bbd05e57a68a7625cff0cf786d5cfeea62eb31a641a315138b67932
generation_method: builtin-imagegen
---

# 顳顎關節 MRI｜開口後是否復位

![[summary-graphics/images/batch20b-20260925-temporomandibular-joint-disorder-mri-v1.png]]

來源筆記：[[concepts/temporomandibular-joint-disorder-mri]]

圖片管理：[[summary-graphics/assets/asset-9f1a8f92585f95e5]]

相關題目：[[questions/2021/2021-115|2021-115]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；不是醫師核准版本，尚未公開。

## 圖像讀回與覆核重點

四格已改為簡化示意，開口時髁突向前移及盤復位差異更清楚；關節盤薄區與髁突位置仍需醫師覆核。

## 內容取捨

省略存在爭議的角度閾值；優先覆核開口髁突位移與盤髁關係。

## 來源紀錄

以下保留原概念筆記的引用以供回查；本輪未重新驗證全部醫學主張，原有查證日期與全文閱讀紀錄不代表本輪重新查證。

[^1]: Radiopaedia — *Temporomandibular joint dysfunction*（rID 5535；DOI 10.53347/rID-5535；accessed 2026-07-10）。F:M 8:1；internal derangement＝盤-髁狀突異常關係為最常見成因；MRI 為標準（斜矢狀＋冠狀、開閉口位）；直接徵象（前移位±復位、後移位＝後帶越過 1 點鐘、stuck disc）；間接徵象（大量積液、retrodiskal 層破裂）；末期骨關節炎。
[^2]: Tomas X, Pomes J, Berenguer J, et al. *MR Imaging of Temporomandibular Joint Dysfunction: A Pictorial Review*. RadioGraphics. 2006;26(3):765-81. DOI 10.1148/rg.263055091（Tier-1，pubs.rsna.org 正文 accessed 2026-07-10）。要點：最常見成因為 internal derangement（盤-髁狀突異常關係）；**閉口位後帶在髁狀突上方近 12 點鐘，交界應在垂直線 10° 內（95 百分位）；病理定義為夾角 >10°**；此定義下 33% 無症狀者被判位移，故 **Rammelsberg 等建議前移位 ≤30° 仍算正常**（放寬版，非「異常」的標準閾值）；**前移位盤在無症狀志願者達 34%**、16–23% 有症狀者盤位正常；**上 retrodiskal 層纖維破裂可致顯著盤不穩定**；末期＝髁狀突扁平/骨刺/侵蝕/硬化。

## 精確生成提示詞

```text
Create ONE polished landscape 1536x1024 Traditional Chinese Taiwan radiology teaching Summary infographic. White background, navy title, teal accents, clear textbook-style anatomical ILLUSTRATIONS, restrained orange pathological highlights, spacious readable typography. NOT a photograph, NOT simulated diagnostic CT/MRI/US images. No invented facts, no decorative nonsensical labels, no citations to unread websites. Use only the specified medical text. Footer exact「AI 教學示意｜待醫師覆核」. Title「顳顎關節 MRI｜開口後是否復位」. 2x2 sagittal diagram table columns閉口/開口 rows可復位/不復位. Anterior to left, arrow前 each. Closed discs anterior of condyle both rows; open condyle translates anterior inferior on eminence, upper row disc intermediate zone restored between condyle and eminence, lower stays anterior. Exact labels「前移位，可復位」「前移位，不復位」「閉口＋開口位比較」「盤位須結合疼痛、積液與骨性變化」.
```

## 修正提示詞

```text

Redraw all four joint pictures as simple flat schematic diagrams, no muscles no ear canal. Keep text and 2x2 table. Anterior LEFT. Each cell identical fixed temporal bone socket upper right and articular eminence upper left. CLOSED left column: mandibular condyle round head below right socket; blue biconcave disc displaced anterior LEFT of head. OPEN top right: condyle translated LEFT and DOWN to articular eminence; blue disc intermediate thin zone directly between condylar head and eminence, restored articulation. OPEN bottom right: condyle also LEFT/down, blue disc still farther LEFT anterior to condyle, NOT covering condylar top, not reduced. Exaggerate differences, clear teaching diagram. Footer pending review unchanged.
```
