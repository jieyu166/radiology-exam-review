---
publish: false
subspecialty:
  - ABD
source_concept: abdominal-sarcoidosis
source_sha256: 7ecceac4d73b65c6b13946e35e09a6bcd7afc4335a4f620e60f9c20e540abb8d
status: physician-reviewed
date: 2026-09-24
generation_method: builtin-imagegen
---

# 腹部 Sarcoidosis：Summary 圖 v2

![[summary-graphics/images/abd-abdominal-sarcoidosis-v2.png]]

來源：[[concepts/abdominal-sarcoidosis]]
圖片管理：[[summary-graphics/assets/asset-f823329530aedfcc]]

## 更新重點與覆核

- [x] 一般 sarcoidosis 族群，肝脾腫大比可見結節常見。
- [x] 脾約 15%／肝約 5% 的結節比例僅代表同一 CT 系列，不混用各研究分母。
- [x] 保留已知肝受累／肝功能異常族群的排序差異。
- [x] MRI 典型低訊號、早期顯著與延遲期變淡；保留大型／融合結節及 CT 時相文獻分歧。
- [x] 淋巴結分布、與 lymphoma 重疊及胸片（chest X-ray）正常不能排除腹部 sarcoidosis。

圖像已讀回文字、比例與布局，醫師已於本對話明確確認審核；本輪文字修正依醫師指示。原 concept 醫學內容未修改，只更新 Summary 圖區塊。舊 v1 與公開 URL 保留在資產版本紀錄；v2 已上傳 Cloudflare 並部署 GitHub Pages；線上已確認顯示醫師已覆核 v2。
既有 brief 已更新，舊版完整備份在 docs/reports/abdominal-sarcoidosis-v2-20260924/brief-before.md。

## 來源

以 2026-09-24 使用者更新的 concept 為主要內容來源，原文完整引用與分歧請由上方連結回查；本次不宣稱重新閱讀全部全文。
另核對原著摘要：[CT 研究 PMID 8208972](https://pubmed.ncbi.nlm.nih.gov/8208972/)；[MRI 研究 PMID 7949680](https://pubmed.ncbi.nlm.nih.gov/7949680/)。

## 醫師覆核題目

- [[questions/2018/2018-365]]

## 生成提示詞

```text
Edit the supplied abdominal sarcoidosis Summary infographic into an updated, readable Traditional Chinese medical teaching infographic. Preserve navy/teal palette and clean opaque white background, 16:9 landscape, high-resolution large text. Redesign layout to fit new content. No fake patient scans. Simple liver/spleen icons and abstract lymph node dots only, no detailed vessel anatomy. Exact content:
TITLE 腹部 Sarcoidosis：腫大比結節常見
Top prominent banner 一般 sarcoidosis 族群：肝、脾最常見 CT 異常是腫大。
LEFT card header 常見程度
Large smooth enlarged liver and spleen icons WITHOUT nodules as the dominant illustration.
Text 脾腫大 > 脾結節 ; 肝腫大 > 肝結節
Small separate comparison with two plain bars labelled 結節：脾約 15%｜肝約 5%
Small caption 同一 CT 系列；不是所有族群的固定比例。
MIDDLE card header 結節：看訊號，也看時相
Tiny conceptual liver/spleen with dark dots, secondary visual only.
Text CT：低密度、無周邊增強
MRI：典型 T1／T2 低訊號
T2 FS、早期動態期較清楚
延遲期可變得不明顯
Small amber note 大型／融合結節 T2 可偏高；CT 時相描述有文獻分歧。
RIGHT card header 淋巴結與鑑別
Simple separated green dots.
Text 常見：celiac、肝門、主動脈旁
較小、分散；較少融合或 retrocrural
Lymphoma 常較大、融合；影像仍有重疊
Bottom two full-width reminder strips:
族群會改變排序：已知肝受累／肝功能異常者，結節或肝硬化型態可更突出。
胸片正常不能排除；影像難區分 lymphoma、轉移或感染時，仍需組織確認。
Footer 教學示意圖｜依 2026-09-24 筆記更新｜待醫師覆核
No other statistics, no treatment recommendation, no extra paragraphs. Use arrows for relative frequency only, not progression. Do not depict nodules as the most common finding.

--- Revision ---
Make ONE precise edit: in the lower-left frequency comparison box, REMOVE both horizontal progress bars entirely. Keep the text 結節： 脾約 15% 肝約 5% and the study qualifier below, neatly arranged. Do not replace bars with any chart. Preserve ALL other text, icons, layout, footer and opaque white background exactly. No additional changes.

--- Revision ---
Edit ONLY the bottom reminder strip text. Replace it with exactly two legible lines: 胸片（chest X-ray）正常不能排除腹部 sarcoidosis。 and 影像難區分 lymphoma、轉移或感染時，仍需組織確認。 Expand strip slightly if needed but keep footer fully visible. Preserve all other content, no charts, opaque white.

--- Revision ---
Precise text revision, preserve ALL three main panels exactly. Bottom area must have THREE compact horizontal reminder lines (restore missing population caveat): 1 族群會改變排序：已知肝受累／肝功能異常者，結節或肝硬化型態可更突出。 2 胸片（chest X-ray）正常不能排除腹部 sarcoidosis。 3 影像難區分 lymphoma、轉移或感染時，仍需組織確認。 Make each strip slightly shorter vertically to fit. Footer replace 待醫師覆核 with 醫師已覆核, full footer 教學示意圖｜依 2026-09-24 筆記更新｜醫師已覆核. Do not remove any caveat. Keep white background and all text fully visible.
```

## 公開圖片

[Cloudflare v2](https://img-hosting.jieyu166.workers.dev/i/f0uggmc.png)

部署提交：e3d7dcc。
[GitHub Actions 部署成功](https://github.com/jieyu166/radiology-exam-review/actions/runs/35954630612)
