---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-23
source_concept: myocardial-t1-mapping
source_sha256: df8b02fbe50ba06016170da06bd3ef54ac724be97d1c9cf2e30841b29e7520bd
generation_method: builtin-imagegen
---

# Native T1：上升與下降的線索

![[summary-graphics/images/batch40-20260923-myocardial-t1-mapping-v1.png]]

來源與考題：[[concepts/myocardial-t1-mapping]]
圖片管理：[[summary-graphics/assets/asset-cc44f0abc8d0cf41]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

Native T1 水腫／間質擴大可升、鐵／脂質可降；未增強及設備序列差異提醒。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: Haaf P, et al. *Cardiac T1 Mapping and Extracellular Volume (ECV) in clinical practice: a comprehensive review*. Journal of Cardiovascular Magnetic Resonance 2016;18:89（2018 交換考題詳解 p.150 引用；Tier 1 期刊）。Native T1受細胞內外因素影響；上升見於水腫/間質擴大(纖維化疤痕心肌病)；下降見於脂肪過載(Anderson-Fabry)/鐵過載；3T平均native T1值1159-1286ms(0.15mmol/kg釓劑)。
[^2]: **Tier 1（摘要實讀）** Schelbert EB, Messroghli DR. *State of the Art: Clinical Applications of Cardiac T1 Mapping.* Radiology 2016;278(3):658-676（DOI [10.1148/radiol.2016141802](https://doi.org/10.1148/radiol.2016141802)，PMID 26885733；摘要 accessed 2026-07-12；2018 交換考題詳解 p.148-149 引用）。顯影劑造成T1縮短，postcontrast T1較native T1低；ECV量測應於注射後10-15分鐘穩態進行；單獨使用postcontrast T1易受劑量與擷取時間點干擾不建議單獨使用；心肌水腫同時使T1與T2皆上升，可伴隨急性缺血性與發炎性損傷；心肌T1上升非水腫特異性表現；native T1 下降對鐵過載與 Fabry「highly specific」。
[^3]: **Tier 1（摘要實讀）** Schelbert EB, Messroghli DR. *State of the Art: Clinical Applications of Cardiac T1 Mapping.* Radiology 2016;278(3):658-676（DOI [10.1148/radiol.2016141802](https://doi.org/10.1148/radiol.2016141802)，PMID 26885733；摘要 accessed 2026-07-12；2018 交換考題詳解 p.150 引用）。瀰漫性心肌纖維化通常同時造成native T1與ECV上升；ECV較native T1更穩健、與組織學相關性更佳（ECV 量化非梗塞心肌纖維化，預後價值與 LVEF 相當）；ECV上升亦可反映其他細胞外基質擴張過程非僅限於纖維化。
[^4]: **Tier 1** Messroghli DR, Moon JC, Ferreira VM, et al. *Clinical recommendations for cardiovascular magnetic resonance mapping of T1, T2, T2* and extracellular volume: A consensus statement by the Society for Cardiovascular Magnetic Resonance (SCMR) endorsed by the European Association for Cardiovascular Imaging (EACVI)*. J Cardiovasc Magn Reson 2017;19(1):75（據 PubMed，DOI [10.1186/s12968-017-0389-8](https://doi.org/10.1186/s12968-017-0389-8)；實際查證 accessed 2026-07-04）——SCMR/EACVI mapping 共識：native T1 反映細胞內外整體、ECV 為釓劑基礎量化細胞外空間；鐵過載與 Anderson-Fabry 使 native T1 下降，纖維化/類澱粉/水腫使 native T1 與 ECV 上升；顯影後 T1 縮短；建議各臨床情境標準化應用。原「官方詳解」弱來源已由本次 DOI Tier 1 查核升級。
[^5]: **Radiopaedia（snippet/403，未實讀全文）** *Myocardial mapping*. Radiopaedia.org, rID 74193, DOI [10.53347/rID-74193](https://doi.org/10.53347/rID-74193)（搜尋摘要 accessed 2026-07-12）——native T1 升高：水腫／纖維化／類澱粉；native T1 下降：鐵過載、Anderson-Fabry（脂質沉積，LVH 前即降）；ECV 升高：類澱粉／水腫；升降並存可互相抵消而限制鑑別。native T1 正常值依場強／廠商／序列而異。
[^6]: **非白名單（公式來源）** Kim PK, Hong YJ, Im DJ, et al. *Myocardial T1 and T2 Mapping: Techniques and Clinical Applications.* Korean J Radiol 2017;18(1):113-131（DOI [10.3348/kjr.2017.18.1.113](https://doi.org/10.3348/kjr.2017.18.1.113)）——ECV 計算式 ECV=(1−Hct)×(ΔR1_心肌/ΔR1_血池)。（非本次五來源白名單，僅供公式出處。）

## 精確生成提示詞

```text
Use case scientific-educational. ONE landscape 16:9 Traditional Chinese medical teaching infographic. White background navy titles teal accents, large readable labels with ample spacing. Title「Native T1：上升與下降的線索」. Central abstract cardiacring map. Up arrow「水腫／間質擴大：可上升」; downarrow「鐵或脂質相關變化：可下降」. Bottom「Native T1 為未注射對比劑的量測；參考值依序列與設備而異。」 No numericnormalranges.. STRICT: only specified claims. No invented anatomy, extra text, treatment algorithm or thresholds. All visuals labelled schematics, no simulated patient scans. Footer MUST exactly「教學示意圖｜待醫師覆核」visible with margin.
```

## 圖像修正提示詞

```text
本圖無額外編輯提示詞。
```
