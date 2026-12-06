---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-24
source_concept: vacuum-assisted-breast-biopsy
source_sha256: 359ce5889428d79d1f7189239e1cc9d6f466df64ae4c78ff01e6672723f96909
generation_method: builtin-imagegen
---

# 真空輔助乳房切片：取樣後仍需核對

![[summary-graphics/images/batch40-20260924-vacuum-assisted-breast-biopsy-v1.png]]

來源與考題：[[concepts/vacuum-assisted-breast-biopsy]]
圖片管理：[[summary-graphics/assets/asset-0c1e95ffc8e9301d]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

已將程序解剖改成定位、檢體、marker 圖示，避免錯誤針道；讀回殘餘惡性提醒。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: 官方 2017 詳解；Diagnostic Imaging: Breast (Berg et al. 2006) V-2-27~95：Liberman et al. 報告 VABB 完全移除微鈣化後,手術時仍約 **80%** 有殘餘癌。
[^2]: **Tier 1** Rageth CJ, O'Flynn EA, Comstock C, et al. *First International Consensus Conference on lesions of uncertain malignant potential in the breast (B3 lesions)*. Breast Cancer Res Treat 2016;159(2):203-13（據 PubMed，DOI [10.1007/s10549-016-3935-4](https://doi.org/10.1007/s10549-016-3935-4)；PMC5012144；Consensus；實際查證 accessed 2026-07-04）——B3 病灶（ADH、FEA、classical LN、papillary lesion、benign phyllodes、radial scar）處置共識：**FEA/LN/PL/RS 於 core/VAB 診斷後建議以治療性 VAB 切除影像可見病灶（不再逕行開刀）＋5 年追蹤影像；ADH 與 phyllodes 原則上仍首選開刀切除**；精選 B3 以治療性 VAB 取代第一線手術為可接受替代。佐證本卡 ADH 殘餘須開刀、classic LN 可追蹤、DCIS 須手術之 B3 處置邏輯。原「官方詳解」引用已由本次 Breast Cancer Res Treat DOI Tier 1 補全。
[^3]: 2019 交換考詳解；Liberman L, Berg WA. In: Breast MRI. 2005. Chapter 15, p.238-255；Berg WA, Birdwell RL, et al. Diagnostic Imaging: Breast. Part V, section 2, V2-2~2-45. 2006。
[^4]: Weerakkody Y, et al. *Stereotactic breast biopsy*. Radiopaedia, rID-15231, DOI 10.53347/rID-15231——**以乳攝導引經皮取樣，為病灶最佳見於乳攝時之首選切片法（微鈣化最常見、亦含 architectural distortion／無超音波對應之 asymmetry/mass）、用於 BI-RADS 4/5**；設備含 vacuum-assisted core needle、俯臥或坐姿——佐證 VAB 針對乳攝鈣化之立體定位切片。

## 精確生成提示詞

```text
Create one professional Traditional Chinese radiology teaching Summary infographic, 16:9 landscape, opaque white background, navy headings and teal accents, large legible text, generous margins. Use clean conceptual illustrations, not fake patient scans. Do not add clinical claims, citations, invented source names, numerical thresholds or decorative molecular structures. Title exactly「真空輔助乳房切片：取樣後仍需核對」. Content and visual specification: Three conceptualcards「影像定位 → 組織取樣 → Marker 標記」no needlesprocedure. Highlight bottom「看不到殘餘鈣化 ≠ 已排除殘餘惡性」. Smalltext「後續依病理與影像一致性評估。」No stats, BI-RADS thresholds or fixedtreatment. Footer exactly「教學示意圖｜待醫師覆核」. All anatomy schematics must be simplified and accurate; prefer relationship diagrams to uncertain realistic anatomy.
```

## 圖像修正提示詞

```text
Edit this infographic to correct the identified error. Keep Traditional Chinese, 16:9 opaque white background, navy/teal style. Replace all 3 detailed breast procedural illustrations with abstract icons: 1 target with crosshair; 2 tissue sample pieces in dish; 3 small metal marker icon. No needle insertion anatomy, no realistic procedure. Preserve all text and footer. Footer exactly 教學示意圖｜待醫師覆核. Do not add extra claims.
```
