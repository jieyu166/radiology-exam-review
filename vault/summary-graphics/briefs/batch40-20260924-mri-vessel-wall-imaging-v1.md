---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-24
source_concept: mri-vessel-wall-imaging
source_sha256: bfaadb1c0eb0dd99f8c94b0ad94f03065687763f87e7497f497781d98e6c2209
generation_method: builtin-imagegen
---

# Vessel-wall MRI：管腔之外的線索

![[summary-graphics/images/batch40-20260924-mri-vessel-wall-imaging-v1.png]]

來源與考題：[[concepts/mri-vessel-wall-imaging]]
圖片管理：[[summary-graphics/assets/asset-b88ab2dfe89b4f34]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

讀回確認偏心斑塊、壁內血腫／內膜瓣線索，保留形態重疊及綜合判斷。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: *MR vessel wall imaging*. Radiopaedia.org（rID 72016；實際查證 accessed 2026-07-05）：VW-MRI 用於評估管壁疾病、鑑別管腔狹窄成因。**動脈粥狀硬化（ICAD）：偏心管壁增厚、常不均勻強化；血管炎：同心圓管壁增厚、均勻強化；RCVS：不強化或極輕微強化；動脈剝離：T2 內膜瓣、T1 壁內血腫；顱內囊狀動脈瘤：未破裂者無管壁強化預測穩定；顱外頸動脈斑塊：偵測薄／破裂纖維帽、大脂質壞死核、斑塊內出血等高風險特徵。** 首選 3.0 T、3D 等向 0.4–0.7 mm。
[^2]: **Tier 1** Baradaran H, McNally JS. *Vessel Wall Abnormalities*. STATdx（Brain, DDx, updated 02/22/23）Elsevier（實際查證 accessed 2026-07-05）：vwMR 3T、次毫米 3D 黑血；**顱內動脈粥狀硬化**強化＝不穩定活性斑塊、T2 高＝脂質核、T1 高＝斑塊內出血、好發分支起源；**血管炎**呈 avid wall enhancement、no/mild T2；**RCVS** 陰性（無 T2、無／輕微強化）；**剝離** T1 高訊號壁內血腫（亞急性）；**動脈瘤**壁強化＝不穩定；**顱外頸動脈斑塊** LRNC（T2 高、DANTE T1 SPACE 不強化）、纖維帽薄／破裂、斑塊內出血（MPRAGE）為高風險特徵。

## 精確生成提示詞

```text
Create one professional Traditional Chinese radiology teaching Summary infographic, 16:9 landscape, opaque white background, navy headings and teal accents, large legible text, generous margins. Use clean conceptual illustrations, not fake patient scans. Do not add clinical claims, citations, invented source names, numerical thresholds or decorative molecular structures. Title exactly「Vessel-wall MRI：管腔之外的線索」. Content and visual specification: Two schematiccrosssectionpanels「偏心管壁增厚：粥狀硬化線索」eccentricwallthickening;「壁內血腫／內膜瓣：剝離線索」separateinset shows wallhematoma andsimpleflap. Bottom「型態有重疊；需合看血管腔、序列與臨床背景。」No aneurysm stabilityorconcentricdiagnosis. Footer exactly「教學示意圖｜待醫師覆核」. All anatomy schematics must be simplified and accurate; prefer relationship diagrams to uncertain realistic anatomy.
```

## 圖像修正提示詞

```text
本圖無額外編輯提示詞。
```
