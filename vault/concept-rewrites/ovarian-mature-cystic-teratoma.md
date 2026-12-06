---
source_concept: ovarian-mature-cystic-teratoma
source_sha256: 3dd4ebbc41ed0d38716e42d5d8f265612516d661f4cfe8baf80e6b7997e21c75
publish: false
review_status: needs-physician-review
---

原筆記：[[concepts/ovarian-mature-cystic-teratoma]]

> [!warning] 教學式改寫草稿・待醫師覆核
> 原文引用與考題保留；本輪重新查證範圍另列於文末。未逐項重新核實的原主張不可視為已驗證。

# 成熟囊性畸胎瘤：先證明脂肪，再評估軟組織

## 閱讀路線

先區分T1高訊號是脂肪還是血，再把CT、MR與US徵象互相對照；最後看是否有不尋常的實質成分，避免只因「有脂肪」便認定成熟、良性。

## 1. T1亮還不夠，要看脂肪抑制

原稿核心線索是CT負值脂肪密度，或MR **T1高且fat-sat可抑制**。脂肪浮在液體上可形成 **fat-fluid level**，CT也可見壁鈣化、牙齒或骨骼成分。[^1][^2]

若T1高訊號在脂抑後仍保留，應回到含血病灶鑑別，參照[[ovarian-lesion-t2-signal]]。原文把T2 shading連到endometrioma，而不是成熟囊性畸胎瘤的典型徵象。[^2]

## 2. 把各模態的結構拼在一起

成熟囊性畸胎瘤原描述為境界清楚的囊性腫塊，內有脂肪及Rokitansky protuberance，可含牙、骨、毛髮；另列皮脂／毛髮球與dermoid plug。[^2]

US的 **tip of the iceberg** 是強烈後方衰減，原稿連到Rokitansky結節；**dermoid mesh** 為點線狀高回音。這些與fat-fluid level、脂肪及鈣化互相佐證。[^2] 原稿「T2WI shadowing（shading）」混用了用語；MRI的shading與US的後方聲影／衰減應分開。

## 3. 脂肪提示類型，不能單獨保證成熟度

原文已提醒 **immature teratoma也可含脂肪**。大量軟組織、顯著實質強化、快速增大或大範圍不規則實質，需警覺未成熟畸胎瘤或惡性轉化。[^2] 這些是提高疑慮的組合，不能把正常Rokitansky結節與任何軟組織一律判惡性。

原稿「含脂肪非畸胎瘤獨有」後接「未成熟畸胎瘤也有」，例子本身仍屬畸胎瘤；本輪將原句的重點限在 **不能由脂肪判定成熟型**，不額外編造其他病種清單。

## 4. 臨床背景與影像風險一起看

原稿列年輕女性常見卵巢生殖細胞腫瘤之一，由三胚層成熟組織構成，良性、多單側、慢生長且常偶然發現；較大者可能扭轉、破裂或壓迫而急性發作。[^2]

惡性轉化原列約 **1–2%**，多為鱗狀細胞癌，較常於年長與大腫瘤。原文以手術切除、可保留卵巢的囊腫摘除及良好預後作結，但沒有觀察／手術的完整適應條件，本輪不把它改成所有無症狀病人都需手術。[^2]

## 覆核範圍

本輪未新增來源或事實；保留所有原引用與Dataview，重整脂肪驗證、成熟度及shading用語。原文把shading完全歸因鐵質沉積的機轉簡化，也尚未重新核實。


### 原筆記參考來源（原樣保留）

[^1]: 2019 交換考詳解；Hricak H. Diagnostic Imaging: Gynecology. 2007。
[^2]: **Tier 1** Damarey B, Farine MO, Vinatier D, et al. *Mature and immature ovarian teratomas: US, CT and MR imaging features*. J Radiol 2010;91(1 Pt 1):27-36（據 PubMed，DOI [10.1016/s0221-0363(10)70003-2](https://doi.org/10.1016/s0221-0363(10)70003-2)；實際查證 accessed 2026-07-04）——回顧成熟與未成熟卵巢畸胎瘤之 US/CT/MRI 特徵，強調含脂肪為診斷線索但非畸胎瘤獨有、需與未成熟畸胎瘤區分（後者常見顯著強化），佐證脂肪徵象、fat-fluid level、鈣化與良惡性辨別之考點。原「Hricak Gynecology」弱來源已由本次 DOI Tier 1 查核升級。


## 考題
```dataview
list from #交換 where contains(concepts, "ovarian-mature-cystic-teratoma")
```
