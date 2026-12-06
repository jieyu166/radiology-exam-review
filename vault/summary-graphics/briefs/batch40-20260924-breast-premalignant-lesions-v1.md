---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-24
source_concept: breast-premalignant-lesions
source_sha256: 6fc05a2c24427b261b989abd1c753b444dc8c509edd3722e394bc1710271bc9e
generation_method: builtin-imagegen
---

# ADH：影像與取樣各有限制

![[summary-graphics/images/batch40-20260924-breast-premalignant-lesions-v1.png]]

來源與考題：[[concepts/breast-premalignant-lesions]]
圖片管理：[[summary-graphics/assets/asset-e20f3419d3771b3a]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

讀回確認 ADH 微鈣化、取樣低估與影像病理一致性；未將影像當成可靠升級預測。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: *American Journal of Roentgenology*. June 2014;202:1389-1394（2018 交換考題詳解 p.145 引用；Tier 1 影像期刊）。ADH與DCIS為相近病理實體；ADH影像表現為鈣化群非腫塊；取樣不完整為低估主因；VAB重新切片可能降低upgrade率；MG/US無法有效預測ADH upgrade。
[^2]: *AJR* 2012;198(2):246-248（2018 交換考題詳解 p.146 引用；Tier 1 影像期刊）。LCIS診斷標準>50%小葉腺泡侵犯(<50%為ALH)；PLCIS近似DCIS；LCIS無症狀、常多發多中心可達1/3雙側；小葉贅生可與DCIS/IDC/ILC並存；RS/CSL為良性增生病灶(纖維彈性核心+完整肌上皮+放射狀小管)；CSL定義為RS>1cm；不具異型性RS僅需保守追蹤(14G NCB upgrade率5%，VAB重新評估後降至1%；MRI導引9G VAB upgrade率24%)；可合併囊腫/硬化性腺病/異型增生/DCIS/早期侵襲癌(風險18-28%)。
[^3]: *AJR* 2012;198(2):246-248（2018 交換考題詳解 p.147 引用；Tier 1 影像期刊）。單發性乳突瘤源自大中央導管、好發停經前後、血性/清澈分泌物；多發性乳突瘤源自終末導管小葉單位、周邊病灶、好發較年輕女性、以腫塊表現；異型性於周邊型較中央型常見；合併異型性者upgrade為惡性比例達67%。
[^4]: **Radiopaedia（snippet/403）** *Atypical ductal hyperplasia*（rID 12683, DOI 10.53347/rID-12683）;*Lobular carcinoma in situ*（rID 12685, DOI 10.53347/rID-12685）. Radiopaedia.org（搜尋摘要 accessed 2026-07-12）——ADH 為高風險、與 low-grade DCIS 共享特徵，粗針切片低估 DCIS 故建議手術切除;LCIS 為未來侵襲癌之雙側整體風險標記。

## 精確生成提示詞

```text
Create one professional Traditional Chinese radiology teaching Summary infographic, 16:9 landscape, opaque white background, navy headings and teal accents, large legible text, generous margins. Use clean conceptual illustrations, not fake patient scans. Do not add clinical claims, citations, invented source names, numerical thresholds or decorative molecular structures. Title exactly「ADH：影像與取樣各有限制」. Content and visual specification: Three panels「微鈣化可為線索」abstractdots;「切片只取部分組織」circlewithsmall sampled wedge;「影像－病理一致性」two documentscompared. Bottom「單靠 MG／US 不能可靠預測 upgrade；留意取樣低估。」No operationorVABefficacy claims. Footer exactly「教學示意圖｜待醫師覆核」. All anatomy schematics must be simplified and accurate; prefer relationship diagrams to uncertain realistic anatomy.
```

## 圖像修正提示詞

```text
本圖無額外編輯提示詞。
```
