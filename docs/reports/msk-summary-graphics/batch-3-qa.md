# MSK batch 3 圖稿 QA（2026-09-08）

44 篇均有明確處置：32 generated、1 shared、11 hold。全數維持 `publish: false`，尚待醫師覆核，未上傳或發布。原 concept／question 不變；沿用的 ABD PNST 圖未修改。

## 實際圖面讀回

自製 26 張與沿用 PNST 圖均實際開圖檢視；另外 6 張由主 agent／agent2 製作並讀圖，其紀錄見 `batch3-root-qa.json`、`batch3-agent2-validation.json` 及對應 brief。選定版以 `batch-3-manifest.json` 為準；被淘汰版和 prompts 均保留。

- Milwaukee v2：去除會誤導為長棒結晶的圖示，改抽象團塊。
- Osteochondroma v3：修正 metaphysis 字樣，保留皮質與髓腔連續核心。
- Patellar dislocation v2、pectoralis v2、NF1 v2：移除錯誤韌帶／肌肉指線、假神經孔精細解剖，改簡化圖示。
- OCD v2：移除錯誤深髓腔裂線及關節端成熟度箭頭；不把單一 T2 高訊號 rim 當兒童不穩定標準。
- Osteosarcoma v2、PAES v2：移除偽真實 MRI／CTA 質感及錯置 metaphysis 括號。
- Perilunate v3：v2 月骨杯面方向不正確；v3 改兩顆橢圓並標位置關係示意。左月骨掌移；右頭狀骨背移且橈月對位保留，不表達旋轉或真實骨形。
- RA cervical v2：移除 v1 錯誤精細顱頸解剖，改 C1/C2、頭側方向及 C3–C7 方塊檢核卡，不供量測。
- 主線選用 MM v1、RA v2、PIP v4；PIP 最終版移除失準的關節腔指線，保留滑膜與皮下鑑別。
- Agent2 選用 meniscal-tear-patterns v3（限定 Wrisberg rip）、nerve entrapment v1、pediatric athlete upper extremity v1。

## 醫師優先覆核

各點精確來源與存取層級位於對應 MSK brief 的腳註；以下不是對原筆記的直接修改。

1. Myositis ossificans：外周成熟、中心較不成熟的分區；原稿方向用語須確認。
2. Plantar fibroma：T2 隨細胞性／膠原比例改變，不能一律低訊號。
3. Paget：blade-of-grass 與溶骨前緣相關，不能歸為硬化期徵象。
4. Primary bone lymphoma：舊六個月定義與 WHO 2020 定義不同，本圖不給定義／存活率。
5. Necrotizing fasciitis：不增強並非專屬；Osgood-Schlatter 原稿類固醇注射建議不納入本圖。
6. Pectoralis muscle belly 與 MTJ 不能混用；amyloid 不能由「無鈣化」當排除條件。
7. OLT 並非均為 inversion／ATFL injury；juvenile OCD 的單一 T2 rim 不足判不穩定；odontoid III 易癒合不等同穩定。
8. PAES 靜息檢查可正常，亦可能有固定病變；誘發陽性並非專屬。孤立 teres minor 萎縮不等同 QSS。
9. Pronator syndrome 與 AINS 不可互當同義詞，AINS 亦可能神經炎／neuralgic amyotrophy。
10. RA 頸椎不能用骨性 PADI 單獨排除 pannus 壓迫；PsA 也可能對稱。
11. 沿用 PNST 圖的 split-fat 為位置示意，精確指病灶兩端／肌間脂肪保留，不要求完整脂肪環，不能單獨證明神經來源或良性。
12. 小兒筆記 physis（生長板）與 epiphysis（骨骺）需區別。11 篇 hold 的具體拆題或來源疑點已逐篇記錄。

## 來源與限制

本輪按精簡圖中文字查核可讀論文、PubMed 摘要或搜尋索引返回的正文／圖說。未代登入五平台、未下載 PDF，也不聲稱每篇原概念所有來源皆已全文查核。摘要層級及索引正文層級均在 brief 標示；hold 是原稿範圍與可視化風險判斷，不新增醫療結論。所有圖形為教學示意，非病人 CT/MRI 或正式量測範本。

## Fresh verification

執行 `batch3-finish.py`：44 列、166 wikilinks、原始 44 concept SHA-256 不變、errors=[]。

再獨立執行唯讀 `batch3-final-audit.py`：核對 assignment 完整集合、brief 原始 hash、publish/MSK frontmatter、166 wikilinks、33 個選定 PNG 解碼／尺寸／嵌圖／既存 hash，errors=[]、exit 0。完整目前 PNG 雜湊見 `batch3-final-audit.json`。結構檢查與 AI 讀圖均不等同醫師核准。

