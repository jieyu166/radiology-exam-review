---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-24
source_concept: subtle-fracture-radiographic-signs
source_sha256: fe66604ce5d0c145db9669d442d15483d26f4d5ffbc761362526a5cf3ec238c6
generation_method: builtin-imagegen
---

# 隱匿骨折：骨折線之外的線索

![[summary-graphics/images/batch40-20260924-subtle-fracture-radiographic-signs-v1.png]]

來源與考題：[[concepts/subtle-fracture-radiographic-signs]]
圖片管理：[[summary-graphics/assets/asset-3f64413fd6c46346]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

讀回確認皮質階差、嵌插緻密帶、脂肪液平；未宣稱缺乏徵象可排除骨折。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: Radiopaedia — *Lipohemarthrosis*（rID 1358；DOI 10.53347/rID-1358；accessed 2026-07-10）。關節內骨折使骨髓脂肪與血滲入關節，脂肪浮於水上；水平射束 X 光見 fat-fluid level（FBI sign），可有 double fat-fluid level；最常見脛骨平台/髕骨/遠端股骨/髖；CT/MRI 更敏感、脂肪層 fat-sat 被壓制；DDx：hematocrit/parfait 效應、suprapatellar fat pad。
[^2]: Lee JH, Weissman BN, Nikpoor N, Aliabadi P, Sosman JL. *Lipohemarthrosis of the knee: a review of recent experiences*. Radiology. 1989;173(1):189-91. DOI 10.1148/radiology.173.1.2781006（Tier-1，pubs.rsna.org 正文/摘要 accessed 2026-07-10）。268 例膝創傷回顧：**見脂肪-液平者全部為關節內骨折；但無脂肪-液平不能排除關節內骨折**（另有僅見關節積液者亦為骨折）。
[^3]: Radiopaedia — *Periosteal reaction*（rID 1860；DOI 10.53347/rID-1860；accessed 2026-07-10）。骨膜反應為一般性徵象，成因廣泛（創傷、感染、關節病、腫瘤、藥物、血管性等）；創傷/癒合可致骨膜反應，於隱匿骨折可作間接線索。
[^4]: 官方詳解（2021）依據＋一般 MSK 影像學：雙皮質線提示壓陷性骨折之皮質嵌插；**不規則骨骺角非隱匿性骨折徵象**，多與骨壞死/骨梗塞、感染或代謝性/發育性病變相關（如壞血病 corner/Pelkan 徵、佝僂病干骺端變化、AVN、骨骺發育不良）。⚠️ 「double cortical line」與「irregular epiphyseal corners」未見於單一合格 Tier-1 專文獨立定義，係綜整官方詳解與標準 MSK 教材判定；核心可靠徵象（脂肪-液平＝關節內骨折、骨膜反應）已由 [^1][^2][^3] 佐證。

## 精確生成提示詞

```text
Create one professional Traditional Chinese radiology teaching Summary infographic, 16:9 landscape, opaque white background, navy headings and teal accents, large legible text, generous margins. Use clean conceptual illustrations, not fake patient scans. Do not add clinical claims, citations, invented source names, numerical thresholds or decorative molecular structures. Title exactly「隱匿骨折：骨折線之外的線索」. Content and visual specification: Three simpleschematic cards「皮質階差」show small cortical break;「嵌插緻密帶」show compressed trabeculae band;「脂肪－液平」show yellow above red in closedjointfluidabstractcontainer. Bottom「間接徵象提高懷疑；缺乏徵象不能排除骨折。」No falseexclusiveetiology. Footer exactly「教學示意圖｜待醫師覆核」. All anatomy schematics must be simplified and accurate; prefer relationship diagrams to uncertain realistic anatomy.
```

## 圖像修正提示詞

```text
本圖無額外編輯提示詞。
```
