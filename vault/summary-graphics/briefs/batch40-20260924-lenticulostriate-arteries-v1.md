---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-24
source_concept: lenticulostriate-arteries
source_sha256: 21e3dc877c985f37e1146a75d543a3162da63b29b42e911d86dec0c9329aa5ce
generation_method: builtin-imagegen
---

# 豆紋動脈：從主幹到穿通枝

![[summary-graphics/images/batch40-20260924-lenticulostriate-arteries-v1.png]]

來源與考題：[[concepts/lenticulostriate-arteries]]
圖片管理：[[summary-graphics/assets/asset-3ddfaaf99b8e481e]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

已移除不可靠的腦部定位圖，改以 ACA／MCA 至內側／外側豆紋動脈的抽象關係；讀回文字及箭頭。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: *Lenticulostriate arteries*. Radiopaedia.org（輔助來源）。medial 群自 A1（ACA）、lateral 群自 M1（MCA）；供應 caudate/putamen/globus pallidus/internal capsule（實際查證 accessed 2026-06-15）。前穿質「外側進入」為標準神經解剖；高血壓性出血好發 putamen／LSA 領域。
[^2]: 豆紋動脈顯微解剖數據（數目 9–10.4、range 1–21；起始管徑 100–2200 μm）為題目所引解剖文獻之數值（Takahashi/Marinkovic 等顯微解剖；**未獨立逐字核實該數值來源**，依題目陳述）。
[^3]: 案例報告／全文（PubMed/PMC 開放全文）：Kim E, Kim MS, Kim Y. *Vessel Wall Magnetic Resonance Imaging in a Case of Post-traumatic Multifocal Striatocapsular Hemorrhagic Infarction*. Neurol Med Chir (Tokyo). 2019;59(5):191-195. PMC6527966。[DOI](https://doi.org/10.2176/nmc.cr.2018-0316)。引用內容：LSA 為功能性終末動脈、起源處與 MCA 成銳角且 lateral perforators 更銳更短、近端蜘蛛膜下腔段與遠端實質固定段之間中段易受剪力撕裂；多灶、沿各 LSA 領域互不融合的群聚型（出血性）梗塞；VWI 用於鑑別 MCA dissection vs 多條 LSA 直接損傷。
[^4]: 綜論（PubMed 摘要，文獻層級為 review）：Moon JU, Kim Y, Kim M, Kim MS. *Posttraumatic Basal Ganglia Infarction by Lenticulostriate Artery Injury in Adult Patients: A Review*. J Integr Neurosci. 2024;23(1):5. [DOI](https://doi.org/10.31083/j.jin2301005)。引用內容：非外傷性 striatocapsular 梗塞主因為近端動脈栓子、心因性栓子、近端 MCA 粥狀斑；病灶主要落在 LSA 遠端灌注區，與 MCA 顱內粥狀病變相似；VWI／MRA／超高解析 CT 可區分受傷機轉。（依摘要層級引用）
[^5]: 原始研究（PubMed/PMC）：Friedrich B, et al. *Distance to Thrombus in acute middle cerebral artery stroke predicts basal ganglia infarction after mechanical thrombectomy*. Oncotarget. 2016;7(52):85813-85818（PMC5349876）。[DOI](https://doi.org/10.18632/oncotarget.13280)。引用內容：MCA 阻塞點離主幹越近（DT 越短），LSA 受累與紋狀體-內囊梗塞機率越高，可術前影像預測（AUC LSA 0.903、striatocapsular 0.824）。
[^6]: 案例報告（PubMed 摘要）：Fredrickson VL, et al. *Microsurgical Excision of Ruptured Lenticulostriate Artery Aneurysm*. World Neurosurg. 2021;158:181. [DOI](https://doi.org/10.1016/j.wneu.2021.11.076)。引用內容：LSA 動脈瘤罕見、常以基底節腦實質出血表現；初次出血後 MRI/CTA/DSA 可陰性，需延遲（本例 4 個月）再影像方顯影。（依摘要層級引用）
[^7]: 原始研究（PubMed/PMC）：Ma SJ, et al. *Characterization of lenticulostriate arteries with high resolution black-blood T1-weighted turbo spin echo with variable flip angles at 3 and 7 Tesla*. NeuroImage. 2019;199:184-193（PMC6688958）。[DOI](https://doi.org/10.1016/j.neuroimage.2019.05.065)。引用內容：LSA 直徑數百微米、直接自高流量 MCA 發出故對高血壓特別易感；高解析黑血 3D T1w TSE-VFA（約 0.5 mm isotropic）可顯示／量化 LSA，7T 偵測分枝數多於 TOF MRA、起始段 CNR 優於 TOF；老化者 LSA 分枝數減少。

## 精確生成提示詞

```text
Create one professional Traditional Chinese radiology teaching Summary infographic, 16:9 landscape, opaque white background, navy headings and teal accents, large legible text, generous margins. Use clean conceptual illustrations, not fake patient scans. Do not add clinical claims, citations, invented source names, numerical thresholds or decorative molecular structures. Title exactly「豆紋動脈：從主幹到穿通枝」. Content and visual specification: Simple two-column topology chart:「ACA／A1 → 內側穿通枝」and「MCA／M1 → 外側豆紋動脈」, ending simple box「基底節等深部構造」. Small branching vessel icons no Willis diagram. Bottom「小穿通枝病變可對應深部梗塞或出血。」No numeric counts or absolute absent collaterals. Footer exactly「教學示意圖｜待醫師覆核」. All anatomy schematics must be simplified and accurate; prefer relationship diagrams to uncertain realistic anatomy.
```

## 圖像修正提示詞

```text
Edit this infographic to correct the identified error. Keep Traditional Chinese, 16:9 opaque white background, navy/teal style. Remove ALL brain illustrations and anatomically positioned artery diagrams. Replace with abstract red branching lines in two cards: ACA／A1 → 內側 lenticulostriate arteries ; MCA／M1 → 外側 lenticulostriate arteries. Both lead to a plain box 基底節等深部構造. Label 關係示意. Preserve core title and footer. No invented physical artery course. Footer exactly 教學示意圖｜待醫師覆核. Do not add extra claims.
```
