---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-14
source_concept: atlantodental-interval
source_sha256: 1101286742eda9be1dba1e41747fb0bbe3d03e93f697e48e24e8e63d81915b25
generation_method: builtin-imagegen
---

# AADI 與 PADI：量的位置不同

![[summary-graphics/images/batch20-20260914-atlantodental-interval-v1.png]]

來源與考題：[[concepts/atlantodental-interval]]
圖片管理：[[summary-graphics/assets/asset-fabbd8acb669b632]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

已修正前後方被誤標為頭尾側的錯誤，改成三個量測端點示意；AADI／PADI 的端點文字與箭頭相符，不按解剖比例。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: *Atlantodental interval*. Radiopaedia.org（實際查證 accessed 2026-06-17）：前 ADI（AADI）X 光正常 成人男 <3 mm／女 <2.5 mm／**兒童 <5 mm**；CT 成人 <2 mm／兒童 <2.6 mm；後 ADI（PADI）正常 >15 mm。增大見於 RA/Down/創傷/Grisel。
[^2]: Morimoto LR, Kase DT, Esmanhotto PG, et al. *Imaging Assessment of Nontraumatic Pathologic Conditions at the Craniovertebral Junction: A Comprehensive Review*. RadioGraphics. 2024;44(5):e230137. https://doi.org/10.1148/rg.230137 （**全文實際查證 accessed 2026-06-17**）：寰齒間隙（前弓↔齒突）正常 **X 光 成人 ≤3 mm、兒童 ≤5 mm**；**CT 成人 ≤2 mm**（參考值小於 X 光）；強調 **dynamic／lateral view** 評估外傷與非外傷性脫位/不穩；非外傷病因含先天韌帶鬆弛、Grisel、RA/AS/crystal deposition 致寰樞不穩與脊髓壓迫。（Based on articles retrieved from PubMed）
[^3]: Boden 標準（PADI／SAC）— 經 emedicine（Medscape, *Rheumatoid Arthritis of the Cervical Spine*；*Atlantoaxial Instability Workup*）及 PMC 回顧（*Cervical spine instability in the course of rheumatoid arthritis – imaging methods*, PMC5647537；*Radiological assessment and surgical management of cervical spine involvement in RA*, PMC9898347）交叉查證，**依摘要/回顧層級、未讀 Boden 1993 原文**（accessed 2026-06-29）：PADI＝齒突後緣↔C1 後弓，等同 SAC，正常約 19–27 mm；**PADI <14 mm 對神經缺損敏感度 97%**，>14 mm 對無缺損陰性預測值約 94%；<14 mm 建議 MRI、常為手術固定指標；術前 PADI <10 mm 神經恢復不佳。原始：Boden SD, et al. *J Bone Joint Surg Am*. 1993;75(9):1282-1297. https://doi.org/10.2106/00004623-199309000-00004
[^4]: 橫韌帶量化閾值與 rule of Spence — 經 emedicine（Medscape, *Atlantoaxial Instability Workup: Plain Radiography*）與 Fiester P, et al. *Utility of Anterior Atlantodens Interval Widening on Cervical Spine CT for Assessing Transverse Atlantal Ligament Injury*. Clin Spine Surg/Global Spine J 系列, 2023, https://doi.org/10.1177/21925682221081211 （**依摘要層級、未讀全文**，accessed 2026-06-29）：AADI **≥5 mm** 提示橫韌帶鬆弛/斷裂或齒突畸形；**≥7 mm** 提示橫韌帶完全斷裂；Jefferson 骨折側塊外突總和 **>6.9 mm**（rule of Spence）提示橫韌帶斷裂。
[^5]: os odontoideum／Down 症動態評估 — Radiopaedia *Os odontoideum* 與 emedicine（Medscape, *Atlantoaxial Instability in Down Syndrome*）、PMC 回顧（*A Review of the Diagnosis and Treatment of Atlantoaxial Dislocations*, PMC4111952）交叉查證（**開放全文/摘要層級已讀**，accessed 2026-06-29）：Down 症寰樞不穩源於韌帶鬆弛＋齒突發育異常，盛行率約 10–20%；診斷須**屈伸動態側位**，僅屈曲位顯現之 AADI 增寬／PADI 縮小；os odontoideum 為游離齒突小骨、皮質緣光滑圓鈍，須與急性齒突骨折鑑別。

## 精確生成提示詞

```text
Use case scientific-educational. Generate ONE polished Traditional Chinese radiology summary infographic, landscape 16:9, white background navy title teal accent, spacious readable text. All images pedagogical schematics not patient scans. Title「AADI 與 PADI：量的位置不同」. Clean sagittal diagram C1 anterior arch anterior to dens, posterior arch posterior to canal. Explicit left anterior right posterior. AADI arrow ONLY from posterior cortex anterior arch to anterior dens cortex. PADI arrow ONLY from posterior dens cortex to anterior cortex posterior arch. Labels「AADI：前弓後緣 ↔ 齒突前緣」「PADI：齒突後緣 ↔ 後弓前緣」. No numeric thresholds. Footerextra「參考值需區分年齡、姿勢與檢查方式。」 Use ONLY the specified claims and labels, no invented findings thresholds therapy recommendations sources or logos. All Chinese Traditional. Footer exactly「教學示意圖｜待醫師覆核」. Ensure scientifically correct relationships and legible labels.
```
