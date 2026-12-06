---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-23
source_concept: bone-marrow
source_sha256: 0db56c8ef52ef7645f3e6c2cab05efd2d33638c4352f2c05c7ae140f138dc7df
generation_method: builtin-imagegen
---

# 紅骨髓：也含脂肪，也會像腫塊

![[summary-graphics/images/batch40-20260923-bone-marrow-v1.png]]

來源與考題：[[concepts/bone-marrow]]
圖片管理：[[summary-graphics/assets/asset-3da1e90f625d948a]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

T1 灰階示意為紅骨髓較肌肉亮；造血與脂肪成分、局灶外觀及化學位移／分布提醒可讀。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: 骨髓 MRI（Radiopaedia *bone marrow*／MSK MRI 文獻）：紅髓可局灶/島狀似腫塊、含脂肪細胞;conversion 末梢→中軸、reconversion 逆向但型態不固定;成人紅髓存中軸與近端長骨;與腫瘤鑑別需 T1/化學位移。
[^2]: Tier 2／教學文獻彙整：紅髓約 40% 脂肪、40% 水、20% 蛋白，黃髓約 80% 脂肪、15% 水、5% 蛋白；黃髓 T1 與皮下脂肪相當；chemical shift opposed-phase 紅髓掉訊號、腫瘤取代後不掉，>20–25% 訊號下降提示含微觀脂肪（非取代性）。ECR EPOS poster *Bone marrow: normal and pathologic aspects in MRI* / *Imaging spectrum of normal bone marrow on MRI*（epos.myesr.org, ECR 2012/2018）。
[^3]: Tier 2（PMC 全文）Nouh MR, Eid AF. *Magnetic resonance imaging of the spinal marrow: basic understanding of the normal marrow pattern and its variant.* World J Radiol. 2015;7(12):448-458. PMC4697119. 紅髓 T1 須高於椎間盤與肌肉、低於脂肪；conversion 周邊→中央、約 25–30 歲完成、腰椎殘留紅髓；reconversion 斑塊不對稱；chemical shift 20% 訊號下降門檻；gadolinium 增強 35 歲後 <35%。
[^4]: Tier 2（教學參考）Radsource MRI Web Clinic *Evaluating the Varied Appearances of Normal and Abnormal Marrow*（radsource.us）：成人正常骨髓 T1 應高於鄰近椎間盤／肌肉，低於即疑取代性病變；T2 FSE 對瀰漫病變不可靠；浸潤型態分瀰漫（白血病/瀰漫型骨髓瘤）、variegated、局灶（轉移/局灶骨髓瘤）。
[^5]: Tier 2（全文）Akman B, Ata Korkmaz HA, Sarı A. *Efficacy of chemical shift MRI for differentiating diffuse red bone marrow reconversion and hematological malignancies.* Turk J Med Sci. 2019;49(2):644-652. PMC7018244. SIR（opposed/in-phase）cut-off 0.82 區分紅髓 reconversion 與血液惡性腫瘤，敏感度 83.3%、特異度 87%；各組數值文獻間分歧，僅供參考。
[^6]: Tier 2（教學／全文彙整）DWI／ADC：惡性浸潤高 b 值 DWI 高訊號、ADC 偏低；良性 reconversion／水腫 ADC 較高；造血肥厚與發炎亦可 DWI 高訊號，視覺判讀不具特異性，須量化 ADC。Bull's-eye sign（T1 病灶中央保有脂肪點）對良性敏感度 ~95%、特異度 ~99.5%。來源：Egyptian J Radiol Nucl Med 2019;50:17（DWI 紅髓 vs 浸潤，ejrnm.springeropen.com）；Radsource MRI Web Clinic（bull's-eye sign）。
[^7]: **Tier 1（全文已讀，via 個人訂閱 pubs.rsna.org，accessed 2026-07-01）** *How I Do It: MRI of the Bone with Marrow-specific Sequences*. Radiology 2024. DOI 10.1148/radiol.242371。重點：**T1 FSE 為骨髓評估首選序列**（對比解析度與訊噪比最佳），Dixon 序列為替代方案（脂水分離精確、可定量脂肪分率）；取代性病灶於 T1 呈**邊界清楚**低訊號（正常紅髓多邊界不清）；chemical shift 場強別門檻：**訊號下降 >20%（1.5T）／>25%（3.0T）**提示正常紅髓（非取代）；極小取代性病灶可於 opposed-phase 周邊見 **etching（勾邊）偽影**作為輔助線索。

## 精確生成提示詞

```text
Use case scientific-educational. ONE landscape 16:9 Traditional Chinese medical teaching infographic. White background navy titles teal accents, large readable labels with ample spacing. Title「紅骨髓：也含脂肪，也會像腫塊」. One marrow magnification with red hematopoietic cells mixed yellowfatcells「紅髓不是純造血組織」. Three cards「可呈局灶」「T1 與肌肉比較」「合看化學位移與分布」. Bottom「紅髓與腫瘤可能重疊，不能單憑外形判斷。」. STRICT: only specified claims. No invented anatomy, extra text, treatment algorithm or thresholds. All visuals labelled schematics, no simulated patient scans. Footer MUST exactly「教學示意圖｜待醫師覆核」visible with margin.
```

## 圖像修正提示詞

```text
Replace the two red colored texture squares labeled T1 with two neutral gray swatches and retain the labels「紅骨髓（T1）」and「肌肉（T1）」. Marrow swatch moderately lighter than muscle. Add small「訊號比較示意」. Keep the rest including footer; no real scans.
```
