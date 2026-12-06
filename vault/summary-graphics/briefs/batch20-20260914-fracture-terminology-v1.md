---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-14
source_concept: fracture-terminology
source_sha256: 9b6cb9ea1ce9b52e98eba581c9c96f9c90a56cf83e5a55deb0f6e799939ead40
generation_method: builtin-imagegen
---

# 骨折機轉：骨質與負荷一起看

![[summary-graphics/images/batch20-20260914-fracture-terminology-v1.png]]

來源與考題：[[concepts/fracture-terminology]]
圖片管理：[[summary-graphics/assets/asset-c32813a1bb5d0c46]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

三種骨質背景與負荷的文字及圖示相符；骨折線形狀僅為示意。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: 官方 2020 詳解（題目所引，Emergency Radiology: The Requisites, 7th ed., Ch.4, Box 4-2）——開放性骨折與外界相通；蝴蝶狀骨片為近/遠端骨折片間之三角/楔形骨片、非撕脫性骨折。與 [^3] STATdx 一致。
[^2]: Gaillard F, et al. *Stress fracture*. Radiopaedia, rID-7542, DOI 10.53347/rID-7542（輔助來源）——fatigue fracture＝abnormal stresses on normal bone（運動員/跑者/新兵）；insufficiency fracture＝normal stresses on abnormal bone（女性/老人）；pathological fracture 保留給局部骨病灶處骨折。
[^3]: **Tier 1** Cheung KK, Griffith JF. *Bone Fracture*（Ultrasound, Dx）. STATdx, Elsevier, updated 12/12/24（6 refs；實際查證 accessed 2026-07-03）——定義：fracture＝皮質＋小樑之外傷性不連續；**stress fx＝正常骨受過度反覆 submaximal 負荷；insufficiency fx＝瀰漫弱化骨受正常負荷（骨鬆/腎骨病/雙磷酸鹽）；pathologic fx＝局部弱化骨（腫瘤/感染/放射）受正常負荷**；trabecular micro-fx/stress reaction＝MR 骨髓水腫無明確骨折線；X 光漏診率（肋 85%/鼻 50%/舟狀 15%/兒童肘 25%/軟骨 100%/骨鬆股橈 <5%）、**MR 為偵測金標準**、US 對淺表骨與 stress fx 有角色；癒合級聯（血腫→軟/硬骨痂→重塑）。原「官方/Radiopaedia」弱來源已由本次 STATdx Tier 1 查核升級。

## 精確生成提示詞

```text
Use case scientific-educational. Generate ONE polished Traditional Chinese radiology summary infographic, landscape 16:9, white background navy title teal accent, spacious readable text. All images pedagogical schematics not patient scans. Title「骨折機轉：骨質與負荷一起看」. Three columns simple bone-load schematics.「Fatigue」 normalbone many repeated arrows text「正常骨＋過度反覆負荷」.「Insufficiency」 porousbone ordinary arrow text「弱化骨＋正常負荷」.「Pathologic」 bone focal lesion ordinary arrow text「局部病灶弱化骨」. Bottom「用骨質背景與受力方式釐清用語。」 No treatment. Use ONLY the specified claims and labels, no invented findings thresholds therapy recommendations sources or logos. All Chinese Traditional. Footer exactly「教學示意圖｜待醫師覆核」. Ensure scientifically correct relationships and legible labels.
```
