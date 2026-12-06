---
name: Brain MRI Findings in Severe COVID-19
subspecialty:
  - NR
source_concept: "[[concepts/covid-19-brain-mri]]"
source_sha256: ae2068588e3112a25eabc7d1dd81490da276ec02398e43533dfdd07a5d0909e4
publish: false
review_status: needs-physician-review
---

# Brain MRI Findings in Severe COVID-19

原始筆記：[[concepts/covid-19-brain-mri]]

> [!warning] 教學式改寫草稿・待醫師覆核
> 本文沿用原稿引用，未逐項重新查證。來源中的查閱日期與「已讀」紀錄屬原稿紀錄，不代表本輪查證。原稿疑義另列；題目與圖片保留原樣。



## 先把分母框起來，再讀「最常見」

這篇談的是 Kremer 等人在 **2020 年**的回溯研究：**16 家醫院、37 位**需住院及氧療的重症 COVID-19 患者，皆有神經症狀且腦 MRI 異常；研究排除缺血性梗塞、靜脈竇栓塞與陳舊病灶。因此下面的比例不是所有 COVID-19 患者的腦部異常發生率。[^2]

## 1. 三種型態，先看主病灶在哪個序列出現

| 型態 | 影像特徵與分布 | 該系列比例 |
|---|---|---|
| 內側顳葉型 | 單側或雙側 mesial／medial temporal lobe 的 FLAIR 和／或 DWI 高訊號 | **16/37，43%**；95% CI **27–59%** |
| 多灶白質合併出血型 | 非融合、多灶白質 FLAIR／DWI 高訊號；增強可變，常有 GRE／SWI 磁敏感低訊號的出血病灶 | **11/37，30%**；95% CI **15–45%** |
| 廣泛孤立白質微出血型 | GRE／SWI 廣泛白質微出血，胼胝體及皮質下白質常見 | **9/37，24%**；95% CI **10–38%** |

所以原題問排除梗塞後該研究最常見型態，答案是內側顳葉訊號異常。三種比例保留原研究數據，沒有自行補成完整的百分之百分類。[^1][^2]

## 2. 影像相像，仍要保留其他解釋

內側顳葉 FLAIR／DWI 異常需要和邊緣性腦炎、癲癇後變化、缺氧缺血比較。多灶白質型與急性瀰漫性白質腦病有重疊，報告要交代增強與出血分布。廣泛微出血則可見於重症、長時間插管與缺氧情境，型態和危重症相關微出血一致。[^1][^2]

缺血性梗塞可以呈 DWI 限制擴散及血管分布，但它在這項研究的排除範圍內；不能因本文不討論就當成 COVID-19 不會發生的異常。[^2]

## 3. 出血與病情較重的關係，屬觀察結果

原稿列 **20/37（54%）**有腦內出血性病灶，該組 **100%**入住 ICU 且發展 ARDS。另記 CSF 幾乎測不到 SARS-CoV-2 RNA，寫為 **37 例中僅 1 例陽性**。這些是原稿的研究摘要；CSF 實際受檢分母及全數 ICU／ARDS 的定義仍需回查全文，不能直接推成病毒侵入或出血導致重症的因果結論。[^2]

## 回顧

先辨認這是經篩選的 **37 例**研究，再用 FLAIR／DWI 的內側顳葉或白質病灶與 GRE／SWI 微出血分流。原引用與原題保留，本文未用早期小型研究替代目前所有 COVID-19 神經影像的概括結論。

### 參考來源（原定義保留）

[^1]: *COVID-19*. Radiopaedia.org（實際查證 accessed 2026-07-10）——COVID-19 中樞神經表現涵蓋急性瀰漫性白質腦病與微出血、腦炎樣訊號異常；文中引用 Kremer 腦 MRI 系列與 Radmanesh 等瀰漫性白質腦病與微出血報告。
[^2]: **Tier 1** 據 PubMed，Kremer S, Lersy F, de Sèze J, et al. *Brain MRI Findings in Severe COVID-19: A Retrospective Observational Study*. Radiology 2020;297(2):E242-E251. [DOI](https://doi.org/10.1148/radiol.2020202222)（實際查證 accessed 2026-07-10）——37 例重症 COVID-19：內側顳葉訊號異常 16/37（43%；95% CI 27–59%）＞非融合多灶白質 FLAIR/DWI 病灶、可變強化、合併出血 11/37（30%；95% CI 15–45%）＞廣泛孤立白質微出血 9/37（24%；95% CI 10–38%）；54% 有腦內出血、與較重臨床及 ARDS 相關；CSF 幾乎測不到病毒 RNA。

## 題目
> [!question]- 重症 COVID-19 病人（排除缺血性梗塞）最常見的腦 MR 異常型態為何？ (2021-166)
> **D（單側 mesial temporal lobe FLAIR 和/或 diffusion 高訊號）**——Kremer 系列中內側顳葉訊號異常為最常見型態（43%），高於非融合多灶白質病灶±出血（A，30%）與廣泛孤立白質微出血（B，24%）；C（廣泛融合性幕上白質 FLAIR 高訊號）非該研究描述之主要型態。故最常見者為 D。[^2]

## 考題
```dataview
list from #交換 where contains(concepts, "covid-19-brain-mri")
```
