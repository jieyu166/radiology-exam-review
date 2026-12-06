---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-25
source_concept: spontaneous-abdominal-hemorrhage
source_sha256: e369a53028b05414f8c3605416f7f2fe8a3bb54e2514fec8bc06f1badd5bfda4
generation_method: builtin-imagegen
---

# 自發性腹部出血｜先定位來源

![[summary-graphics/images/batch20-20260925-spontaneous-abdominal-hemorrhage-v1.png]]

來源筆記：[[concepts/spontaneous-abdominal-hemorrhage]]

圖片管理：[[summary-graphics/assets/asset-bfb3778877f9f8a0]]

相關題目：請由 [[concepts/spontaneous-abdominal-hemorrhage]] 底部考題查詢查看。

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；不是醫師核准版本，尚未公開。

## 圖像讀回與覆核重點

已將擬真 CT 改為血塊與外滲示意；已讀回腹膜腔內／腹膜後來源區分。

## 內容取捨

原文參考資料不完整，僅繪既有典型來源與定位概念；不加入處置門檻。

## 來源紀錄

以下保留原概念筆記的引用以供回查；本輪未重新驗證全部醫學主張，原有查證日期與全文閱讀紀錄不代表本輪重新查證。

[^1]: *AJR* October 2009, Volume 193, Number 4（2018 交換考題詳解 p.45 引用；Tier 1）。自發性腹內出血常見病因含破裂性肝癌、破裂性腎血管肌脂肪瘤、破裂性卵巢囊腫、子宮外孕破裂。

## 精確生成提示詞

```text
Use case: scientific-educational. Create ONE polished landscape 16:9 medical Summary infographic for a Traditional Chinese radiology Obsidian vault. White background, navy/teal headings, restrained coral pathological highlights, large crisp Traditional Chinese typography with English medical labels. Attractive anatomically meaningful illustrations occupy at least half; concise text panels. It is a teaching SCHEMATIC, NOT a real scan or diagnosis. No invented facts, statistics, references or extra text. All labels exactly as supplied; no numbered citations. Include small but clearly readable footer verbatim: 「教學示意｜待醫師覆核」. Title verbatim: 自發性腹部出血｜先定位來源. Composition: Three distinctminiatures livercapsuletumorrupture/perirenalAMLbleed/pelvicovarybleed; correctbloodcompartments labels intraperitonealvsretroperitoneal. Middlebleedingkidney retroperitoneal. TwosmallCTcluesillustratedconceptually.. Text verbatim (one phrase per panel; bars separate labels): 肝臟：HCC 破裂|腎臟：AML 出血，留意腹膜後血腫|骨盆：卵巢囊腫／異位妊娠破裂|Sentinel clot：較高密度血塊提示鄰近來源|活動性顯影劑外滲：尋找持續出血|先分腹膜腔內與腹膜後. Only clearly drawn medical illustrations; no photorealistic synthetic scans. No extra labels.
```

## 修正提示詞

```text
Keep title, upper three anatomical drawings and labels and bottom-right compartmentillustration unchanged. Replace only entire two lower-left fake CT photo panels with clean drawn educational cartoons: left panel a rupturedvessel nexttoorgan with darkredcompactclot immediatelyadjacent and palerredfluid furtheraway, label only Sentinel clot; middle panel redarterialtube with smallwallgap leaking bright white/yellow contrast into surrounding redblood, label only 活動性顯影劑外滲. Preserve existing Chinese headings overthese panels. Absolutely remove ALL grayscale CT-like medicalimages. Keep footer 教學示意｜待醫師覆核.
```
