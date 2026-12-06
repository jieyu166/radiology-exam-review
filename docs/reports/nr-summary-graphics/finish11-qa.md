# NR 追加 11 圖：來源與視覺 QA

日期：2026-09-06。使用內建 imagegen；精確初始提示位於同目錄 `<slug>-final-prompt.txt`，定點修改另存 edit 提示。所有成品均為教學示意、醫師覆核前草稿；原 concepts 未修改。

## 來源與限定

各 brief 的「本輪來源讀回」保留逐篇文獻 URL 與實際讀回範圍。本輪使用期刊文章及可讀索引全文；PMC 部分直接頁面有存取阻礙，沒有將該阻礙宣稱為成功直接全文讀取，沒有下載 PDF。

- Intraventricular tumors：將 choroid plexus tumor 收窄為 papilloma，保留年齡、位置與鈣化限定。
- Perimesencephalic SAH：CT 時點仍重要；採 2025 年序列 CT 研究，將絕對化的再分布說法改為「72 小時內再分布不一定改變分型」。
- SCD：刪除未讀回的 rabbit ears，保留 inverted V sign。
- EAC DDx：carcinoma 收窄為軟組織腫塊可伴骨侵蝕；NOE 使用已讀回的年長糖尿病族群。
- VBD：使用「可無症狀」及「可伴附壁血栓」，移除多數、不強化等未充分讀回限定。

## 逐圖選版與讀回

| 題目 | 選版 | AI 視覺讀回 |
|---|---|---|
| Intraventricular tumors | v1 | 四欄內容完整，沒有額外病名或新增盛行率。 |
| Perimesencephalic SAH | v1 | 中腦前方 cistern 出血示意，72 小時與血管影像警語正確。 |
| Rhombencephalosynapsis | v1 | 跨中線連續 folia、無獨立 vermis 的示意；五點文字完整。 |
| Spinal dural AVF | v2 | 刪除 v1 不合理的雙排椎體，保留脊髓高訊號與表面迂曲血管；flow void 可缺如仍保留。 |
| Sturge-Weber syndrome | v1 | 分區示意明示非同一切面，表面血管、tram-track、脈絡叢與增強分開呈現。 |
| SCD | v1 | 後索訊號位於背側白質，另有側索示意；N2O、B12、銅缺乏文字保留。 |
| Superficial siderosis | v1 | classic 與 cortical 分欄，含鐵血黃素位於表面而非腦內深部。 |
| EAC inflammatory DDx | v2 | 修正 v1 遠離病灶的骨缺損，使 focal erosion 緊貼 EACC 病灶。 |
| TSC | v3 | v1/v2 深部圓形 tuber 示意不合格；v3 改為皮質表面局部增厚放大示意。其他 CNS 三圖、五條文字保留。 |
| Takayasu arteritis | v1 | 主動脈與肺動脈分開，狹窄／閉塞與動脈瘤形態分開；四點正確。 |
| VBD | v1 | 兩條 vertebral limbs 匯為一條迂曲增粗 basilar trunk；附壁血栓橫切面與五點文字正確。 |

## 驗證

`verify_finish11.py` 為可重跑的讀取驗證：檢查本批 11 圖及先前 21 篇的 brief，共 32 篇，確認 publish:false、待醫師狀態、每篇單一 embed、所有 wikilink 目標存在、原 concept SHA-256 不變，並輸出所選圖片 SHA-256 至 `finish11-manifest.json`。醫學正確性仍須醫師覆核，AI QA 不等同醫師批准。
