---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-23
source_concept: prostate-zonal-anatomy
source_sha256: 0486a75418f572ad5057b37271c2cc1ba355b7b9b5e404f95fa3a55107cfd430
generation_method: builtin-imagegen
---

# 攝護腺分區：位置與常見病變

![[summary-graphics/images/batch40-20260923-prostate-zonal-anatomy-v1.png]]

來源與考題：[[concepts/prostate-zonal-anatomy]]
圖片管理：[[summary-graphics/assets/asset-52a2ac8850e8eaac]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

PZ 後外側、TZ 尿道周圍、CZ 射精管周圍改為各別關係圖示；保留癌／BPH 好發而非排他條件。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: **Tier 1** To'o K, Fan RE. *Prostate*（Ultrasound, Pelvis, Anatomy）. STATdx，last updated 2021-07-01. Elsevier（實際查證 accessed 2026-07-03，7 references）：McNeal 分區 PZ(~70% 腺體、後外側、癌 70–75%)/TZ(~25%、BPH 主源、癌 20–25%)/CZ(~5–10%、環射精管、癌<5%)/periurethral(<1%、BPH)/AFS(非腺體、可達 1/3 質量)；**capsule 為濃縮纖維肌肉帶非真被膜、基部缺如尖部界線不清**；**pseudocapsule/surgical capsule＝TZ-PZ 交界受壓組織、corpora amylacea 鈣化 highlight**；癌分布 75% PZ/20% TZ/5% CZ、BPH 壓迫 CZ/PZ；EPE 徵象 NVB 不對稱/rectoprostatic angle 消失/輪廓突出；PZ 較內腺回音高、80% PZ 癌低回音；體積 W×H×L×0.523、>40 g 腫大。
[^2]: 官方 2020 詳解（題目所引）；原引 *MR Imaging of Prostate Zonal Anatomy*. Radiol Clin North Am 2018;56:197-209——「prostate capsule」為部分包覆之外層薄暗環（前方尖部不完整）、非真被膜；TZ-PZ 交界之帶稱假被膜（pseudocapsule/surgical capsule），組織學亦無真被膜，已由 [^1] STATdx 一手來源查核並補強分區腺體比例、癌分布與 EPE 判讀。
[^3]: *Prostate*. Radiopaedia.org（rID-26055；經實際查證 accessed 2026-07-09）：Zonal anatomy 段載明「Benign prostatic hypertrophy occurs in the transition zone」「The majority (70%) of prostatic tumors occur in the peripheral zone」「About 20% of prostatic cancers come from transition zone」，佐證 BPH 好發移行區、前列腺癌好發周邊區之考點。

## 精確生成提示詞

```text
Use case scientific-educational. ONE landscape 16:9 Traditional Chinese medical teaching infographic. White background navy titles teal accents, large readable labels with ample spacing. Title「攝護腺分區：位置與常見病變」. Three abstract labeledzones cards noanatomicalpercent pie.「PZ 周邊區：後外側」「TZ 移行區：尿道周圍」「CZ 中央區：射精管周圍」. Associations thinlines「PZ：癌常見起源」「TZ：BPH 主要起源」. Bottom「好發位置不是排他條件；勿把 CZ 與 TZ 混同。」. STRICT: only specified claims. No invented anatomy, extra text, treatment algorithm or thresholds. All visuals labelled schematics, no simulated patient scans. Footer MUST exactly「教學示意圖｜待醫師覆核」visible with margin.
```

## 圖像修正提示詞

```text
Replace all three anatomical cross-section drawings with conceptual icons only: PZ show a simple blue crescent labeled「後外側」; TZ show a yellow ring around an abstract tube labeled「尿道周圍」; CZ show a purple region around TWO small abstract tubes labeled「射精管周圍」. These are separated icons NOT an anatomical cross-section, label「位置關係示意，非解剖切面」. Preserve all headings, PZ cancer / TZ BPH text and footer.
```
