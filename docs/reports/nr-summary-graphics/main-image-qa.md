# 主工作流程圖像讀回（2026-09-05）

使用內建 imagegen 逐張生成／編修；選定版本已複製進 vault。AI 文字與示意圖檢查不等於醫師覆核。`build_gallery.py` 只收錄 brief 明確嵌入的圖片，不會把所有 PNG（包含淘汰版）當成成品。

| 圖像 | 選定版本與檢查 |
| --- | --- |
| Brain abscess | v1；DWI中央高／ADC低、SWI雙環方向及研究樣本限制文字讀回。影像為示意。 |
| Ring-enhancing DDx | v1；四欄分別比較膿瘍、GBM、tumefactive demyelination、轉移，保留限制語。open-ring示意缺口小，醫師應覆核呈現。 |
| Capillary telangiectasia vs CCM | v1；依使用者指定補齊CCM五列，無空白占位；可強化、hemosiderin rim及typical popcorn文字正確。CCM並非每型都有popcorn，圖稿保留分型限制。 |
| EAC exostoses vs osteoma | v1；常雙側／典型單側及寬基底／有蒂對照。 |
| Central neurocytoma | **v2**；第一版側腦室／Monro箭頭錯置，第二次編修直接移除這兩組箭頭及標籤，保留透明隔與文字卡。`central-neurocytoma-v1.png`未選用。 |
| Empty sella | v1；曾修正漏斗中斷的示意，最終版保持漏斗通過CSF接至扁平垂體，機轉限定原發型。 |
| Optic nerve sheath meningioma | v1；可見tram-track、鞘來源及神經本體DDx文字正確；圖中雙側示意不代表典型病例必為雙側，醫師需覆核解剖。 |
| Hypothalamic hamartoma | **v2**；第一版乳頭體標籤與矢狀面關係不可靠，改為sessile／pedunculated形態關係圖，不冒充精準定位圖。`hypothalamic-hamartoma-v1.png`未選用。 |
| Metachromatic leukodystrophy | v1；tigroid、早期U-fiber相對保留的限定語及膽囊關聯讀回。 |
| Pelizaeus–Merzbacher | v1；持續hypomyelination、不用無比較基準的絕對T1低訊號。 |
| Manganese vs gadolinium | **v2**；第一版putamen中文與多層核團混置，移除錯誤putamen標籤及箭頭，明確標記非同一切面／非精確解剖。`hepatic-encephalopathy-manganese-deposition-v1.png`未選用。 |
| Melanotic vs amelanotic | v1；T1/T2訊號對照、典型／非特異與出血提醒均讀回；局部組織示意只用於訊號概念。 |

## 文案查證

首批10篇的來源查證及措辭調整詳見 `source-check-first10.md`。主流程已採納原發型empty sella、ONSM「可見」、HH形態與症狀「常相關」、MLD早期U-fiber、PMD髓鞘成熟T1比較、Gd未增強T1與可見、neurocytoma MRS glycine/長TE等修訂。

CCM 比較圖採相關既有 concepts，加做 radiology-topic-research 可存取來源核對。五平台存取限制保留在圖稿，沒有把不可讀來源算成已讀，也沒有清除既有醫師待覆核項目。2026-09-05再次核對PubMed 28552147，將誤記的Neurosurgical Focus改為Handbook of Clinical Neurology第24章；圖像比較內容不變。

## 人工覆核尚未完成

2026-09-06 追加讀回：CPA masses v2 刪除未授權的次要比較列；MVNT v2 刪除額外 PVNH DDx 與 T1 面板；NPH v2 移除錯誤 Evans index 箭頭並改為 DESH 形態示意，三張均已選用並保留醫師覆核。主 agent 另獨立讀回前半 18 張全部選定圖，包含 Fahr v3（確認「副甲狀腺低下」）、GA1 v1（外側裂／基底核示意）、hemimegalencephaly v1（同側半球與腦室增大），未發現新的文字或左右關係矛盾。Microbleeds 為跨層分布圖，CC dysgenesis 脂肪瘤欄為合併病灶示意；不將這兩欄當作精確單切面診斷圖。

同日另獨立讀回追加 3 圖：cholesterol granuloma v1 保留 T1/T2/FLAIR 與脂肪抑制訊號限定；diabetic striatopathy v2 以非比例核團示意避免錯誤解剖標籤；subdural empyema v1 的 DWI 高、ADC 低分框呈現，嬰兒／大兒童感染背景未外推成人。三張仍待醫師覆核。

後續主 agent 獨立抽查 Moyamoya v2、MS v2、PSP v2、retinoblastoma v1、SFT vs meningioma v1、cephalocele v1、ependymoma v2、hemangioblastoma v3、GBM v2、spinal AVF v2、外耳道 DDx v2、lipomyelomeningocele v2。確認重繪後箭頭、比較關係及限定詞沒有新增明顯矛盾；簡化圖不等同實際 MRI／CT 或比例解剖，仍需醫師審核。

- 所有圖像都是醫師覆核前草稿，不代表醫療建議或臨床病例影像。
- 原concept與question未由這份圖稿覆寫；原source hash另行驗證。
- 生成圖尚未嵌回正式concept、重新發布網站或推送GitHub。
- 未執行Obsidian GUI檢視；檔案與wikilink可解析性以本機檔案檢查驗證。
