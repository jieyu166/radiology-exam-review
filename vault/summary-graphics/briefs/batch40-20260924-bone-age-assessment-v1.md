---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-24
source_concept: bone-age-assessment
source_sha256: 7b6c4bbd34ce8c564465ad74c6cb911367558a47f610f5ba3fea82938f50c5d9
generation_method: builtin-imagegen
---

# 骨齡：看骨化與成熟，不只看大小

![[summary-graphics/images/batch40-20260924-bone-age-assessment-v1.png]]

來源與考題：[[concepts/bone-age-assessment]]
圖片管理：[[summary-graphics/assets/asset-5547919b6a8269a7]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

已移除骨骺與生長板等同的錯誤標籤，保留 GP／TW 與成熟度判讀。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: **Tier 1** Crim J. *Bone Maturation*（Musculoskeletal, Anatomy）. STATdx, Elsevier, updated 04/29/26（7 refs；實際查證 accessed 2026-07-03）——軟骨內 vs 膜內骨化；diaphysis 初級/epiphysis 次級/physis/apophysis；骨化中心依序出現增大融合為骨齡基礎；**Greulich-Pyle atlas 用手腕、基於白人北美兒童、非普遍適用**；正常變異陷阱（pseudoepiphysis、生長板波浪、FOPE、殘存紅骨髓島）。
[^2]: **Tier 1** Davis KW, Petersilge CA, Roberts CC. *Bone Age, Delayed*（Musculoskeletal, DDx）. STATdx, Elsevier, updated 06/14/23（實際查證 accessed 2026-07-03）——延遲骨齡＝成熟度低於平均 >2 SD、序列左手 PA 片、GP 標準；病因含 constitutional delay（排除診斷）、慢性病/營養不良、皮質類固醇、甲低、GH 缺乏/hypopituitarism、性腺低下（Turner/Klinefelter）、Down、鉛中毒；stippled epiphyses DDx（甲低/warfarin embryopathy/chondrodysplasia punctata/MED/trisomy 21/18/Morquio）。
[^3]: *Bone age / skeletal maturity*. Radiopaedia.org（輔助來源）——骨齡兩大法：Greulich-Pyle（手腕對圖譜）與 Tanner-Whitehouse（逐骨評分 RUS/carpal）；皆用左手腕。佐證 [^1] 之 GP 方法並補 TW 法。

## 精確生成提示詞

```text
Create one professional Traditional Chinese radiology teaching Summary infographic, 16:9 landscape, opaque white background, navy headings and teal accents, large legible text, generous margins. Use clean conceptual illustrations, not fake patient scans. Do not add clinical claims, citations, invented source names, numerical thresholds or decorative molecular structures. Title exactly「骨齡：看骨化與成熟，不只看大小」. Content and visual specification: Stylized left hand silhouette with symbolic ossification spots not exactcarpaldiagram. Two methodcards「Greulich–Pyle：圖譜比對」「Tanner–Whitehouse：個別骨骼評分」. Bottom「比對骨化中心與骨骺成熟度；族群與方法影響解讀。」No ages or densitymethod. Footer exactly「教學示意圖｜待醫師覆核」. All anatomy schematics must be simplified and accurate; prefer relationship diagrams to uncertain realistic anatomy.
```

## 圖像修正提示詞

```text
Edit this infographic to correct the identified error. Keep Traditional Chinese, 16:9 opaque white background, navy/teal style. Replace entire LEFT detailed hand/ossification illustration and its labels with a plain hand silhouette and caption 骨化與骨骺成熟度. Delete incorrect 骨骺（生長板） equivalence. Preserve GP/TW descriptions and right-side diagram. Footer exactly 教學示意圖｜待醫師覆核. Do not add extra claims.
```
