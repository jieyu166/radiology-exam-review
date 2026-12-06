---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-23
source_concept: renal-vascular-anatomy
source_sha256: e8a1768d389cfee17076890bb46c55f332cd24d29bf2c5bebf49df43435fda5e
generation_method: builtin-imagegen
---

# 腎動脈分支：沿路徑記位置

![[summary-graphics/images/batch40-20260923-renal-vascular-anatomy-v1.png]]

來源與考題：[[concepts/renal-vascular-anatomy]]
圖片管理：[[summary-graphics/assets/asset-e5cd422ea84e6024]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

節段→葉間→弓形→小葉間順序；改抽象分支及位置文字，避免錯置髓質內血管。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: *Applied Radiological Anatomy*, The renal tract and retroperitoneum chapter（2018 交換考題詳解 p.138 引用；Tier 2 教科書）。腎動脈前division供應上下兩極；節段動脈於腎門分出後續分葉間動脈(走行錐體間)、弓形動脈(錐體基底部)、小葉間動脈；弓形動脈各自獨立成弓不互相吻合；腎靜脈位於腎盂前方；左腎靜脈位於主動脈前方。
[^2]: **Tier 1** Türkvatan A, Akinci S, Yildiz S, Olçer T, Cumhur T. *Multidetector computed tomography for preoperative evaluation of vascular anatomy in living renal donors*. Surg Radiol Anat 2008;31(4):227-235（據 PubMed，DOI [10.1007/s00276-008-0428-0](https://doi.org/10.1007/s00276-008-0428-0)；實際查證 accessed 2026-07-04）——Surgical and Radiologic Anatomy 影像解剖研究：雙期（動脈＋腎實質期）MDCT 血管攝影對腎動脈變異（副動脈、早期分叉）及主要腎靜脈變異（副靜脈、晚期匯合、環主動脈/主動脈後左腎靜脈）敏感度/特異度達 100%，惟小口徑靜脈變異敏感度約 79%；為術前腎血管地圖之標準影像判讀依據。原「Applied Radiological Anatomy 教科書」弱來源已由本次 DOI Tier 1 查核升級。

## 精確生成提示詞

```text
Use case scientific-educational. ONE landscape 16:9 Traditional Chinese medical teaching infographic. White background navy titles teal accents, large readable labels with ample spacing. Title「腎動脈分支：沿路徑記位置」. Abstract branching tree noorgangeometry:「節段動脈」→「葉間動脈」→「弓形動脈」→「小葉間動脈」. Underinterlobar「錐體之間」 underarcuate「皮髓質交界」. Bottom「名稱相近，位置不同；示意非精確血管比例。」. STRICT: only specified claims. No invented anatomy, extra text, treatment algorithm or thresholds. All visuals labelled schematics, no simulated patient scans. Footer MUST exactly「教學示意圖｜待醫師覆核」visible with margin.
```

## 圖像修正提示詞

```text
Replace all kidney anatomy pictures with four simple red branching vessel icons, not placed in organs. Preserve sequence 節段動脈 → 葉間動脈 → 弓形動脈 → 小葉間動脈. Under second show「錐體之間」, third「皮髓質交界」, fourth「向皮質分支」. Footer and title unchanged. This is a topology chart, no actual anatomy implied.
```
