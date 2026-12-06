---
source_concept: "[[concepts/cardiac-mri-iron-overload]]"
source_sha256: 635e8d79018b709c5f8f126908a33803a5edf90b281414d6856baa2cca1eceb9
name: Cardiac MRI — Iron Overload (T2*)
subspecialty:
  - CV
publish: false
review_status: needs-physician-review
---

# Cardiac MRI — Iron Overload (T2*)

原始筆記：[[concepts/cardiac-mri-iron-overload]]

> [!info] 教學式改寫草稿・待醫師覆核
> 本文沿用原稿引用與考題，未逐項重新查證；下列來源中的既有「accessed／實際查證」日期屬原稿紀錄，不代表本輪已開啟。此次僅重整與忠實改寫，不新增醫學來源。

## 先記方向，再讀數值

本篇要回答的是心肌鐵負荷如何量、如何追蹤，而非只背一個cutoff。先掌握原稿核心：T2*越低，代表鐵沉積越多；在thalassemia major的情境與較差預後相關。T1與T2方向的原文疑義另留核對，不和T2*混成同一規則。[^1][^2]

## 第一步：在可重複的位置量測

原稿用單一mid-ventricular short-axis，在LV中段室間隔放ROI，做多迴波gradient-echo T2* mapping。目的是避開心肺肝界面磁化率假影；原文還稱室間隔可代表全心、受心律干擾較少，這兩點的適用範圍需核對。[^2]

## 第二步：方向與分級一起讀

|原稿T2*|原稿解讀|
|---|---|
|>20 ms|正常|
|10–20 ms|輕中度鐵負荷|
|<10 ms|嚴重，心衰與心律不整風險增加|

原摘要另用<20 ms定義異常，20的邊界寫法不完全一致，需核對協定。不要把T2*下降讀成改善。R2*＝1000/T2*（T2*以ms表示）是倒數關係，報告必須標清數值與單位。1.5T、3T及序列參數會影響絕對值，原稿強調同機、同protocol追蹤。[^1][^2]

## 第三步：心鐵與肝鐵各自回答

肝鐵高時心肌T2*可能仍正常，反之亦然；因此同次評估也須分開解讀，不能由liver iron concentration推估心肌。原稿對thalassemia追蹤主張同時測心與肝。[^2]

## 第四步：為何無症狀仍需監測

反覆輸血的鐵負荷可累積於心肌、肝與內分泌器官。原稿指出心臟疾病是thalassemia major重要罹病與死亡原因，鐵沉積為可處理的核心病因，早期可能無症狀，因此用MRI T2*與ferritin定期追蹤，而非等症狀出現。及時鐵螯合與監測是原稿所述預防沉積及改善預後的方向。[^3]

所引統合分析含142篇，輸血依賴型β-thalassemia major心肌鐵沉積約25%、心血管併發症約42%；這是原研究群體的估計，不能直接套每位病人。[^3]

## 回顧：低T2*、同協定、心肝分讀

先確認量測品質及單位，再比較分級與趨勢；肝臟改善不能單獨證明心肌鐵負荷也改善。[^2]

## 待核對區

- 原稿「T1上升可見iron overload」及「T2 increase與T2* decrease方向不同」存在重大方向疑義，須回MCQ與所引review核對；本稿保留原主張於此，未另添加未查證的替代數值或方向。

- 原文<20異常與10–20輕中度／>20正常在20處邊界不一致；分級亦需限定磁場與協定。室間隔代表全心、心律干擾較少，以及鐵沉積稱「可逆」的條件需原來源確認，不能等同任何階段都完全恢復。

### 參考來源
[^1]: 2019 交換考詳解；Cardiovascular MRI: 150 MCQ, P. 73。
[^2]: **Tier 1** Fernandes JL. *MRI for Iron Overload in Thalassemia*. Hematol Oncol Clin North Am 2018;32(2):277-295（據 PubMed，DOI [10.1016/j.hoc.2017.11.012](https://doi.org/10.1016/j.hoc.2017.11.012)；實際查證 accessed 2026-07-04）——回顧 MRI 以 T2*/T2 relaxometry 非侵入評估心肌與肝臟鐵沉積之方法與臨床應用，佐證室間隔 T2* mapping、T2* <20 ms 異常、心肝鐵須分開判讀之考點。原「官方/150 MCQ」弱來源已由本次 DOI Tier 1 查核升級。
[^3]: **Tier 1** Koohi F, Kazemi T, Miri-Moghaddam E. *Cardiac complications and iron overload in beta thalassemia major patients—a systematic review and meta-analysis*. Ann Hematol 2019;98(6):1323-1331（據 PubMed，DOI [10.1007/s00277-019-03618-w](https://doi.org/10.1007/s00277-019-03618-w)；實際查證 accessed 2026-07-04）——統合 142 篇研究，估算心肌鐵過載（T2* <20 ms）盛行率約 25%、心血管併發症約 42%，佐證流病與自然史之非影像臨床重點。

## 考題
```dataview
list from #交換 where contains(concepts, "cardiac-mri-iron-overload")
```
