---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-25
source_concept: autoimmune-encephalitis
source_sha256: d70a103c30e2e9d7e08da24c47e779f5ada8e5e0b960aa4fa4cc2e74b8c3f106
generation_method: builtin-imagegen
---

# 自體免疫腦炎｜辨識 limbic pattern

![[summary-graphics/images/batch20-20260925-autoimmune-encephalitis-v1.png]]

來源筆記：[[concepts/autoimmune-encephalitis]]

圖片管理：[[summary-graphics/assets/asset-9b19e19b79f5038f]]

相關題目：[[questions/2018/2018-333|2018-333]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；不是醫師核准版本，尚未公開。

## 圖像讀回與覆核重點

已讀回 limbic 分布、臨床與 MRI 正常不能排除；海馬等細部解剖請醫師覆核。

## 內容取捨

不將 ICI 腦炎系統性回顧之預後結果泛化到所有自體免疫腦炎；不列腫瘤排名。

## 來源紀錄

以下保留原概念筆記的引用以供回查；本輪未重新驗證全部醫學主張，原有查證日期與全文閱讀紀錄不代表本輪重新查證。

[^1]: *American Journal of Neuroradiology* 2017;38(6):1070-1078（2018 交換考題詳解 p.243 引用；Tier 1 期刊）。自體免疫腦炎臨床光譜廣泛（輕微認知障礙至頑固性癲癇腦病變）；抗體媒介CNS疾病依有無潛在惡性腫瘤分paraneoplastic/nonparaneoplastic；邊緣系統特徵性影像表現為關鍵診斷線索；副腫瘤症候群最常見於small-cell lung cancer，亦見於neuroblastoma、testicular germ cell tumor、breast cancer、Hodgkin lymphoma、thymoma、immature ovarian teratoma。
[^2]: **Tier 1** Velasco R, Villagrán M, Jové M, et al. *Encephalitis Induced by Immune Checkpoint Inhibitors: A Systematic Review*. JAMA Neurol 2021;78(7):864-873（據 PubMed，DOI [10.1001/jamaneurol.2021.0249](https://doi.org/10.1001/jamaneurol.2021.0249)；實際查證 accessed 2026-07-04）——82 例系統性回顧：ICI 誘發之腦炎主要為侷限性(邊緣/邊緣外)症候群或腦膜腦炎，可揭露潛伏之副腫瘤性腦炎(預後最差)；抗神經元自體抗體、侷限性症候群與 MRI 異常皆與較差預後相關，而發燒與腦脊髓液發炎性變化與較佳預後相關；自體抗體多為 onconeuronal(細胞內抗原)。原「AJNR 詳解引用」來源已由本次 DOI Tier 1 查核補強升級。

## 精確生成提示詞

```text
Use case: scientific-educational. Create ONE polished landscape 16:9 medical Summary infographic for a Traditional Chinese radiology Obsidian vault. White background, navy/teal headings, restrained coral pathological highlights, large crisp Traditional Chinese typography with English medical labels. Attractive anatomically meaningful illustrations occupy at least half; concise text panels. It is a teaching SCHEMATIC, NOT a real scan or diagnosis. No invented facts, statistics, references or extra text. All labels exactly as supplied; no numbered citations. Include small but clearly readable footer verbatim: 「教學示意｜待醫師覆核」. Title verbatim: 自體免疫腦炎｜辨識 limbic pattern. Composition: Coronal brain schematic with subtle bilateral asymmetric medial temporal/hippocampal highlighted regions, explicitly diagram. Three clinical icons cognitive decline/seizure/antibodyworkup; simple captions.. Text verbatim (one phrase per panel; bars separate labels): MRI：內側顳葉／海馬 T2／FLAIR 高訊號|可雙側且不對稱，也可有邊緣外病灶|臨床：認知改變、癲癇等表現|MRI 正常不能排除|結合臨床、抗體與腫瘤評估. Only clearly drawn medical illustrations; no photorealistic synthetic scans. No extra labels.
```

## 修正提示詞

```text
無額外修正提示詞。
```
