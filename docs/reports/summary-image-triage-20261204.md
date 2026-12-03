# Summary 圖三分類預分類報告（2026-12-04）

> 本報告為 AI 預分類，供醫師確認；未修改任何概念卡、圖檔或 brief。機讀明細見同目錄 `summary-image-triage-20261204.json`。

## 結論摘要

- 盤點範圍：`vault/concepts/*.md` 中含 `> [!info] Summary 圖・待醫師覆核` callout 的概念卡 **689 張**，callout 內引用的圖 **691 筆**（622 個不同本機 PNG；多張卡共用同一圖）。
- 無法讀取：portal-hypertension-us.md（檔案權限拒絕，可能正被其他程序／OneDrive 鎖定），未納入統計，請另行確認是否帶待覆核 callout。
- 分類：A 82、B 513、C 96。
- 實際看圖：231 筆（195 個不同 PNG）；依最終分類 A 44、B 108、C 79 筆。
- 看圖發現明顯畫錯：20 筆（同圖多卡分列）。

## 方法

1. **盤點**：以腳本掃描所有概念卡的待覆核 callout，抽出圖片（img-hosting URL 或 `![[...png]]`）與 brief 連結；URL 透過 `vault/summary-graphics/assets/*.md` 版本表對回本機 PNG，再對到 `vault/summary-graphics/briefs/*.md`；imagegen prompt 取自 `docs/reports/*summary-graphics*/` 的 prompt 檔、`prompts*.json`，或 brief 內「精確生成 prompt」段落。
2. **題目引用數**：掃描 `vault/questions/**/*.md` frontmatter 的 `concepts` 欄位，計算每個概念被引用的題卡數，作為 B 類覆核排序依據。
3. **預分類規則**：
   - **A 文字／表格／流程**：資訊本質是文字清單、比較表、決策流程、分期表；插圖僅裝飾，拿掉不損失資訊。
   - **B 解剖／機轉示意**：插圖本身承載資訊，為扁平/卡通化的解剖位置、構造關係、病生理機轉、器官塗色表示受累分布等。
   - **C 擬真影像徵象**：任一面板試圖呈現某模態影像外觀（灰階 US 視窗、CT/MR 切面灰階密度或訊號、X 光、乳房攝影、頻譜 Doppler）。即使 prompt 寫「schematic, not fake scan」，只要要畫的是模態切面外觀即歸 C。
   - 混合圖取最嚴格：任一面板擬真影像 → C；否則插圖承載解剖/機轉 → B；否則 A。
4. **判讀來源**：先依 prompt 構圖描述（去除樣板句）與 brief「圖中文字」判斷，不足時讀 brief，再不足就實際看 PNG。691 筆分四段平行判讀，各段強制 A/B/C 各看至少 6 張，優先看中／低信心與疑似 C 者；看圖後以圖為準。
5. **信心**：高＝構圖描述明確或已看圖確認；中＝介於兩類之間；低＝資訊不足、僅靠標題推測。

### 需醫師統一的判準邊界

- **非擬真但標了模態的訊號/密度面板**（灰階六角格表 CT 密度、扁平色塊表 T1/T2 亮暗、in/opposed-phase 明暗圓、ADC 小框等）：本報告依「模態外觀即 C」歸 C（多為中信心）。若醫師認為 C 只針對擬真圖，這批可改 B。
- **彩色大體/解剖插畫上標 T1/T2 字樣、或在器官輪廓塗色表示受累分布**：歸 B。
- **裝飾性擬真縮圖**（例如螢幕裡的小胸片、步驟 icon 中的 MRI 縮圖）：未呈現徵象者多歸 A（中），有畫出病灶者歸 C。若醫師要求「任何擬真縮圖一律 C」，需改判。
- **同一 prompt 模板產出差異大**：神經科與 remaining-other（超音波／Doppler）系列 prompt 均禁止假影像，但實際看圖多數仍畫成擬真灰階影像；未看圖的同系列超音波題已一律歸 C（中）。
- **icon 是否承載資訊**（A／B 界線）：以「拿掉插圖是否損失資訊」判斷，邊界項目多標中信心。

## 統計

### 各類信心分布

| 類別 | 筆數 | 高 | 中 | 低 |
|---|---|---|---|---|
| A | 82 | 47 | 35 | 0 |
| B | 513 | 304 | 200 | 9 |
| C | 96 | 58 | 38 | 0 |
| 合計 | 691 | 409 | 273 | 9 |

### 依次專科（概念卡 frontmatter 第一個 subspecialty）

| 次專科 | 圖數 | A | B | C |
|---|---|---|---|---|
| ABD | 127 | 12 | 99 | 16 |
| MSK | 111 | 6 | 103 | 2 |
| NR | 108 | 14 | 65 | 29 |
| CH | 93 | 6 | 80 | 7 |
| CV | 62 | 10 | 44 | 8 |
| PED | 49 | 1 | 48 | 0 |
| US | 42 | 11 | 8 | 23 |
| Breast | 26 | 1 | 22 | 3 |
| Physics | 24 | 17 | 3 | 4 |
| GU | 20 | 1 | 19 | 0 |
| IR | 10 | 2 | 8 | 0 |
| H&N | 8 | 0 | 8 | 0 |
| GI | 7 | 0 | 5 | 2 |
| OBGYN | 3 | 1 | 1 | 1 |
| MRI | 1 | 0 | 0 | 1 |

## 明顯錯誤清單（實際看過圖）

同一張圖被多張卡引用時分列。

| 概念 | 圖 | 分類 | 錯誤 | 題數 | brief |
|---|---|---|---|---|---|
| cerebral-amyloid-angiopathy | `cerebral-amyloid-angiopathy-v2.png` | C | 左圖說明「表管短曲線」疑為「表淺短曲線」錯字 | 4 | [[summary-graphics/briefs/cerebral-amyloid-angiopathy\|brief]] |
| hemochromatosis-mri | `abd-hepatic-iron-overload-mri-v1.png` | B | 脾臟畫成腎形（有腎門、腎形輪廓與腎門血管），原發與續發兩欄皆同 | 4 | [[summary-graphics/briefs/abd-hemochromatosis-mri\|brief]] |
| fabry-disease-pulvinar | `remaining-nma-fabry-disease-pulvinar-v1.png` | B | 左側視丘畫在影像左（觀看者方位），與放射影像左右慣例相反；兩側視丘畫成分離蛋形，解剖過度簡化 | 3 | [[summary-graphics/briefs/remaining-nma-fabry-disease-pulvinar\|brief]] |
| acute-hepatitis-us | `abd-acute-hepatitis-us-v1.png` | C | 已知：starry sky 面板為擬真假超音波影像 | 2 | [[summary-graphics/briefs/abd-acute-hepatitis-us\|brief]] |
| cerebral-microbleeds | `cerebral-microbleeds-v1.png` | B | 高血壓與 DAI 面板在基底核／側腦室層面同時畫出小腦與腦幹，切面層級混雜 | 2 | [[summary-graphics/briefs/cerebral-microbleeds\|brief]] |
| hepatic-encephalopathy-manganese-deposition | `hepatic-encephalopathy-manganese-deposition-v2.png` | B | Gadolinium 欄「小腦・軸向示意」外觀似大腦半球（有大腦溝迴與半球間裂），齒狀核位置不可信 | 2 | [[summary-graphics/briefs/hepatic-encephalopathy-manganese-deposition\|brief]] |
| neonatal-chest-disease | `remaining-bph-neonatal-lung-disease-v1.png` | B | TTN 欄的「葉間裂積液」畫成兩側肋膈角弧形亮線，位置像肋膜積液而非水平／斜裂。 | 2 | [[summary-graphics/briefs/remaining-bph-neonatal-lung-disease\|brief]] |
| neonatal-lung-disease | `remaining-bph-neonatal-lung-disease-v1.png` | B | TTN 欄的「葉間裂積液」畫成兩側肋膈角弧形亮線，位置像肋膜積液而非水平／斜裂。 | 2 | [[summary-graphics/briefs/remaining-bph-neonatal-lung-disease\|brief]] |
| portal-hypertension-collaterals | `abd-portal-hypertension-collaterals-v1.png` | A | Splenorenal 列左側代表脾臟的紫色器官畫成腎形（腎門、輸尿管樣管），與右側腎臟幾乎相同。 | 2 | [[summary-graphics/briefs/abd-portal-hypertension-collaterals\|brief]] |
| tuberous-sclerosis | `tuberous-sclerosis-v3.png` | B | Cortical tubers 面板把皮質結節畫成凸出於腦表面外的藍色透鏡狀團塊，看起來像腦外病灶，而非皮質內病變。 | 2 | [[summary-graphics/briefs/tuberous-sclerosis\|brief]] |
| angioinvasive-aspergillosis | `angioinvasive-aspergillosis-v1.png` | C | T2 面板病灶周邊畫成亮白暈，與箭頭標示「周邊低訊號」矛盾 | 1 | [[summary-graphics/briefs/angioinvasive-aspergillosis\|brief]] |
| corpus-callosum-dysgenesis | `corpus-callosum-dysgenesis-v1.png` | B | 矢狀面板畫出完整弧形胼胝體，與 dysgenesis 主題不符（可能誤導） | 1 | [[summary-graphics/briefs/corpus-callosum-dysgenesis\|brief]] |
| empty-sella | `empty-sella-v1.png` | B | 冠狀示意中蝶鞍兩側畫成厚骨壁、未見海綿竇；鞍內 CSF 腔比例過大且似被漏斗分隔成雙腔 | 1 | [[summary-graphics/briefs/empty-sella\|brief]] |
| hepatic-iron-overload-mri | `abd-hepatic-iron-overload-mri-v1.png` | B | 脾臟畫成腎形（有腎門、腎形輪廓與腎門血管），原發與續發兩欄皆同 | 1 | [[summary-graphics/briefs/abd-hemochromatosis-mri\|brief]] |
| idiopathic-intracranial-hypertension | `remaining-nma-idiopathic-intracranial-hypertension-v1.png` | A | 「橫竇狹窄」小圖把橫向竇道畫在冠狀腦切面中段，位置不符（橫竇位於枕部天幕附著處） | 1 | [[summary-graphics/briefs/remaining-nma-idiopathic-intracranial-hypertension\|brief]] |
| intraventricular-tumors | `intraventricular-tumors-v1.png` | A | Subependymoma 欄旁應為第四腦室的圖形外觀似膀胱／前列腺，易誤導 | 1 | [[summary-graphics/briefs/intraventricular-tumors\|brief]] |
| melioidosis | `abd-melioidosis-v1.png` | B | 左一格標示為脾臟的紫色器官畫成腎形，有腎門凹與腎動靜脈樣血管進出，易誤認為腎臟。 | 1 | [[summary-graphics/briefs/abd-melioidosis\|brief]] |
| ovarian-mature-cystic-teratoma | `remaining-other-ovarian-mature-cystic-teratoma-v1.png` | C | T1 與抑脂面板中的鈣化畫成白色高亮，MRI 上鈣化應為低訊號，與「抑脂後訊號下降」的對照易混淆。 | 1 | [[summary-graphics/briefs/remaining-other-ovarian-mature-cystic-teratoma\|brief]] |
| parathyroid-adenoma | `parathyroid-adenoma-v1.png` | C | 臨床格把四顆副甲狀腺畫成以帶狀組織相連的 H 形，外觀像甲狀腺而非四顆獨立腺體。 | 1 | [[summary-graphics/briefs/parathyroid-adenoma\|brief]] |
| portal-hypertension-us-FA401WV | `abd-portal-hypertension-us-v2.png` | C | 脾腫大格的紫色器官畫成豆形並有腎門樣分支血管，外觀似腎臟；第三格疑為外部轉貼圖（有 CC 授權標誌與英文小字）。 | 0 | [[summary-graphics/briefs/abd-portal-hypertension-us\|brief]] |

補充：已知錯例 `abd-malrotation-volvulus-v1` 目前卡片已改用 `abd-malrotation-volvulus-v2`，本輪看 v2 未見明顯錯誤；`abd-hepatic-iron-overload-mri-v1`（脾畫成腎）仍被 hemochromatosis-mri、hepatic-iron-overload-mri 兩卡使用；同型「脾畫成腎」另見於 melioidosis、portal-hypertension-collaterals、portal-hypertension-us。

次要問題（未列入錯誤，但建議順手處理）：

- `abd-portal-hypertension-us-v2`：第三格疑為外部轉貼解剖圖（有 CC 授權標誌與英文小字），需確認來源與授權；brief 記載此版為使用者自行上傳。
- Holt-Oram 圖含註明「使用者提供」的真實手部 X 光片，已歸 C；若為自院去識別化影像則可依新政策保留。
- mucormycosis 圖的 MRI 欄空白無圖；掃描時間相關圖頁腳出現不相干英文標語（Good Images Better Care）。
- 疑似但未列錯：central-neurocytoma 冠狀主圖中線構造怪異；Joubert 上小腦腳小圖難辨認、未呈現 molar tooth 切面。

## C 類完整清單（建議退件，改自院去識別化影像或文字描述）

| 次專科 | 概念 | 圖 | 信心 | 看圖 | 理由 | 題數 | brief |
|---|---|---|---|---|---|---|---|
| ABD | acute-hepatitis-us | `abd-acute-hepatitis-us-v1.png` | 高 | ✓ | 規則已知例：starry sky 面板畫成擬真假超音波灰階影像，屬擬真影像徵象 | 2 | [[summary-graphics/briefs/abd-acute-hepatitis-us\|brief]] |
| ABD | adrenal-adenoma | `abd-adrenal-adenoma-v1.png` | 中 |  | 含 In-phase／Opposed-phase 兩概念圓以後者較暗表現訊號下降，屬 MRI 訊號外觀面板 | 7 | [[summary-graphics/briefs/abd-adrenal-adenoma\|brief]] |
| ABD | biliary-hamartoma | `abd-biliary-hamartoma-v1.png` | 中 | ✓ | 看圖：CT、T1、T2 灰階／藍色肝剪影圓面板與灰階 US comet-tail 圓窗，屬模態外觀示意 | 1 | [[summary-graphics/briefs/abd-biliary-hamartoma\|brief]] |
| ABD | endometrial-cancer-mri | `abd-endometrial-cancer-mri-v2.png` | 高 | ✓ | T1／T2／增強／DWI-ADC 四格灰階子宮切面，以亮暗呈現各序列訊號，屬 MRI 外觀 | 4 | [[summary-graphics/briefs/abd-endometrial-cancer-mri\|brief]] |
| ABD | endometrioma | `abd-endometrioma-v1.png` | 中 | ✓ | 上排依 T1、T1 抑脂、T2 序列以囊腫亮暗呈現訊號（寫實卵巢大體風格），屬訊號外觀 | 5 | [[summary-graphics/briefs/abd-endometrioma\|brief]] |
| ABD | endometriosis-malignant-transformation | `abd-endometrioma-v1.png` | 中 | ✓ | 上排依 T1、T1 抑脂、T2 序列以囊腫亮暗呈現訊號（寫實卵巢大體風格），屬訊號外觀 | 3 | [[summary-graphics/briefs/abd-endometrioma\|brief]] |
| ABD | epiploic-appendagitis | `abd-epiploic-appendagitis-v1.png` | 高 | ✓ | 放大圓框為灰階 CT 樣：暗色脂肪、高密度環與中央點；左側結腸為寫實解剖插圖 | 1 | [[summary-graphics/briefs/abd-epiploic-appendagitis\|brief]] |
| ABD | extraadrenal-paraganglioma | `abd-extraadrenal-paraganglioma-v1.png` | 中 |  | 主動脈旁結節示意外，另有 T2 亮訊號與不均勻強化的概念圓形，呈現訊號外觀 | 2 | [[summary-graphics/briefs/abd-extraadrenal-paraganglioma\|brief]] |
| ABD | fatty-liver | `abd-fatty-liver-v2.png` | 中 | ✓ | 第三卡以灰階肝臟比較 in／opposed-phase 訊號，第二卡亦以亮暗表現，屬訊號外觀 | 10 | [[summary-graphics/briefs/abd-fatty-liver\|brief]] |
| ABD | fnh | `abd-fnh-v2.png` | 高 | ✓ | 第二、四卡以灰階圓盤與灰階肝臟表現動脈期與肝膽期訊號，第一卡為灰階背景，屬訊號外觀 | 5 | [[summary-graphics/briefs/abd-fnh\|brief]] |
| ABD | hepatic-hemangioma | `abd-hepatic-hemangioma-v2.png` | 高 | ✓ | 第三卡為黑底發光的 T2 高訊號圓形，前兩卡呈現強化時序，屬訊號外觀 | 6 | [[summary-graphics/briefs/abd-hepatic-hemangioma\|brief]] |
| ABD | hepatic-metastasis-vascularity | `abd-hepatic-metastasis-vascularity-v1.png` | 中 | ✓ | 依動脈期／門脈期／後續期比較病灶相對肝實質亮暗，屬強化外觀（彩色寫實風格） | 1 | [[summary-graphics/briefs/abd-hepatic-metastasis-vascularity\|brief]] |
| ABD | hepatocellular-adenoma | `abd-hepatocellular-adenoma-v1.png` | 中 | ✓ | 三卡以圓形色塊比較 in／opposed-phase、T2 與肝膽期低／等／高訊號，屬訊號外觀 | 5 | [[summary-graphics/briefs/abd-hepatocellular-adenoma\|brief]] |
| ABD | hypervascular-liver-metastases | `abd-hepatic-metastasis-vascularity-v1.png` | 中 | ✓ | 依動脈期／門脈期／後續期比較病灶相對肝實質亮暗，屬強化外觀（彩色寫實風格） | 1 | [[summary-graphics/briefs/abd-hepatic-metastasis-vascularity\|brief]] |
| ABD | medullary-nephrocalcinosis | `abd-medullary-nephrocalcinosis-v3.png` | 高 | ✓ | 看圖：第二格為灰階 CT 樣腎臟髓質高密度，第三格為超音波扇形視窗並畫聲影，屬模態外觀。 | 2 | [[summary-graphics/briefs/abd-medullary-nephrocalcinosis\|brief]] |
| ABD | portal-hypertension-us-FA401WV | `abd-portal-hypertension-us-v2.png` | 高 | ✓ | 看圖：第二格為擬真彩色都卜勒超音波灰階影像，第三格疑似外部解剖圖（含 CC 標誌）。 | 0 | [[summary-graphics/briefs/abd-portal-hypertension-us\|brief]] |
| Breast | breast-cystic-lesions | `remaining-bph-breast-cystic-lesions-v1.png` | 高 | ✓ | 看圖：三面板以黑色無回音囊、後方增強亮帶與灰色組織背景模擬超音波回音外觀 | 4 | [[summary-graphics/briefs/remaining-bph-breast-cystic-lesions\|brief]] |
| Breast | breast-mri-mass-morphology | `remaining-bph-breast-mri-mass-morphology-v1.png` | 中 |  | 三個風格化圓形置於灰色面板表現周邊強化比中心亮的訊號型態，屬 MRI 訊號外觀示意 | 1 | [[summary-graphics/briefs/remaining-bph-breast-mri-mass-morphology\|brief]] |
| Breast | diabetic-mastopathy | `remaining-bph-diabetic-mastopathy-v1.png` | 高 | ✓ | 主圖為灰階超音波樣切面：不規則低回音病灶與後方聲影，屬擬真超音波外觀 | 1 | [[summary-graphics/briefs/remaining-bph-diabetic-mastopathy\|brief]] |
| CH | air-bronchogram | `remaining-chcv-air-bronchogram-v1.png` | 高 | ✓ | 看圖：左側大面板為擬真灰階 CT 樣肺實質與含氣支氣管，雖標非真實 CT 仍為擬真影像 | 3 | [[summary-graphics/briefs/remaining-chcv-air-bronchogram\|brief]] |
| CH | air-trapping | `remaining-chcv-mosaic-attenuation-v1.png` | 中 | ✓ | 看圖：以灰階六角格深淺表現 CT 低/高密度與吸呼氣對比，屬密度外觀示意但抽象非擬真 | 1 | [[summary-graphics/briefs/remaining-chcv-mosaic-attenuation\|brief]] |
| CH | crazy-paving | `remaining-chcv-crazy-paving-v1.png` | 高 | ✓ | 看圖：以灰階 GGO 紋理加網狀線影疊加呈現 CT 圖樣，雖標非真實 CT 仍為密度外觀 | 3 | [[summary-graphics/briefs/remaining-chcv-crazy-paving\|brief]] |
| CH | hypersensitivity-pneumonitis | `remaining-chcv-hypersensitivity-pneumonitis-v1.png` | 中 | ✓ | Three-density pattern 以三種色調肺小葉呈現正常／磨玻璃／低衰減密度，屬 CT 密度外觀 | 0 | [[summary-graphics/briefs/remaining-chcv-hypersensitivity-pneumonitis\|brief]] |
| CH | mosaic-attenuation | `remaining-chcv-mosaic-attenuation-v1.png` | 中 | ✓ | 看圖：三欄以灰階六角格表現 CT 低／高密度與吸呼氣對比，核心為 CT 密度外觀，雖為扁平示意。 | 1 | [[summary-graphics/briefs/remaining-chcv-mosaic-attenuation\|brief]] |
| CH | thymic-hyperplasia | `remaining-chcv-thymic-hyperplasia-v1.png` | 高 | ✓ | 上方彩色胸腺型態，下方黑底灰階 in-phase／opposed-phase 方框模擬化學位移 MRI 訊號外觀。 | 1 | [[summary-graphics/briefs/remaining-chcv-thymic-hyperplasia\|brief]] |
| CH | thymoma | `remaining-chcv-thymic-hyperplasia-v1.png` | 高 | ✓ | 上方彩色胸腺型態，下方黑底灰階 in-phase／opposed-phase 方框模擬化學位移 MRI 訊號外觀。 | 1 | [[summary-graphics/briefs/remaining-chcv-thymic-hyperplasia\|brief]] |
| CV | aortic-intramural-hematoma-ibp | `remaining-transfer-aortic-intramural-hematoma-ibp-v1.png` | 中 |  | 兩個血管橫斷以暗色新月血腫中亮色血池／潰瘍呈現 CTA 密度外觀，屬切面密度示意 | 1 | [[summary-graphics/briefs/remaining-transfer-aortic-intramural-hematoma-ibp\|brief]] |
| CV | cardiac-amyloidosis | `remaining-chcv-cardiac-amyloidosis-v1.png` | 中 | ✓ | 看圖：灰階紋理心肌短軸環加黃色 LGE 帶，模擬 MRI 訊號分布，雖抽象仍屬切面訊號示意 | 2 | [[summary-graphics/briefs/remaining-chcv-cardiac-amyloidosis\|brief]] |
| CV | cardiac-mri-delayed-enhancement | `remaining-chcv-cardiac-mri-lge-v1.png` | 中 | ✓ | 看圖：四個灰階紋理心肌短軸環以黃色弧表示內膜下、透壁、中層、外膜下 LGE 訊號分布 | 3 | [[summary-graphics/briefs/remaining-chcv-cardiac-mri-lge\|brief]] |
| CV | cardiac-mri-lge | `remaining-chcv-cardiac-mri-lge-v1.png` | 中 | ✓ | 同 LGE 圖（已看）：灰階紋理心肌環加黃色弧表現四種 LGE 分布，屬 MRI 訊號示意 | 4 | [[summary-graphics/briefs/remaining-chcv-cardiac-mri-lge\|brief]] |
| CV | holt-oram-syndrome | `cv-ped-holt-oram-syndrome-v2.png` | 高 | ✓ | 左側為使用者提供的真實手部 X 光片，右下小圖亦為 X 光，含擬真影像；心臟為解剖圖 | 2 | [[summary-graphics/briefs/cv-ped-holt-oram-syndrome\|brief]] |
| CV | hypertrophic-cardiomyopathy | `remaining-chcv-hypertrophic-cardiomyopathy-v1.png` | 中 | ✓ | 灰階長軸與短軸心臟切面模擬 MRI 外觀，黃色斑點表示 LGE，屬模態切面示意 | 5 | [[summary-graphics/briefs/remaining-chcv-hypertrophic-cardiomyopathy\|brief]] |
| CV | pulmonary-venous-hypertension | `remaining-transfer-pulmonary-venous-hypertension-v1.png` | 高 | ✓ | 三格為擬真灰階胸片（血流重分布、Kerley B、蝴蝶狀水腫），雖標非真實胸片仍屬X光片樣。 | 1 | [[summary-graphics/briefs/remaining-transfer-pulmonary-venous-hypertension\|brief]] |
| CV | traumatic-aortic-injury | `remaining-root3-traumatic-aortic-injury-v1.png` | 中 | ✓ | 主體為三步流程卡，但第二格含擬真灰階胸片縮圖、第三格 CT 螢幕主動脈影像，依最嚴格歸 C。 | 3 | [[summary-graphics/briefs/remaining-root3-traumatic-aortic-injury\|brief]] |
| GI | pneumoperitoneum-signs | `remaining-nma-pneumoperitoneum-signs-v1.png` | 中 | ✓ | 看圖：深藍黑色氣體包繞灰白腸壁環（Rigler）與黑色橢圓含鐮狀韌帶亮線（Football），模擬 X 光明暗。 | 2 | [[summary-graphics/briefs/remaining-nma-pneumoperitoneum-signs\|brief]] |
| GI | sinusoidal-obstruction-syndrome | `remaining-nma-sinusoidal-obstruction-syndrome-v1.png` | 高 | ✓ | 第三格為灰階肝臟呈網狀低訊號，模擬肝膽期 MRI 外觀；前兩格為彩色肝臟與肝竇示意。 | 1 | [[summary-graphics/briefs/remaining-nma-sinusoidal-obstruction-syndrome\|brief]] |
| MRI | decidualized-endometriotic-cyst | `remaining-other-decidualized-endometriotic-cyst-v1.png` | 高 | ✓ | 右側 T2／DWI／ADC 三個擬真 MRI 縮圖，中央為寫實囊腫剖面，含擬真影像面板 | 1 | [[summary-graphics/briefs/remaining-other-decidualized-endometriotic-cyst\|brief]] |
| MSK | giant-cell-tumor-tendon-sheath | `msk-giant-cell-tumor-tendon-sheath-v1.png` | 高 | ✓ | 三卡灰階肢體軸切面模擬 T1／T2 低訊號、GRE blooming 與強化，屬擬 MRI 外觀 | 2 | [[summary-graphics/briefs/msk-giant-cell-tumor-tendon-sheath\|brief]] |
| MSK | kummell-disease | `msk-kummell-disease-v1.png` | 高 | ✓ | 第三卡為擬真矢狀 CT 椎體 vacuum cleft 放大圖，其餘為解剖線稿 | 1 | [[summary-graphics/briefs/msk-kummell-disease\|brief]] |
| NR | angioinvasive-aspergillosis | `angioinvasive-aspergillosis-v1.png` | 高 | ✓ | 看圖：含擬真灰階 T2／SWI 與三張 DWI 腦部軸位面板，屬擬真 MRI 影像徵象 | 1 | [[summary-graphics/briefs/angioinvasive-aspergillosis\|brief]] |
| NR | brain-abscess | `brain-abscess-v1.png` | 高 | ✓ | 看圖：大張擬真軸位腦切面加 T1+C、DWI、ADC、SWI 灰階 MRI 小圖，屬擬真影像 | 2 | [[summary-graphics/briefs/brain-abscess\|brief]] |
| NR | brain-abscess | `ring-enhancing-ddx-v1.png` | 高 | ✓ | 看圖：四欄擬真灰階軸位腦 MRI 樣切面比較環形強化型態，屬擬真影像徵象 | 2 | [[summary-graphics/briefs/ring-enhancing-ddx\|brief]] |
| NR | brain-metastasis-mri | `ring-enhancing-ddx-v1.png` | 高 | ✓ | 同 ring-enhancing-ddx 圖：四欄擬真灰階軸位腦 MRI 切面，屬擬真影像徵象 | 1 | [[summary-graphics/briefs/ring-enhancing-ddx\|brief]] |
| NR | capillary-telangiectasia | `capillary-telangiectasia-vs-ccm-v1.png` | 高 | ✓ | 看圖：SWI/GRE 灰階橋腦面板與海綿狀血管瘤 popcorn T2 擬真縮圖，屬擬真訊號外觀 | 1 | [[summary-graphics/briefs/capillary-telangiectasia-vs-ccm\|brief]] |
| NR | central-neurocytoma | `central-neurocytoma-v2.png` | 高 | ✓ | 看圖：主圖為彩色冠狀解剖，但影像卡含擬真 CT 縮圖與 MRS 波譜，任一面板擬真即歸 C | 2 | [[summary-graphics/briefs/central-neurocytoma\|brief]] |
| NR | cerebral-amyloid-angiopathy | `cerebral-amyloid-angiopathy-v2.png` | 中 | ✓ | 看圖：兩張灰階軸位腦切面（近 T2* MRI 色調）以黑點與表淺曲線呈現微出血分布 | 4 | [[summary-graphics/briefs/cerebral-amyloid-angiopathy\|brief]] |
| NR | cerebral-cavernous-malformation | `capillary-telangiectasia-vs-ccm-v1.png` | 高 | ✓ | 同 #98 圖（已看）：含 SWI 灰階面板與 popcorn T2 擬真縮圖 | 1 | [[summary-graphics/briefs/capillary-telangiectasia-vs-ccm\|brief]] |
| NR | cerebral-infarction-evolution | `remaining-nma-cerebral-infarction-fogging-v1.png` | 中 | ✓ | 看圖：三張軸位腦線稿以灰色扇區深淺表現 CT 梗塞密度變淡再現，屬密度外觀但為線稿 | 1 | [[summary-graphics/briefs/remaining-nma-cerebral-infarction-fogging\|brief]] |
| NR | cerebral-infarction-fogging | `remaining-nma-cerebral-infarction-fogging-v1.png` | 中 | ✓ | 同 fogging 圖（已看）：軸位腦線稿以灰色深淺表現 CT 密度變化 | 1 | [[summary-graphics/briefs/remaining-nma-cerebral-infarction-fogging\|brief]] |
| NR | clippers | `clippers-v1.png` | 高 | ✓ | 看圖：大張擬真灰階橋腦小腦 T1+C 軸位切面帶點狀曲線強化，屬擬真 MRI | 4 | [[summary-graphics/briefs/clippers\|brief]] |
| NR | cns-germinoma | `cns-germinoma-v1.png` | 高 | ✓ | 看圖：含擬真灰階 DWI、ADC 與 T1+C MRI 面板，另有彩色位置圖，任一擬真即 C | 1 | [[summary-graphics/briefs/cns-germinoma\|brief]] |
| NR | dural-venous-sinus-thrombosis | `remaining-nma-dural-venous-sinus-thrombosis-v1.png` | 高 | ✓ | 中卡兩個 T2 灰階擬 MRI 切面比較血栓與 flow void，另有擬真腦部縮圖，含模態影像外觀 | 4 | [[summary-graphics/briefs/remaining-nma-dural-venous-sinus-thrombosis\|brief]] |
| NR | ependymoma | `ependymoma-v2.png` | 高 | ✓ | 右側大幅灰階斑駁腫塊模擬 T1+C 不均勻強化，屬擬真 MRI 外觀；中間為延伸路徑流程 | 1 | [[summary-graphics/briefs/ependymoma\|brief]] |
| NR | fahr-disease | `fahr-disease-v3.png` | 高 | ✓ | 左半為擬真軸位腦部 CT，雙側基底核高密度鈣化，屬擬真影像 | 1 | [[summary-graphics/briefs/fahr-disease\|brief]] |
| NR | gbm | `gbm-v2.png` | 高 |  | prompt 為軸位腦示意：白色厚壁強化環、黑色壞死與 FLAIR 帶，屬 MRI 訊號外觀 | 1 | [[summary-graphics/briefs/gbm\|brief]] |
| NR | gbm | `ring-enhancing-ddx-v1.png` | 高 |  | 各欄上方為軸位腦示意呈現環狀強化形態與 DWI 差異，屬 MRI 訊號外觀 | 1 | [[summary-graphics/briefs/ring-enhancing-ddx\|brief]] |
| NR | gbm-vs-pcnsl | `gbm-vs-pcnsl-v1.png` | 高 | ✓ | 下排為灰階擬 MRI 冠狀腦切面疊加 ADC 色階，屬模態影像外觀；上排為彩色解剖 | 1 | [[summary-graphics/briefs/gbm-vs-pcnsl\|brief]] |
| NR | glomus-jugulare | `glomus-jugulare-v1.png` | 高 | ✓ | 兩個擬真影像面板：灰階 CT 蟲蝕狀骨破壞與 MRI salt-and-pepper 腫塊 | 5 | [[summary-graphics/briefs/glomus-jugulare\|brief]] |
| NR | head-melanoma-mri-signal | `head-melanoma-mri-signal-v1.png` | 高 | ✓ | 四格與陷阱列皆為灰階／半寫實 MRI 切面，比較 T1、T2 訊號，屬擬真影像 | 1 | [[summary-graphics/briefs/head-melanoma-mri-signal\|brief]] |
| NR | hemangioblastoma | `hemangioblastoma-v3.png` | 高 |  | prompt 為小腦 T1+C 手繪示意：暗囊與白亮壁結節及流空，屬 MRI 訊號外觀 | 2 | [[summary-graphics/briefs/hemangioblastoma\|brief]] |
| NR | hemichorea-hemiballism | `hemichorea-hemiballism-v2.png` | 高 | ✓ | 下方兩格擬真軸位 CT 與 T1WI 腦部影像，單側紋狀體高密度／高訊號 | 1 | [[summary-graphics/briefs/hemichorea-hemiballism\|brief]] |
| NR | multinodular-vacuolating-neuronal-tumor | `multinodular-vacuolating-neuronal-tumor-v2.png` | 高 | ✓ | 看圖：右上三個黑底灰階小框（T2WI、FLAIR、對比 T1）畫皮質下泡泡訊號，屬 MR 影像外觀。 | 1 | [[summary-graphics/briefs/multinodular-vacuolating-neuronal-tumor\|brief]] |
| NR | neurocutaneous-melanosis | `neurocutaneous-melanosis-v2.png` | 中 | ✓ | 看圖：多為 icon 卡，但第二格為灰色方框中央亮點，表現 T1 高訊號小框，依規則屬 MR 訊號外觀。 | 1 | [[summary-graphics/briefs/neurocutaneous-melanosis\|brief]] |
| NR | parathyroid-adenoma | `parathyroid-adenoma-v1.png` | 中 | ✓ | 看圖：標題 US，前三格以淺灰底上的黑色橢圓表現低回音腫塊與周邊血流，屬超音波回音外觀（扁平）。 | 1 | [[summary-graphics/briefs/parathyroid-adenoma\|brief]] |
| NR | pilocytic-astrocytoma | `pilocytic-astrocytoma-v1.png` | 中 | ✓ | 看圖：多數為彩色示意，但第四格為深色方框中央模糊亮區標 ADC，屬 MR 訊號小框。 | 2 | [[summary-graphics/briefs/pilocytic-astrocytoma\|brief]] |
| NR | pres | `pres-v1.png` | 高 | ✓ | 看圖：左側大面板為黑底擬真軸位 FLAIR，頂枕葉雙側高訊號，屬擬真假 MRI。 | 3 | [[summary-graphics/briefs/pres\|brief]] |
| NR | subdural-empyema | `subdural-empyema-v1.png` | 高 | ✓ | 中間 DWI 與 ADC 兩格為擬真灰階 MRI 切面，左側為彩色解剖示意，依最嚴格歸擬真影像。 | 2 | [[summary-graphics/briefs/subdural-empyema\|brief]] |
| NR | tumefactive-demyelinating-lesion | `ring-enhancing-ddx-v1.png` | 高 | ✓ | 四欄皆為擬真灰階軸位腦 MRI 切面，示各型環形強化，屬 MRI 灰階外觀。 | 1 | [[summary-graphics/briefs/ring-enhancing-ddx\|brief]] |
| OBGYN | ovarian-mature-cystic-teratoma | `remaining-other-ovarian-mature-cystic-teratoma-v1.png` | 中 | ✓ | 看圖：下方 T1WI 與抑脂兩個深灰外框圓形，表現脂肪訊號由亮轉暗，屬 MR 訊號面板（彩色化）。 | 1 | [[summary-graphics/briefs/remaining-other-ovarian-mature-cystic-teratoma\|brief]] |
| Physics | ct-attenuation-hounsfield-units | `remaining-other-ct-attenuation-hounsfield-units-v1.png` | 中 | ✓ | 掃描器圖示內嵌擬真腦部 CT 縮圖，另以灰階方塊呈現水與空氣 HU，屬模態灰階外觀；主體為數值清單 | 5 | [[summary-graphics/briefs/remaining-other-ct-attenuation-hounsfield-units\|brief]] |
| Physics | ct-image-quality-parameters | `remaining-other-ct-image-quality-parameters-v1.png` | 高 | ✓ | 四格皆為擬真 CT 雜訊假影像（薄厚切片、平滑與銳利重建、訊雜比對照），屬擬真影像 | 1 | [[summary-graphics/briefs/remaining-other-ct-image-quality-parameters\|brief]] |
| Physics | dce-mri-perfusion | `remaining-other-dce-mri-perfusion-v1.png` | 高 | ✓ | 下方四格灰階圓形訊號時序方塊，且步驟一圖示含擬真 MRI 縮圖，屬訊號外觀呈現 | 1 | [[summary-graphics/briefs/remaining-other-dce-mri-perfusion\|brief]] |
| Physics | mri-bowel-contrast | `remaining-other-mri-bowel-contrast-v1.png` | 高 | ✓ | 看圖：兩個腸管橫切面，腸腔分別畫成擬真黑色（T1）與白色（T2）訊號紋理，屬 MR 訊號外觀。 | 1 | [[summary-graphics/briefs/remaining-other-mri-bowel-contrast\|brief]] |
| US | bowel-wall-us-gut-signature | （無本機檔）https://img-hosting.jieyu166.workers.dev/i/upiD86y.png | 中 |  | 無 PNG；prompt 要畫腸壁五層高低交替回音，屬 US 回音外觀，易生成擬真超音波 | 1 | [[summary-graphics/briefs/abd-bowel-wall-us-gut-signature\|brief]] |
| US | breast-tissue-echogenicity | `remaining-other-breast-tissue-echogenicity-v1.png` | 高 | ✓ | 看圖：大面板為擬真灰階乳房超音波分層紋理（脂肪小葉低回音、腺體高回音） | 2 | [[summary-graphics/briefs/remaining-other-breast-tissue-echogenicity\|brief]] |
| US | cholelithiasis-ultrasound | `remaining-other-cholelithiasis-ultrasound-v1.png` | 高 | ✓ | 看圖：兩張擬真扇形灰階膽囊超音波，畫高回音結石與後方聲影，屬擬真假超音波 | 3 | [[summary-graphics/briefs/remaining-other-cholelithiasis-ultrasound\|brief]] |
| US | dvt-ultrasound | `remaining-other-dvt-ultrasound-v1.png` | 高 | ✓ | 全圖為灰階超音波樣背景的加壓前後靜脈切面與彩色 Doppler 面板，屬擬真超音波 | 1 | [[summary-graphics/briefs/remaining-other-dvt-ultrasound\|brief]] |
| US | portal-vein-doppler | `remaining-other-portal-vein-doppler-v1.png` | 高 | ✓ | 看圖：下半部為黑底藍白雜訊質感的門靜脈 Doppler 頻譜面板，屬擬真超音波頻譜外觀。 | 1 | [[summary-graphics/briefs/remaining-other-portal-vein-doppler\|brief]] |
| US | pyogenic-liver-abscess-ultrasound | `remaining-other-pyogenic-liver-abscess-ultrasound-v1.png` | 高 | ✓ | 中央為擬真灰階肝膿瘍超音波影像加彩色都卜勒點，左上僅小肝臟插圖，屬擬真假超音波。 | 1 | [[summary-graphics/briefs/remaining-other-pyogenic-liver-abscess-ultrasound\|brief]] |
| US | renal-artery-stenosis | `remaining-other-renal-artery-stenosis-v1.png` | 中 | ✓ | 上排腎動脈狹窄位置為彩色解剖圖，下排為擬真頻譜都卜勒波形面板，屬超音波模態外觀。 | 6 | [[summary-graphics/briefs/remaining-other-renal-artery-stenosis\|brief]] |
| US | renal-ultrasound-normal-anatomy | `remaining-other-renal-ultrasound-normal-anatomy-v1.png` | 高 | ✓ | 深色背景灰階腎臟切面示皮質、暗色髓質錐體與亮腎竇脂肪，呈現超音波回音灰階外觀。 | 1 | [[summary-graphics/briefs/remaining-other-renal-ultrasound-normal-anatomy\|brief]] |
| US | rfa-ultrasound-monitoring | `remaining-other-rfa-ultrasound-monitoring-v1.png` | 中 |  | 描述探頭周圍亮白點雲、下方灰色聲影與邊界遮蔽，屬超音波回音外觀，同系列常畫成擬真影像。 | 1 | [[summary-graphics/briefs/remaining-other-rfa-ultrasound-monitoring\|brief]] |
| US | soft-tissue-lipoma-ultrasound | `remaining-other-soft-tissue-lipoma-ultrasound-v1.png` | 中 |  | 皮下長條病灶平行皮膚含細線回音，及高、等、低回音病灶比較，屬超音波外觀，同系列多擬真。 | 1 | [[summary-graphics/briefs/remaining-other-soft-tissue-lipoma-ultrasound\|brief]] |
| US | superficial-thrombophlebitis | `remaining-other-superficial-thrombophlebitis-v1.png` | 高 | ✓ | 左為彩色皮下解剖剖面，右上為擬真灰階超音波未壓迫與加壓後面板，依最嚴格歸擬真影像。 | 1 | [[summary-graphics/briefs/remaining-other-superficial-thrombophlebitis\|brief]] |
| US | testicular-epidermoid-cyst | `remaining-other-testicular-epidermoid-cyst-v1.png` | 中 |  | 睪丸病灶同心洋蔥環明暗層與都卜勒小圖，屬超音波回音外觀，同系列常畫成擬真影像。 | 1 | [[summary-graphics/briefs/remaining-other-testicular-epidermoid-cyst\|brief]] |
| US | testicular-lymphoma | `remaining-other-testicular-lymphoma-v1.png` | 高 | ✓ | 單灶、多灶、瀰漫三格及都卜勒面板皆為擬真灰階超音波睪丸影像，屬擬真假超音波。 | 1 | [[summary-graphics/briefs/remaining-other-testicular-lymphoma\|brief]] |
| US | thyroglossal-duct-cyst | `remaining-other-thyroglossal-duct-cyst-v1.png` | 高 |  | 構圖明說頸部解剖旁三個超音波小框（無回音、含碎屑、假實質）及後方增強，屬超音波外觀。 | 1 | [[summary-graphics/briefs/remaining-other-thyroglossal-duct-cyst\|brief]] |
| US | thyroid-nodule-us | `remaining-other-thyroid-nodule-us-v1.png` | 中 |  | 甲狀腺結節超音波形態線索，同系列多以擬真灰階超音波面板呈現低回音與 taller-than-wide。 | 4 | [[summary-graphics/briefs/remaining-other-thyroid-nodule-us\|brief]] |
| US | tissue-harmonic-imaging | `remaining-other-ultrasound-harmonics-v1.png` | 高 | ✓ | 右下傳統與諧波成像兩格為擬真灰階超音波扇形影像，左側為探頭與組織中聲波示意。 | 1 | [[summary-graphics/briefs/remaining-other-tissue-harmonic-imaging\|brief]] |
| US | ultrasound-artifacts | `remaining-other-ultrasound-artifacts-v2.png` | 中 |  | 四格示後方增強、聲影、殘響等超音波偽影外觀，雖寫扁平示意，同系列常畫成灰階超音波樣。 | 7 | [[summary-graphics/briefs/remaining-other-ultrasound-artifacts\|brief]] |
| US | ultrasound-display-modes | `remaining-other-ultrasound-display-modes-v1.png` | 高 | ✓ | B-mode 為擬真心臟四腔超音波扇形影像、M-mode 為灰階擬真軌跡，A-mode 為曲線圖。 | 1 | [[summary-graphics/briefs/remaining-other-ultrasound-display-modes\|brief]] |
| US | ultrasound-fusion-imaging | `remaining-other-ultrasound-fusion-imaging-v1.png` | 中 |  | 儲存 CT/MRI 與即時 US 兩個肝臟面板對位、重疊與呼吸誤差，代表模態影像，同系列易畫成擬真。 | 1 | [[summary-graphics/briefs/remaining-other-ultrasound-fusion-imaging\|brief]] |
| US | ultrasound-harmonics | `remaining-other-ultrasound-harmonics-v1.png` | 高 | ✓ | 右下傳統與諧波成像兩格為擬真灰階超音波扇形影像，左側為探頭與組織中聲波示意。 | 2 | [[summary-graphics/briefs/remaining-other-ultrasound-harmonics\|brief]] |
| US | ultrasound-image-orientation | `remaining-other-ultrasound-image-orientation-v1.png` | 中 | ✓ | 方向資訊為文字卡與箭頭，但第一、四格螢幕內為擬真灰階超音波扇形影像，依最嚴格歸 C。 | 1 | [[summary-graphics/briefs/remaining-other-ultrasound-image-orientation\|brief]] |
| US | urolithiasis-ultrasound | `remaining-other-urolithiasis-ultrasound-v1.png` | 高 |  | 構圖明說兩個超音波矩形面板，結石亮點後方聲影及 twinkling 彩色偽影，屬超音波外觀。 | 1 | [[summary-graphics/briefs/remaining-other-urolithiasis-ultrasound\|brief]] |
| US | us-contrast-agents-sonazoid | `remaining-other-us-contrast-agents-sonazoid-v1.png` | 中 |  | Sonazoid 血管相與 Kupffer 相比較，同系列常以肝臟超音波面板呈現，屬模態外觀。 | 1 | [[summary-graphics/briefs/remaining-other-us-contrast-agents-sonazoid\|brief]] |

## B 類建議覆核順序（依題卡引用數，多者優先）

同引用數時，中／低信心優先（較可能需改判），再依概念名排序。

| # | 概念 | 圖 | 題數 | 信心 | 看圖 | 理由 | brief |
|---|---|---|---|---|---|---|---|
| 1 | ipf | `remaining-chcv-ipf-v1.png` | 30 | 高 | ✓ | 兩個肺輪廓以蜂窩圖案與點狀網影表示 UIP 肺底與 NSIP 胸膜下保留分布 | [[summary-graphics/briefs/remaining-chcv-ipf\|brief]] |
| 2 | renal-cell-carcinoma | `abd-renal-cell-carcinoma-v1.png` | 16 | 中 |  | 三欄同尺寸腎腫瘤示意以色彩表現強化程度與中央疤痕，屬病灶型態示意，未指定灰階切面。 | [[summary-graphics/briefs/abd-renal-cell-carcinoma\|brief]] |
| 3 | invasive-lobular-carcinoma | `remaining-bph-invasive-lobular-carcinoma-v1.png` | 8 | 中 |  | 顯微單列浸潤示意與乳房組織架構扭曲線條，明令非真實影像 | [[summary-graphics/briefs/remaining-bph-invasive-lobular-carcinoma\|brief]] |
| 4 | covid19-chest-ct | `remaining-chcv-covid19-chest-ct-v1.png` | 8 | 高 | ✓ | 看圖：兩張藍色肺臟插畫比較周邊 GGO 與斑片 GGO／實變分布，非擬真 CT | [[summary-graphics/briefs/remaining-chcv-covid19-chest-ct\|brief]] |
| 5 | pancreatic-cystic-lesions | `abd-pancreatic-cystic-lesions-v1.png` | 8 | 高 | ✓ | 看圖：四欄彩色囊腫形態（微囊蜂巢中央疤、分隔不通胰管、葡萄串交通、單囊），形態承載資訊。 | [[summary-graphics/briefs/abd-pancreatic-cystic-lesions\|brief]] |
| 6 | carotid-cavernous-fistula | `carotid-cavernous-fistula-v1.png` | 6 | 中 |  | 神經模板，內容為 ICA 海綿竇段、眼靜脈引流與 CN VI 關係，無序列訊號事實，推測解剖示意 | [[summary-graphics/briefs/carotid-cavernous-fistula\|brief]] |
| 7 | fibrous-dysplasia | `msk-fibrous-dysplasia-v1.png` | 6 | 中 |  | 骨縱切髓內霧狀基質與膨脹輪廓、近端股骨內翻彎曲示意，形態承載資訊 | [[summary-graphics/briefs/msk-fibrous-dysplasia\|brief]] |
| 8 | giant-cell-tumor | `msk-giant-cell-tumor-v2.png` | 6 | 中 |  | 成人長骨端偏心溶骨病灶抵軟骨下骨示意，形態位置承載資訊 | [[summary-graphics/briefs/msk-giant-cell-tumor\|brief]] |
| 9 | gist-imaging | `abd-gist-imaging-v1.png` | 6 | 中 |  | 胃剖面示意腔外生長且與胃壁連續的腫塊與中央退化，形態承載資訊 | [[summary-graphics/briefs/abd-gist-imaging\|brief]] |
| 10 | tetralogy-of-fallot | `remaining-root3-tetralogy-of-fallot-v1.png` | 6 | 中 |  | 四卡符號化局部圖：RVOT 狹窄管、RV/LV 間隔缺損等，非完整心臟，介於 A 與 B。 | [[summary-graphics/briefs/remaining-root3-tetralogy-of-fallot\|brief]] |
| 11 | breast-mri-bpe | `remaining-bph-breast-bpe-v1.png` | 6 | 高 | ✓ | 同 BPE 圖（已看）：四張彩色乳房剖面僅改強化程度，屬解剖示意非擬真 MRI | [[summary-graphics/briefs/remaining-bph-breast-bpe\|brief]] |
| 12 | coronary-artery-aneurysm | `remaining-transfer-coronary-artery-aneurysm-v1.png` | 6 | 高 |  | 水平冠狀動脈局部囊狀擴張、直徑比較箭頭與貼壁血栓，屬形態示意 | [[summary-graphics/briefs/remaining-transfer-coronary-artery-aneurysm\|brief]] |
| 13 | paget-disease-bone | `msk-paget-disease-bone-v1.png` | 6 | 高 | ✓ | 看圖：五格骨骼解剖插畫，溶骨區、皮質增厚、骨小樑粗化、骨變形，末格 X 光與骨掃描 icon。 | [[summary-graphics/briefs/msk-paget-disease-bone\|brief]] |
| 14 | renal-angiomyolipoma | `abd-renal-angiomyolipoma-v1.png` | 6 | 高 | ✓ | 剖面腎臟示 AML 脂肪、血管、平滑肌組成，右側 TSC 雙腎多發結節，屬解剖組成與分布示意。 | [[summary-graphics/briefs/abd-renal-aml\|brief]] |
| 15 | retroperitoneal-fibrosis | `abd-retroperitoneal-fibrosis-v1.png` | 6 | 高 |  | RPF 冠狀主動脈周圍斑塊與輸尿管內移，對比淋巴瘤軸位推前主動脈，屬解剖示意。 | [[summary-graphics/briefs/abd-retroperitoneal-fibrosis\|brief]] |
| 16 | smoke-lung | `remaining-chcv-smoke-lung-v1.png` | 6 | 高 | ✓ | 四個圓形視窗以藍點、雲狀、囊腫與蜂巢網格示 RB-ILD、AMP、PLCH、CPFE 分布，屬彩色示意。 | [[summary-graphics/briefs/remaining-chcv-smoke-lung\|brief]] |
| 17 | acaos | `remaining-transfer-acaos-v1.png` | 5 | 中 |  | 以 Ao/PA 兩圓的橫斷示意標出冠狀動脈走在兩者之間，插圖承載走行位置；其餘為 icon | [[summary-graphics/briefs/remaining-transfer-acaos\|brief]] |
| 18 | contrast-enhanced-ultrasound | `remaining-other-ceus-microbubble-agents-v1.png` | 5 | 中 |  | 共用 CEUS 微泡圖：微泡剖面、血管內分布與聲波振盪序列，屬物理機轉示意 | [[summary-graphics/briefs/remaining-other-contrast-enhanced-ultrasound\|brief]] |
| 19 | gi-villous-lesions | `abd-gi-villous-lesions-v2.png` | 5 | 中 |  | 腸腔內菜花狀絨毛腫瘤與細紅色血管柄示意，標明形態概念，形態承載資訊 | [[summary-graphics/briefs/abd-gi-villous-lesions\|brief]] |
| 20 | moyamoya | `moyamoya-disease-v2.png` | 5 | 中 | ✓ | 與 moyamoya-disease-v2 共用圖；看圖為血管解剖與軸位腦線稿，各序列以箭頭標示非灰階影像。 | [[summary-graphics/briefs/remaining-nma-moyamoya\|brief]] |
| 21 | phyllodes-tumor | `remaining-bph-phyllodes-tumor-v1.png` | 5 | 中 |  | 扁平乳房實質分葉腫塊內含細長囊狀裂隙，旁有由小到大剪影表示快速增大，屬形態示意。 | [[summary-graphics/briefs/remaining-bph-phyllodes-tumor\|brief]] |
| 22 | psoriatic-arthritis | `msk-psoriatic-arthritis-v1.png` | 5 | 中 |  | 五卡小骨節示意：侵蝕加新骨、DIP 紅標、蓬鬆骨膜新骨、pencil-in-cup、整指腫脹。 | [[summary-graphics/briefs/msk-psoriatic-arthritis\|brief]] |
| 23 | cardiac-tumors | `remaining-transfer-cardiac-tumors-v1.png` | 5 | 高 |  | 三卡簡化心腔示意：黏液瘤由心房中隔蒂入 LA 等附著位置，插圖承載位置資訊 | [[summary-graphics/briefs/remaining-transfer-cardiac-tumors\|brief]] |
| 24 | dural-avf | `dural-avf-v1.png` | 5 | 高 | ✓ | 橫竇－乙狀竇與動脈分流、皮質靜脈逆流箭頭的解剖示意，右側為文字卡 | [[summary-graphics/briefs/dural-avf\|brief]] |
| 25 | meckel-diverticulum | `abd-meckel-diverticulum-v1.png` | 5 | 高 |  | 單一腸管畫出腸繫膜側與對側憩室盲端、連接頸及壁周發炎，屬解剖位置示意線稿。 | [[summary-graphics/briefs/abd-meckel-diverticulum\|brief]] |
| 26 | anterior-mediastinal-masses | `remaining-chcv-anterior-mediastinal-masses-v1.png` | 4 | 中 |  | 四欄腫塊示意含畸胎瘤脂肪液體鈣化剖面與甲狀腺向胸骨下連續延伸，插圖承載成分與位置 | [[summary-graphics/briefs/remaining-chcv-anterior-mediastinal-masses\|brief]] |
| 27 | chronic-cholecystitis | `abd-chronic-cholecystitis-v1.png` | 4 | 中 |  | 收縮膽囊包結石、增厚壁特寫與時鐘漸進上色 icon，部分插圖承載形態 | [[summary-graphics/briefs/abd-chronic-cholecystitis\|brief]] |
| 28 | foot-ankle-soft-tissue-masses | `msk-foot-ankle-soft-tissue-masses-v1.png` | 4 | 中 |  | 三欄囊腫、脂肪結節、足底筋膜結節 icon，含脂肪抑制暗化小圖；以形態位置為主 | [[summary-graphics/briefs/msk-foot-ankle-soft-tissue-masses\|brief]] |
| 29 | infiltrative-hcc | `abd-infiltrative-hcc-v1.png` | 4 | 中 |  | 門脈剖面內含紅色強化小血管的腫瘤瘤栓示意，強調管內強化線索，構造承載資訊 | [[summary-graphics/briefs/abd-infiltrative-hcc\|brief]] |
| 30 | pulmonary-tb | `remaining-chcv-pulmonary-tb-v1.png` | 4 | 中 |  | 與肺結核共用圖：幾何符號與上肺空洞環、分枝末端小點，屬型態示意，提醒文字為主。 | [[summary-graphics/briefs/remaining-chcv-pulmonary-tb\|brief]] |
| 31 | testicular-torsion | `remaining-other-testicular-torsion-v1.png` | 4 | 中 |  | 正常與扭轉精索的睪丸示意及放大 whirlpool 橫切面，描述為概念解剖，可能帶都卜勒色。 | [[summary-graphics/briefs/remaining-other-testicular-torsion\|brief]] |
| 32 | tumor-ablation | `remaining-other-tumor-ablation-v1.png` | 4 | 中 |  | 冰球外緣與較內側致死低溫區同心圓加冷凍探針示意，屬機轉概念圖，介於 A 與 B。 | [[summary-graphics/briefs/remaining-other-tumor-ablation\|brief]] |
| 33 | breast-implant-rupture | `remaining-bph-breast-implant-rupture-v1.png` | 4 | 高 |  | 同植入物破裂圖：平面剖面以橘色纖維囊、深色外殼、藍綠矽膠區分囊內外破裂 | [[summary-graphics/briefs/remaining-bph-breast-implant-rupture\|brief]] |
| 34 | bronchiectasis | `remaining-chcv-bronchiectasis-v1.png` | 4 | 高 |  | 支氣管與伴行動脈切面印戒徵、缺乏漸窄與近胸膜分支示意，插圖承載形態 | [[summary-graphics/briefs/remaining-chcv-bronchiectasis\|brief]] |
| 35 | developmental-dysplasia-hip | `msk-ddh-hip-lines-v2.png` | 4 | 高 | ✓ | 骨盆正位骨骼線稿上畫 H、P 線、股骨頭位置與 Shenton arc，解剖關係承載資訊 | [[summary-graphics/briefs/msk-ddh-hip-lines\|brief]] |
| 36 | endoleak | `remaining-transfer-endoleak-v1.png` | 4 | 高 |  | 三種支架與瘤囊垂直示意，紅色箭頭標出各型漏血來源，血流機轉承載資訊 | [[summary-graphics/briefs/remaining-transfer-endoleak\|brief]] |
| 37 | gamekeeper-thumb | `msk-gamekeeper-thumb-v2.png` | 4 | 高 |  | 拇指 MCP 尺側特寫，Stener 斷端位於 aponeurosis 淺側，構造關係承載資訊 | [[summary-graphics/briefs/msk-gamekeeper-thumb\|brief]] |
| 38 | gynecomastia-imaging | `remaining-bph-gynecomastia-imaging-v1.png` | 4 | 高 |  | 三個男性乳房剖面示意比較乳暈下扇形組織、脂肪與偏心腫塊，形態位置承載資訊 | [[summary-graphics/briefs/remaining-bph-gynecomastia-imaging\|brief]] |
| 39 | hemochromatosis-mri | `abd-hepatic-iron-overload-mri-v1.png` | 4 | 高 | ✓ | 肝、胰、脾、骨髓器官 icon 以深色表示受累分布，分布對比為核心資訊；⚠ 脾臟畫成腎形（有腎門、腎形輪廓與腎門血管），原發與續發兩欄皆同 | [[summary-graphics/briefs/abd-hemochromatosis-mri\|brief]] |
| 40 | inflammatory-bowel-disease | `abd-inflammatory-bowel-disease-v3.png` | 4 | 高 |  | 兩欄腸壁剖面：UC 僅黏膜紅色、Crohn 全層發炎與跨壁瘻管及狹窄 | [[summary-graphics/briefs/abd-inflammatory-bowel-disease\|brief]] |
| 41 | lam | `remaining-chcv-lam-plch-v1.png` | 4 | 高 |  | 兩個冠狀肺輪廓比較 LAM 瀰漫含肋膈角薄壁囊與 PLCH 上中肺不規則囊結節分布 | [[summary-graphics/briefs/remaining-chcv-lam-plch\|brief]] |
| 42 | male-breast-cancer | `remaining-bph-gynecomastia-imaging-v1.png` | 4 | 高 |  | 三個男性乳房剖面示意比較乳暈下扇形組織、脂肪與偏心腫塊，形態位置承載資訊 | [[summary-graphics/briefs/remaining-bph-gynecomastia-imaging\|brief]] |
| 43 | may-thurner | `remaining-chcv-may-thurner-v1.png` | 4 | 高 |  | 局部側面剖面依前後排列右髂總動脈、受壓左髂總靜脈與 L5 椎體，插圖承載解剖壓迫關係。 | [[summary-graphics/briefs/remaining-chcv-may-thurner\|brief]] |
| 44 | necrotizing-fasciitis-imaging | `msk-necrotizing-fasciitis-imaging-v1.png` | 4 | 高 | ✓ | 看圖：五格皮膚／脂肪／深筋膜／肌肉分層剖面，畫沿深筋膜氣液、增厚與不強化區，屬彩色解剖示意。 | [[summary-graphics/briefs/msk-necrotizing-fasciitis-imaging\|brief]] |
| 45 | nonspecific-interstitial-pneumonia | `remaining-chcv-ipf-v1.png` | 4 | 高 | ✓ | 看圖：UIP 肺底蜂窩與 NSIP 下肺點狀 GGO 的彩色肺輪廓分布示意，標明非真實 CT。 | [[summary-graphics/briefs/remaining-chcv-ipf\|brief]] |
| 46 | ovarian-tumors-imaging | `abd-ovarian-tumors-imaging-v2.png` | 4 | 高 | ✓ | 看圖：四格彩色卵巢囊腫剖面，示脂肪、Rokitansky 結節、鈣化與抑脂後變暗，非擬真影像。 | [[summary-graphics/briefs/abd-ovarian-tumors-imaging\|brief]] |
| 47 | plch | `remaining-chcv-lam-plch-v1.png` | 4 | 高 |  | 兩欄冠狀肺輪廓：LAM 全肺含肋膈角均勻薄壁圓囊、PLCH 上中肺不規則囊與結節，表示分布。 | [[summary-graphics/briefs/remaining-chcv-lam-plch\|brief]] |
| 48 | renal-aml | `abd-renal-angiomyolipoma-v1.png` | 4 | 高 | ✓ | 剖面腎臟示 AML 脂肪、血管、平滑肌組成，右側 TSC 雙腎多發結節，屬解剖組成與分布示意。 | [[summary-graphics/briefs/abd-renal-aml\|brief]] |
| 49 | sturge-weber-syndrome | `sturge-weber-syndrome-v1.png` | 4 | 高 | ✓ | 四格皮質剖面示軟腦膜靜脈、tram-track 鈣化、脈絡叢增大與軟腦膜強化，彩色插畫承載徵象。 | [[summary-graphics/briefs/sturge-weber-syndrome\|brief]] |
| 50 | ureteral-duplication | `abd-duplex-collecting-system-v4.png` | 4 | 高 |  | 上下極兩條彩色引流路徑至膀胱的解剖關係示意，含 Weigert–Meyer 開口位置。 | [[summary-graphics/briefs/abd-duplex-collecting-system\|brief]] |
| 51 | acute-pyelonephritis | `abd-acute-pyelonephritis-v1.png` | 3 | 中 |  | 概念腎臟切面畫楔形低強化與放射狀條紋，明言無 CT 紋理；若成灰階切面則需改 C | [[summary-graphics/briefs/abd-acute-pyelonephritis\|brief]] |
| 52 | aortic-stenosis | `remaining-transfer-aortic-stenosis-v2.png` | 3 | 中 |  | 兩個 en-face 三瓣葉主動脈瓣示意關閉與開啟及 planimetry 描繪，瓣口形態承載資訊 | [[summary-graphics/briefs/remaining-transfer-aortic-stenosis\|brief]] |
| 53 | arrhythmogenic-rv-dysplasia | `remaining-transfer-arrhythmogenic-rv-dysplasia-v1.png` | 3 | 中 |  | cine 式 RV 舒張／收縮輪廓與局部外凸紅箭頭表現室壁運動異常，加容積量表 icon | [[summary-graphics/briefs/remaining-transfer-arrhythmogenic-rv-dysplasia\|brief]] |
| 54 | autoimmune-pancreatitis | `abd-autoimmune-pancreatitis-v1.png` | 3 | 中 |  | 腫脹胰臟 icon 帶暗色外緣包膜與兩時相顏色強化面板，屬彩色概念示意 | [[summary-graphics/briefs/abd-autoimmune-pancreatitis\|brief]] |
| 55 | biliary-atresia | `abd-biliary-atresia-v1.png` | 3 | 中 |  | 抽象藍色門脈圓前上方亮色纖維三角與不規則小膽囊 icon，屬彩色概念位置示意 | [[summary-graphics/briefs/abd-biliary-atresia\|brief]] |
| 56 | brodie-abscess | `msk-brodie-abscess-v1.png` | 3 | 中 |  | 長骨幹骺端腔洞位置、硬化緣與 T1 環狀分層示意，MSK 系列多為彩色骨骼線稿 | [[summary-graphics/briefs/msk-brodie-abscess\|brief]] |
| 57 | cardiac-tamponade | `remaining-transfer-cardiac-tamponade-v1.png` | 3 | 中 |  | 心臟橫斷示意外圍藍色心包液與向內壓力箭頭，表現受壓機轉 | [[summary-graphics/briefs/remaining-transfer-cardiac-tamponade\|brief]] |
| 58 | color-vs-power-doppler | `remaining-other-color-vs-power-doppler-v1.png` | 3 | 中 |  | 兩張分支血管圖比較紅藍 color Doppler 與單色 power，屬彩色顯示機轉示意非灰階 US | [[summary-graphics/briefs/remaining-other-color-vs-power-doppler\|brief]] |
| 59 | croup-steeple-sign | `remaining-bph-croup-steeple-sign-v1.png` | 3 | 中 |  | 正面氣管氣柱簡圖比較正常與聲門下對稱變窄 steeple；若生成成 X 光樣需改 C | [[summary-graphics/briefs/remaining-bph-croup-steeple-sign\|brief]] |
| 60 | ectopic-pregnancy | `abd-ectopic-pregnancy-v1.png` | 3 | 中 |  | 子宮與輸卵管線稿、管內妊娠囊與分離卵巢，另附 tubal ring 圖示；以解剖位置為主 | [[summary-graphics/briefs/abd-ectopic-pregnancy\|brief]] |
| 61 | enchondromatosis | `msk-enchondromatosis-v1.png` | 3 | 中 |  | 骨內軟骨病灶與 Maffucci 軟組織血管病灶、phleboliths 位置的概念骨形示意 | [[summary-graphics/briefs/msk-enchondromatosis\|brief]] |
| 62 | fast-exam | `remaining-other-fast-exam-v1.png` | 3 | 中 |  | 軀幹輪廓上以圓點標示心包、RUQ、LUQ、骨盆、胸部掃描視窗位置，位置關係為主 | [[summary-graphics/briefs/remaining-other-fast-exam\|brief]] |
| 63 | juvenile-nasopharyngeal-angiofibroma | `remaining-bph-juvenile-nasopharyngeal-angiofibroma-v1.png` | 3 | 中 |  | 側視幾何位置圖：上頷竇後壁前弓與後方血管腫塊（Holman–Miller），位置關係承載資訊 | [[summary-graphics/briefs/remaining-bph-juvenile-nasopharyngeal-angiofibroma\|brief]] |
| 64 | lisfranc-injury | `msk-lisfranc-injury-v1.png` | 3 | 中 |  | C1、C2、M1、M2 方塊位置圖與韌帶、fleck 骨片，非寫實解剖但位置關係承載資訊 | [[summary-graphics/briefs/msk-lisfranc-injury\|brief]] |
| 65 | lymphoid-interstitial-pneumonia | `remaining-rootch-lymphoid-interstitial-pneumonia-v1.png` | 3 | 中 |  | 霧狀磨玻璃肺實質中薄壁空心囊的放大插圖與鄰近血管，徵象示意承載資訊 | [[summary-graphics/briefs/remaining-rootch-lymphoid-interstitial-pneumonia\|brief]] |
| 66 | myocarditis-mri | `remaining-chcv-myocarditis-mri-v1.png` | 3 | 中 |  | 兩框以加號連接 T2 與 T1 證據，配抽象心肌圓環、外緣黃色 LGE；核心為準則文字，環形示意分布。 | [[summary-graphics/briefs/remaining-chcv-myocarditis-mri\|brief]] |
| 67 | pediatric-neuroblastic-tumors | `abd-pediatric-neuroblastic-tumors-v2.png` | 3 | 中 |  | 四卡局部圖標：腎上方腫塊、白色鈣點、紫色腫塊包繞紅藍血管、脊柱輪廓，屬簡化解剖示意。 | [[summary-graphics/briefs/abd-pediatric-neuroblastic-tumors\|brief]] |
| 68 | pneumothorax-imaging | `remaining-chcv-pneumothorax-imaging-v1.png` | 3 | 中 |  | 左圖肺與胸壁間胸膜腔、胸膜線外無肺紋的彩色解剖示意，第三卡已簡化為純文字。 | [[summary-graphics/briefs/remaining-chcv-pneumothorax-imaging\|brief]] |
| 69 | pseudomyxoma-peritonei | `abd-pseudomyxoma-peritonei-v1.png` | 3 | 中 |  | 風格化軸位腹部：肝脾被器官外黏液壓出扇貝狀凹痕、網膜結節；軸位切面可能偏 CT 樣。 | [[summary-graphics/briefs/abd-pseudomyxoma-peritonei\|brief]] |
| 70 | pulmonary-amyloidosis | `remaining-rootch-pulmonary-amyloidosis-v1.png` | 3 | 中 |  | 三格示意結節型、氣管支氣管型（後壁膜受累橘色沉積）、瀰漫間隔型，屬構造分布示意。 | [[summary-graphics/briefs/remaining-rootch-pulmonary-amyloidosis\|brief]] |
| 71 | renal-oncocytoma | `abd-renal-cell-carcinoma-v1.png` | 3 | 中 |  | 三欄同尺寸腎腫瘤示意以色彩表現強化程度與中央疤痕，屬病灶型態示意，未指定灰階切面。 | [[summary-graphics/briefs/abd-renal-cell-carcinoma\|brief]] |
| 72 | septic-pulmonary-emboli | `remaining-chcv-septic-pulmonary-emboli-v1.png` | 3 | 中 |  | 讀回備註提周邊多發病灶、空洞與楔形底朝胸膜，屬肺部分布示意，未看圖。 | [[summary-graphics/briefs/remaining-chcv-septic-pulmonary-emboli\|brief]] |
| 73 | achondroplasia | `msk-achondroplasia-v2.png` | 3 | 高 |  | 骨骼外形示意近端肢體縮短、方形髂骨翼、椎弓根間距變窄，插圖本身承載形態資訊 | [[summary-graphics/briefs/msk-achondroplasia\|brief]] |
| 74 | adenomyosis-mri | `abd-adenomyosis-mri-v1.png` | 3 | 高 | ✓ | 看圖：彩色子宮剖面畫增厚交界區與散在腺體亮點，T2 小圓亦為彩色示意非灰階 MRI | [[summary-graphics/briefs/abd-adenomyosis-mri\|brief]] |
| 75 | bladder-injury-ct-cystography | `abd-bladder-injury-ct-cystography-v1.png` | 3 | 高 |  | 兩個膀胱概念圖比較頂部漏入腸圈間與側方漏到膀胱周圍腹膜外，插圖承載位置 | [[summary-graphics/briefs/abd-bladder-injury-ct-cystography\|brief]] |
| 76 | bronchiolitis-classification | `remaining-chcv-bronchiolitis-imaging-v1.png` | 3 | 高 | ✓ | 看圖：藍色支氣管樹末梢 tree-in-bud 與藍色深淺多邊形 mosaic 示意，彩色非灰階 | [[summary-graphics/briefs/remaining-chcv-bronchiolitis-imaging\|brief]] |
| 77 | choledochal-cyst | `abd-choledochal-cyst-v1.png` | 3 | 高 |  | 膽管樹示意比較 Type I 肝外擴張與 IVA 肝內外皆擴張，膽囊分開，屬解剖示意 | [[summary-graphics/briefs/abd-choledochal-cyst\|brief]] |
| 78 | chondroblastoma | `msk-chondroblastoma-v2.png` | 3 | 高 |  | 四張骨病灶卡：股骨遠端骨骺病灶位於生長板下、薄硬化緣、點狀鈣化與水腫暈 | [[summary-graphics/briefs/msk-chondroblastoma\|brief]] |
| 79 | chronic-pulmonary-thromboembolism | `remaining-chcv-pulmonary-embolism-acute-vs-chronic-v1.png` | 3 | 高 |  | 肺動脈剖面與肺臟插圖卡呈現偏心貼壁血栓、web 與馬賽克灌注，色彩代表組織非 CT 灰階 | [[summary-graphics/briefs/remaining-chcv-pulmonary-embolism-acute-vs-chronic\|brief]] |
| 80 | colon-volvulus | `abd-colon-volvulus-v1.png` | 3 | 高 |  | 兩個獨立結腸環示意乙狀結腸與盲腸基部扭轉，另畫 whirl 與 beak 示意 | [[summary-graphics/briefs/abd-colon-volvulus\|brief]] |
| 81 | cpa-masses | `cpa-masses-v2.png` | 3 | 高 | ✓ | 看圖：彩色卡通解剖畫內耳道腫瘤、硬膜基底腫瘤與鑽縫包繞血管神經的表皮樣囊腫 | [[summary-graphics/briefs/cpa-masses\|brief]] |
| 82 | fabry-disease-pulvinar | `remaining-nma-fabry-disease-pulvinar-v1.png` | 3 | 高 | ✓ | 兩側視丘示意以綠色標出枕核位置，配三張文字卡；插圖承載位置資訊；⚠ 左側視丘畫在影像左（觀看者方位），與放射影像左右慣例相反；兩側視丘畫成分離蛋形，解剖過度簡化 | [[summary-graphics/briefs/remaining-nma-fabry-disease-pulvinar\|brief]] |
| 83 | glenoid-labral-lesions | `msk-glenoid-labral-lesions-v2.png` | 3 | 高 |  | 四型盂唇損傷剖面示意骨膜與盂唇移位關係，構造關係承載資訊 | [[summary-graphics/briefs/msk-glenoid-labral-lesions\|brief]] |
| 84 | groin-hernia | `abd-groin-hernia-v1.png` | 3 | 高 | ✓ | 三欄以下腹壁血管、腹股溝韌帶、股靜脈為地標標示疝頸位置，內外側關係正確 | [[summary-graphics/briefs/abd-groin-hernia\|brief]] |
| 85 | hand-bone-tumors | `msk-hand-bone-tumors-v1.png` | 3 | 高 |  | 指骨剖面比較髓內膨脹軟骨病灶與骨表面骨化腫塊，構造關係承載資訊 | [[summary-graphics/briefs/msk-hand-bone-tumors\|brief]] |
| 86 | lacunar-infarction | `remaining-nma-lacunar-infarction-v1.png` | 3 | 高 | ✓ | 穿通動脈末端急性病灶與慢性空洞符號示意，非 MRI；DWI／ADC 僅為文字 | [[summary-graphics/briefs/remaining-nma-lacunar-infarction\|brief]] |
| 87 | multiple-sclerosis-imaging | `multiple-sclerosis-imaging-v2.png` | 3 | 高 | ✓ | 看圖：冠狀腦插畫白質斑塊、腦室旁 Dawson fingers 沿靜脈排列、強化病灶與視神經，屬彩色解剖線稿。 | [[summary-graphics/briefs/multiple-sclerosis-imaging\|brief]] |
| 88 | pancreatic-ipmn | `abd-pancreatic-ipmn-v1.png` | 3 | 高 |  | 三個水平胰管線圖：主胰管擴張、分支葡萄囊交通、兩者合併，屬導管構造示意。 | [[summary-graphics/briefs/abd-pancreatic-ipmn\|brief]] |
| 89 | papillary-necrosis | `abd-papillary-necrosis-v2.png` | 3 | 高 |  | 局部腎盞圖：藍色對比劑進入乳頭腔、ball-on-tee 與 lobster-claw 形態、脫落組織充盈缺損。 | [[summary-graphics/briefs/abd-papillary-necrosis\|brief]] |
| 90 | parosteal-osteosarcoma | `msk-parosteal-osteosarcoma-v1.png` | 3 | 高 |  | 單獨長骨標 Posterior，表面寬基底分葉骨化腫塊與部分 cleavage plane，屬形態示意。 | [[summary-graphics/briefs/msk-parosteal-osteosarcoma\|brief]] |
| 91 | pediatric-intussusception-types | `abd-pediatric-intussusception-types-v1.png` | 3 | 高 | ✓ | 看圖：彩色腸管剖面比較較大 ileocolic 與較短細小腸套疊，另有蠕動與追蹤放大鏡 icon。 | [[summary-graphics/briefs/abd-pediatric-intussusception-types\|brief]] |
| 92 | pulmonary-sequestration | `remaining-chcv-pulmonary-sequestration-v1.png` | 3 | 高 |  | 兩欄下肺與降主動脈示意：肺葉內型共用臟層胸膜 vs 肺葉外型獨立胸膜與供血動脈。 | [[summary-graphics/briefs/remaining-chcv-pulmonary-sequestration\|brief]] |
| 93 | shoulder-dislocation | `msk-shoulder-dislocation-v1.png` | 3 | 高 |  | 孤立肱骨頭簡化軸位示意，標前後內外方位與 Hill-Sachs、Bankart 位置，屬解剖位置示意。 | [[summary-graphics/briefs/msk-shoulder-dislocation\|brief]] |
| 94 | solid-pseudopapillary-neoplasm | `abd-solid-pseudopapillary-neoplasm-v1.png` | 3 | 高 |  | 胰臟輪廓上包膜圓形腫塊，剖面示實質、囊變與暗紅出血，屬病灶組成示意。 | [[summary-graphics/briefs/abd-solid-pseudopapillary-neoplasm\|brief]] |
| 95 | sufe-vs-perthes-disease | `msk-sufe-vs-perthes-disease-v2.png` | 3 | 高 |  | 兩個近端股骨骨骺幾何示意，SCFE 相對位移對比 Perthes 骨骺變扁碎裂，屬型態示意。 | [[summary-graphics/briefs/msk-sufe-vs-perthes-disease\|brief]] |
| 96 | testicular-seminoma | `remaining-bph-testicular-seminoma-v1.png` | 3 | 高 | ✓ | 彩色睪丸剖面插畫示實質內暗灰均質腫塊與內部血管，非灰階超音波面板。 | [[summary-graphics/briefs/remaining-bph-testicular-seminoma\|brief]] |
| 97 | ulnar-collateral-ligament-injury | `msk-ulnar-collateral-ligament-injury-v1.png` | 3 | 高 |  | 冠狀內側肘部示內上髁至 sublime tubercle，液體延伸至遠端附著深面 T sign，屬解剖示意。 | [[summary-graphics/briefs/msk-ulnar-collateral-ligament-injury\|brief]] |
| 98 | upj-obstruction | `abd-upj-obstruction-v1.png` | 3 | 高 |  | 腎集尿系統擴張與 UPJ 狹窄，交界外側小紅色跨越血管，屬解剖機轉示意。 | [[summary-graphics/briefs/abd-upj-obstruction\|brief]] |
| 99 | ureteral-calculi-imaging | `abd-ureteral-filling-defect-v1.png` | 3 | 高 | ✓ | 三格輸尿管剖面插畫示結石、可移動血塊與壁附著 UTUC，彩色示意承載型態資訊。 | [[summary-graphics/briefs/abd-ureteral-calculi-imaging\|brief]] |
| 100 | xanthogranulomatous-pyelonephritis | `abd-xanthogranulomatous-pyelonephritis-v1.png` | 3 | 高 |  | 腫大腎臟剖面多個圓形低密度腔圍繞收縮腎盂內結石，屬 bear-paw 型態示意。 | [[summary-graphics/briefs/abd-xanthogranulomatous-pyelonephritis\|brief]] |
| 101 | breast-spiculated-mass | `remaining-bph-breast-spiculated-mass-v1.png` | 2 | 低 |  | prompt 只描述底部警語，推測為多種毛刺狀腫塊外形比較；若畫成乳攝樣則屬 C | [[summary-graphics/briefs/remaining-bph-breast-spiculated-mass\|brief]] |
| 102 | retinoblastoma | `retinoblastoma-v1.png` | 2 | 低 |  | 構圖僅寫每項事實一格，推測含眼球與鈣化腫塊示意及臨床 icon，未看圖、資訊不足。 | [[summary-graphics/briefs/retinoblastoma\|brief]] |
| 103 | adrenocortical-carcinoma | `abd-adrenocortical-carcinoma-v1.png` | 2 | 中 |  | 孤立異質腎上腺腫塊含壞死、藍色管腔內延伸與檢驗 icon，插圖承載形態與侵犯機轉 | [[summary-graphics/briefs/abd-adrenocortical-carcinoma\|brief]] |
| 104 | anomalous-pancreatobiliary-duct-union | `abd-anomalous-pancreatobiliary-duct-union-v1.png` | 2 | 中 |  | 抽象 Y 型雙管於十二指腸壁帶之外匯合並畫逆流箭頭，插圖承載解剖關係與機轉 | [[summary-graphics/briefs/abd-anomalous-pancreatobiliary-duct-union\|brief]] |
| 105 | ards-pulmonary-edema-differential | `remaining-chcv-ards-pulmonary-edema-differential-v1.png` | 2 | 中 | ✓ | 看圖：多為 icon，但肺 icon 以斑點表現雙側不均勻陰影與依賴區實變分布 | [[summary-graphics/briefs/remaining-chcv-ards-pulmonary-edema-differential\|brief]] |
| 106 | baker-cyst | `msk-baker-cyst-v1.png` | 2 | 中 |  | 軸位概念圖畫囊頸位於半膜肌腱與腓腸肌內側頭之間，另有 T1/T2 深淺囊 icon | [[summary-graphics/briefs/msk-baker-cyst\|brief]] |
| 107 | budd-chiari-syndrome | `abd-budd-chiari-syndrome-v1.png` | 2 | 中 |  | 斑駁上色肝臟、器官 icon 與分支靜脈側枝示意，塗色表示受累分布 | [[summary-graphics/briefs/abd-budd-chiari-syndrome\|brief]] |
| 108 | ceus-microbubble-agents | `remaining-other-ceus-microbubble-agents-v1.png` | 2 | 中 |  | 微泡剖面（氣體核心、外殼）、血管腔內不外滲及聲波振盪序列，屬物理機轉示意 | [[summary-graphics/briefs/remaining-other-ceus-microbubble-agents\|brief]] |
| 109 | characteristic-xray-physics | `remaining-other-characteristic-xray-physics-v1.png` | 2 | 中 |  | 電子內層空缺、外層向內躍遷釋出光子的能階示意加線光譜，屬物理機轉圖 | [[summary-graphics/briefs/remaining-other-characteristic-xray-physics\|brief]] |
| 110 | corpus-callosum-agenesis-signs | `corpus-callosum-agenesis-signs-v1.png` | 2 | 中 |  | 兩張簡化腦室幾何輪廓：軸位平行分離側腦室、冠狀上翹額角與高位第三腦室 | [[summary-graphics/briefs/corpus-callosum-agenesis-signs\|brief]] |
| 111 | ectopic-ureter | `abd-ectopic-ureter-v1.png` | 2 | 中 |  | 腎至輸尿管路徑與開口終點方塊示意，非解剖圖但呈現路徑關係，介於 A、B 之間 | [[summary-graphics/briefs/abd-ectopic-ureter\|brief]] |
| 112 | ev71-cns-complications | `ev71-cns-complications-v1.png` | 2 | 中 |  | 脊髓橫切示意前角受累與腹側神經根強化；以解剖位置為主，含 T2 高訊號標示 | [[summary-graphics/briefs/ev71-cns-complications\|brief]] |
| 113 | ewing-sarcoma-family | `msk-ewing-sarcoma-family-v1.png` | 2 | 中 |  | 骨骼示意 permeative 破壞、洋蔥皮骨膜反應與骨外腫塊；MRI 欄為概念圖與掃描器圖示 | [[summary-graphics/briefs/msk-ewing-sarcoma-family\|brief]] |
| 114 | fournier-gangrene | `abd-fournier-gangrene-v2.png` | 2 | 中 |  | 軟組織層放大示意增厚筋膜、氣泡與積液，標明筋膜概念示意，構造承載資訊 | [[summary-graphics/briefs/abd-fournier-gangrene\|brief]] |
| 115 | hemophilic-arthropathy | `msk-hemophilic-arthropathy-v1.png` | 2 | 中 |  | 關節積血、含鐵血黃素 blooming 概念圈、軟骨下囊腫與髁間窩變寬示意 | [[summary-graphics/briefs/msk-hemophilic-arthropathy\|brief]] |
| 116 | hepatoblastoma-imaging | `abd-hepatic-neoplasm-pediatric-v1.png` | 2 | 中 |  | 兩欄肝臟示意比較幼兒實質腫塊含鈣化與青少年 HCC，配年齡 icon | [[summary-graphics/briefs/abd-hepatic-neoplasm-pediatric\|brief]] |
| 117 | heterotopic-pancreas | `abd-heterotopic-pancreas-v2.png` | 2 | 中 |  | 胃壁剖面黏膜下結節、中央臍凹與小導管示意，形態承載資訊 | [[summary-graphics/briefs/abd-heterotopic-pancreas\|brief]] |
| 118 | intramuscular-myxoma | `msk-intramuscular-myxoma-v1.png` | 2 | 中 |  | 肌纖維內橢圓腫塊與上下 fat cap、周圍水腫示意；訊號高低以抽象 icon 表示 | [[summary-graphics/briefs/msk-intramuscular-myxoma\|brief]] |
| 119 | kartagener-syndrome | `remaining-chcv-kartagener-syndrome-v1.png` | 2 | 中 |  | 前視示意內臟反位（心、胃、肝位置）加鼻竇與支氣管擴張，解剖位置承載資訊 | [[summary-graphics/briefs/remaining-chcv-kartagener-syndrome\|brief]] |
| 120 | kawasaki-disease-imaging | `remaining-bph-kawasaki-disease-imaging-v1.png` | 2 | 中 |  | 冠狀動脈節段梭形動脈瘤示意加心臟 icon，形態承載資訊 | [[summary-graphics/briefs/remaining-bph-kawasaki-disease-imaging\|brief]] |
| 121 | krukenberg-tumor | `abd-krukenberg-tumor-v1.png` | 2 | 中 |  | 子宮兩側實質卵巢腫塊內小囊腔與放大囊壁示意，明令不畫擬真患者 | [[summary-graphics/briefs/abd-krukenberg-tumor\|brief]] |
| 122 | lemierre-syndrome | `lemierre-syndrome-v1.png` | 2 | 中 |  | 口咽感染經頸部間隙至 IJV 血栓與肺栓塞的面板，路徑可改流程但含解剖示意 | [[summary-graphics/briefs/lemierre-syndrome\|brief]] |
| 123 | lung-cystic-airspace-malignancy | `remaining-root2-lung-cystic-airspace-malignancy-v1.png` | 2 | 中 |  | 四卡圓形囊腔與結節／壁厚關係示意（Mascalchi 四型），幾何構造承載資訊 | [[summary-graphics/briefs/remaining-root2-lung-cystic-airspace-malignancy\|brief]] |
| 124 | mccune-albright | `msk-mccune-albright-v2.png` | 2 | 中 |  | 四卡分別畫長骨毛玻璃膨大、不規則邊緣皮膚斑、內分泌腺與鑲嵌細胞，骨與皮斑形態帶部分資訊。 | [[summary-graphics/briefs/msk-mccune-albright\|brief]] |
| 125 | meigs-syndrome | `abd-meigs-syndrome-v1.png` | 2 | 中 |  | 三個獨立器官 icon：卵巢實質腫塊、腹部輪廓少量積水、胸廓一側底部積水，以塗色表示分布。 | [[summary-graphics/briefs/abd-meigs-syndrome\|brief]] |
| 126 | meniscal-tear-patterns | `msk-meniscal-tear-patterns-v3.png` | 2 | 中 |  | 孤立新月形半月板標後角，近照 Wrisberg 韌帶附著旁裂隙，另配 ACL 與放大鏡 icon，屬局部解剖示意。 | [[summary-graphics/briefs/msk-meniscal-tear-patterns\|brief]] |
| 127 | mirizzi-syndrome | `abd-mirizzi-syndrome-v1.png` | 2 | 中 |  | 僅有標題文字；依 QA 圖為膽囊頸結石自外側壓迫 CHD 並畫上游擴張，屬膽道解剖示意。 | [[summary-graphics/briefs/abd-mirizzi-syndrome\|brief]] |
| 128 | osteochondritis-dissecans | `msk-osteochondritis-dissecans-v2.png` | 2 | 中 |  | 抽象骨軟骨層剖面：藍軟骨、米色骨、局灶碎片與囊變，第四卡 T2 訊號色票，屬構造示意。 | [[summary-graphics/briefs/msk-osteochondritis-dissecans\|brief]] |
| 129 | ovarian-mass-benign-vs-malignant | `abd-ovarian-mass-benign-vs-malignant-v1.png` | 2 | 中 |  | 四卡：薄壁單囊、附壁乳突與厚隔、血脂碎屑三符號、US→MRI 流程，前兩卡形態承載資訊。 | [[summary-graphics/briefs/abd-ovarian-mass-benign-vs-malignant\|brief]] |
| 130 | pediatric-presacral-masses | `abd-pediatric-presacral-masses-v1.png` | 2 | 中 |  | 三欄局部符號：含脂肪鈣點囊、細頸連硬膜囊的液囊、多房液囊，形態符號承載鑑別資訊。 | [[summary-graphics/briefs/abd-pediatric-presacral-masses\|brief]] |
| 131 | pituicytoma | `pituicytoma-v1.png` | 2 | 中 |  | 未看圖；神經科逐條面板模板，多為鞍區／漏斗解剖示意，推測屬彩色線稿；不排除含 MR 小框。 | [[summary-graphics/briefs/pituicytoma\|brief]] |
| 132 | pneumopericardium-signs | `remaining-chcv-pneumopericardium-signs-v1.png` | 2 | 中 |  | 兩欄概念示意：心形外封閉氣體環對比縱膈長條向頸部延伸氣泡，明說非假胸片。 | [[summary-graphics/briefs/remaining-chcv-pneumopericardium-signs\|brief]] |
| 133 | progressive-massive-fibrosis | `remaining-rootch-progressive-massive-fibrosis-v1.png` | 2 | 中 |  | 扁平雙肺圖：上肺深灰不規則團塊含鈣點、周圍氣腫暈與指向肺門箭頭；深灰團塊略近影像感。 | [[summary-graphics/briefs/remaining-rootch-progressive-massive-fibrosis\|brief]] |
| 134 | pulmonary-artery-enlargement | `remaining-transfer-pulmonary-artery-enlargement-v1.png` | 2 | 中 |  | 三張象形卡：中央擴大周邊稀疏、分支增多、瓣膜狹窄後擴張，血管形態承載鑑別資訊。 | [[summary-graphics/briefs/remaining-transfer-pulmonary-artery-enlargement\|brief]] |
| 135 | pulmonary-calcification | `remaining-root2-pulmonary-calcification-v1.png` | 2 | 中 |  | 三卡：含金色鈣點的珊瑚色結節、腎臟 icon 加瀰漫沉積、骨化示意，屬機轉與形態示意。 | [[summary-graphics/briefs/remaining-root2-pulmonary-calcification\|brief]] |
| 136 | renal-venous-thrombosis | `remaining-nma-renal-venous-thrombosis-v1.png` | 2 | 中 |  | 腎靜脈內灰色血栓對比紅色帶血管癌栓並連續腎腫塊，以色碼示意，構圖描述簡略。 | [[summary-graphics/briefs/remaining-nma-renal-venous-thrombosis\|brief]] |
| 137 | scimitar-syndrome | `remaining-chcv-scimitar-syndrome-v1.png` | 2 | 中 |  | 讀回備註示右側較小肺與彎刀靜脈接 IVC 的扁平示意，屬解剖引流關係，未看圖。 | [[summary-graphics/briefs/remaining-chcv-scimitar-syndrome\|brief]] |
| 138 | sclerosing-bone-dysplasias | `msk-sclerosing-bone-dysplasias-v1.png` | 2 | 中 |  | 三種骨骼示意畫骨島、髓質條紋與流蠟樣皮質增厚，接近X光型態但描述為非灰階示意。 | [[summary-graphics/briefs/msk-sclerosing-bone-dysplasias\|brief]] |
| 139 | splenic-trauma | `abd-splenic-trauma-v1.png` | 2 | 中 |  | 早期與延遲期示意特寫，比較不規則外滲擴大與局限假性動脈瘤，涉 CT 分期但為示意。 | [[summary-graphics/briefs/abd-splenic-trauma\|brief]] |
| 140 | testicular-microlithiasis | `remaining-nma-testicular-microlithiasis-v1.png` | 2 | 中 |  | 藍色橢圓器官符號內散在白點示微石，屬象徵性 icon，介於 A 與 B 之間。 | [[summary-graphics/briefs/remaining-nma-testicular-microlithiasis\|brief]] |
| 141 | tracheal-tumors | `remaining-chcv-tracheal-tumors-v1.png` | 2 | 中 |  | 構圖空白，依同系列推測為氣管腔內病灶與黏膜下縱向延伸示意，未看圖。 | [[summary-graphics/briefs/remaining-chcv-tracheal-tumors\|brief]] |
| 142 | vsd-types | `remaining-root3-vsd-types-v1.png` | 2 | 中 |  | 四卡抽象中隔補片圖示膜周、肌部等缺損邊界關係，非完整心臟，介於 A 與 B。 | [[summary-graphics/briefs/remaining-root3-vsd-types\|brief]] |
| 143 | accessory-ossicles-foot | `msk-accessory-ossicles-foot-v2.png` | 2 | 高 |  | 三張足部局部解剖線稿卡標示距骨後、舟狀骨內側、骰骨旁副骨位置，屬解剖定位示意 | [[summary-graphics/briefs/msk-accessory-ossicles-foot\|brief]] |
| 144 | acute-appendicitis-imaging | `abd-acute-appendicitis-imaging-v1.png` | 2 | 高 |  | 盲腸延伸之盲端闌尾腫脹與周圍粉紅脂肪發炎的解剖線稿，插圖承載病變位置與形態 | [[summary-graphics/briefs/abd-acute-appendicitis-imaging\|brief]] |
| 145 | allergic-bronchopulmonary-aspergillosis | `remaining-chcv-allergic-bronchopulmonary-aspergillosis-v2.png` | 2 | 高 | ✓ | 看圖：彩色支氣管樹中央擴張與 finger-in-glove 黏液栓插畫；HAM 亮度比較為抽象形狀 | [[summary-graphics/briefs/remaining-chcv-allergic-bronchopulmonary-aspergillosis\|brief]] |
| 146 | ankylosing-spondylitis | `msk-ankylosing-spondylitis-v2.png` | 2 | 高 |  | 四卡線稿：對稱薦髂關節、關節旁骨髓水腫上色、方形椎體與細邊緣骨橋，屬解剖示意 | [[summary-graphics/briefs/msk-ankylosing-spondylitis\|brief]] |
| 147 | aortic-coarctation | `remaining-bph-aortic-coarctation-v1.png` | 2 | 高 |  | 主動脈弓線稿標左鎖骨下動脈並於其遠端峽部畫短段縮窄，插圖承載解剖定位 | [[summary-graphics/briefs/remaining-bph-aortic-coarctation\|brief]] |
| 148 | arterial-dissection-mri | `arterial-dissection-mri-v1.png` | 2 | 高 | ✓ | 看圖：彩色血管橫斷圖以暗紅／粉紅新月血腫表現演變與狹窄閉塞，非灰階 MRI | [[summary-graphics/briefs/arterial-dissection-mri\|brief]] |
| 149 | branchial-cleft-cyst | `remaining-bph-branchial-cleft-cyst-v1.png` | 2 | 高 |  | 頸側薄壁囊腫位於 SCM 前緣，另有 ICA/ECA 間 beak 小插圖，屬解剖位置示意 | [[summary-graphics/briefs/remaining-bph-branchial-cleft-cyst\|brief]] |
| 150 | breast-hamartoma | `remaining-bph-breast-hamartoma-v1.png` | 2 | 高 | ✓ | 看圖：彩色乳房剖面解剖插畫，界清包膜內黃色脂肪與藍綠腺體混合，非乳攝樣 | [[summary-graphics/briefs/remaining-bph-breast-hamartoma\|brief]] |
| 151 | breast-implant-rupture-imaging | `remaining-bph-breast-implant-rupture-v1.png` | 2 | 高 |  | 兩個抽象植入物剖面比較纖維囊內塌陷外殼與矽膠逸出囊外，有色彩圖例，屬機轉示意 | [[summary-graphics/briefs/remaining-bph-breast-implant-rupture\|brief]] |
| 152 | buerger-disease | `remaining-transfer-buerger-disease-v1.png` | 2 | 高 |  | 垂直血管節段閉塞與旁側螺旋側支連接通暢段，血管形態本身承載資訊 | [[summary-graphics/briefs/remaining-transfer-buerger-disease\|brief]] |
| 153 | cavitary-lung-nodule | `remaining-chcv-cavitary-lung-lesions-v1.png` | 2 | 高 | ✓ | 同空洞性肺病灶圖（已看）：彩色肺臟插畫比較分布與壁形 | [[summary-graphics/briefs/remaining-chcv-cavitary-lung-lesions\|brief]] |
| 154 | cerebral-microbleeds | `cerebral-microbleeds-v1.png` | 2 | 高 | ✓ | 看圖：三張米色軸位腦線稿以暗紅點標 CAA、高血壓、DAI 微出血分布位置；⚠ 高血壓與 DAI 面板在基底核／側腦室層面同時畫出小腦與腦幹，切面層級混雜 | [[summary-graphics/briefs/cerebral-microbleeds\|brief]] |
| 155 | congenital-syphilis-skeletal | `remaining-bph-congenital-syphilis-skeletal-v1.png` | 2 | 高 |  | 同先天性梅毒骨骼圖：雙側近端脛骨內側幹骺端缺口位置示意 | [[summary-graphics/briefs/remaining-bph-congenital-syphilis-skeletal\|brief]] |
| 156 | ddh-hip-lines | `msk-ddh-hip-lines-v2.png` | 2 | 高 | ✓ | 骨盆正位骨骼線稿上畫 H、P 線、股骨頭位置與 Shenton arc，解剖關係承載資訊 | [[summary-graphics/briefs/msk-ddh-hip-lines\|brief]] |
| 157 | dural-av-fistula | `dural-avf-v1.png` | 2 | 高 | ✓ | 橫竇－乙狀竇與動脈分流、皮質靜脈逆流箭頭的解剖示意，右側為文字卡 | [[summary-graphics/briefs/remaining-nma-dural-av-fistula\|brief]] |
| 158 | eac-exostoses | `eac-exostoses-v1.png` | 2 | 高 |  | prompt 要求兩個外耳道解剖圖比較寬基底多發與有蒂單發骨增生，解剖承載資訊 | [[summary-graphics/briefs/eac-exostoses\|brief]] |
| 159 | forearm-fracture-dislocation-eponyms | `msk-forearm-fracture-dislocation-eponyms-v1.png` | 2 | 高 |  | 三欄尺橈骨示意標出 Monteggia、Galeazzi、Essex-Lopresti 骨折與脫位位置 | [[summary-graphics/briefs/msk-forearm-fracture-dislocation-eponyms\|brief]] |
| 160 | hepatic-encephalopathy-manganese-deposition | `hepatic-encephalopathy-manganese-deposition-v2.png` | 2 | 高 | ✓ | 彩色軸位腦解剖示意標出蒼白球、黑質、齒狀核位置，比較兩者分布；⚠ Gadolinium 欄「小腦・軸向示意」外觀似大腦半球（有大腦溝迴與半球間裂），齒狀核位置不可信 | [[summary-graphics/briefs/hepatic-encephalopathy-manganese-deposition\|brief]] |
| 161 | mucormycosis | `mucormycosis-v2.png` | 2 | 高 | ✓ | 看圖：宿主人形、血管侵犯剖面、鼻→眶→腦器官圖與強化／不強化鼻甲彩色形狀，屬機轉示意。 | [[summary-graphics/briefs/mucormycosis\|brief]] |
| 162 | necrotizing-enterocolitis | `abd-necrotizing-enterocolitis-v2.png` | 2 | 高 |  | 三格極簡圖：腸壁截面內黑圓、肝內門脈分支含氣、腸管外游離氣，以內外分隔表示氣體定位。 | [[summary-graphics/briefs/abd-necrotizing-enterocolitis\|brief]] |
| 163 | neonatal-chest-disease | `remaining-bph-neonatal-lung-disease-v1.png` | 2 | 高 | ✓ | 與新生兒肺病共用圖；看圖為三組彩色肺卡通，以細點、紋理、斑片表示 RDS／TTN／MAS 分布。；⚠ TTN 欄的「葉間裂積液」畫成兩側肋膈角弧形亮線，位置像肋膜積液而非水平／斜裂。 | [[summary-graphics/briefs/remaining-bph-neonatal-lung-disease\|brief]] |
| 164 | neonatal-lung-disease | `remaining-bph-neonatal-lung-disease-v1.png` | 2 | 高 | ✓ | 看圖：三組彩色肺卡通（RDS 細顆粒低容積、TTN 間質紋理、MAS 過度充氣斑片），非擬真胸片。；⚠ TTN 欄的「葉間裂積液」畫成兩側肋膈角弧形亮線，位置像肋膜積液而非水平／斜裂。 | [[summary-graphics/briefs/remaining-bph-neonatal-lung-disease\|brief]] |
| 165 | odontoid-fracture | `msk-odontoid-fracture-v1.png` | 2 | 高 |  | 三欄正面極簡 C2 椎體與齒突，紅色骨折線分別在尖端、基部與穿入椎體，屬解剖示意。 | [[summary-graphics/briefs/msk-odontoid-fracture\|brief]] |
| 166 | osgood-schlatter-disease | `msk-osgood-schlatter-disease-v1.png` | 2 | 高 |  | 單一側面膝局部：髕骨、髕腱連到脛骨粗隆，僅遠端髕腱與粗隆紅色病灶，屬解剖示意。 | [[summary-graphics/briefs/msk-osgood-schlatter-disease\|brief]] |
| 167 | osteochondroma | `msk-osteochondroma-v3.png` | 2 | 高 |  | 長骨局部剖面帶柄骨性突起，皮質與髓腔與母骨連續，頂端藍色軟骨帽，屬構造示意。 | [[summary-graphics/briefs/msk-osteochondroma\|brief]] |
| 168 | osteosarcoma | `msk-osteosarcoma-v2.png` | 2 | 高 |  | 長骨簡圖標 Metaphysis，髓內病灶穿出骨外，另有 sunburst、Codman 局部剖面與 skip 病灶。 | [[summary-graphics/briefs/msk-osteosarcoma\|brief]] |
| 169 | paget-disease-nipple | `remaining-bph-paget-disease-nipple-v1.png` | 2 | 高 |  | 乳頭與乳管剖面示意，乳頭表皮紅色腫瘤細胞與下方乳管 DCIS 區，屬解剖構造示意。 | [[summary-graphics/briefs/remaining-bph-paget-disease-nipple\|brief]] |
| 170 | papillary-fibroelastoma | `remaining-transfer-papillary-fibroelastoma-v1.png` | 2 | 高 |  | 放大瓣葉上短蒂支撐海葵狀乳突簇，標附著、蒂與分支，屬構造示意。 | [[summary-graphics/briefs/remaining-transfer-papillary-fibroelastoma\|brief]] |
| 171 | paraduodenal-hernia | `abd-paraduodenal-hernia-v2.png` | 2 | 高 |  | 局部囊袋包裹數個腸管、窄疝口與外側紅藍血管，屬疝囊構造示意。 | [[summary-graphics/briefs/abd-paraduodenal-hernia\|brief]] |
| 172 | peritoneal-inclusion-cyst | `abd-peritoneal-inclusion-cyst-v1.png` | 2 | 高 |  | 局部淡藍不規則液區與纖細分隔包圍正常卵巢，卵巢不被穿透，屬構造示意。 | [[summary-graphics/briefs/abd-peritoneal-inclusion-cyst\|brief]] |
| 173 | pleural-metastases | `remaining-rootch-pleural-metastases-v1.png` | 2 | 高 |  | 冠狀單側胸腔示意：肺外胸膜面橘色結節與下方胸膜腔積液新月，屬解剖分布示意。 | [[summary-graphics/briefs/remaining-rootch-pleural-metastases\|brief]] |
| 174 | pulmonary-alveolar-microlithiasis | `remaining-chcv-pulmonary-alveolar-microlithiasis-v1.png` | 2 | 高 |  | 雙肺正面示意以微小深藍點表示中下肺較密鈣化微石，另放大肺泡同心圓微石，扁平示意。 | [[summary-graphics/briefs/remaining-chcv-pulmonary-alveolar-microlithiasis\|brief]] |
| 175 | pulmonary-hamartoma | `remaining-chcv-pulmonary-hamartoma-v1.png` | 2 | 高 |  | 周邊界清分葉肺結節，放大剖面含黃色脂肪島與爆米花狀鈣化，明說非擬真 CT。 | [[summary-graphics/briefs/remaining-chcv-pulmonary-hamartoma\|brief]] |
| 176 | pulmonary-kaposi-sarcoma | `remaining-rootch-pulmonary-kaposi-sarcoma-v1.png` | 2 | 高 |  | 向量雙肺：自兩側肺門沿支氣管血管束放射的紫色火焰狀病灶與基底積液，屬分布示意。 | [[summary-graphics/briefs/remaining-rootch-pulmonary-kaposi-sarcoma\|brief]] |
| 177 | pulmonary-sarcoidosis | `remaining-chcv-pulmonary-sarcoidosis-v1.png` | 2 | 高 |  | 正面雙肺與氣管示意，標雙側肺門與右氣管旁淋巴結及上中肺沿支氣管血管束結節。 | [[summary-graphics/briefs/remaining-chcv-pulmonary-sarcoidosis\|brief]] |
| 178 | pulmonary-tuberculosis-imaging | `remaining-chcv-pulmonary-tb-v1.png` | 2 | 高 | ✓ | 扁平肺部 icon 標示實變、上肺空洞、胸水與 tree-in-bud 位置，插圖承載分布資訊。 | [[summary-graphics/briefs/remaining-chcv-pulmonary-tb\|brief]] |
| 179 | pulmonary-vein-anatomy | `remaining-transfer-pulmonary-vein-anatomy-v2.png` | 2 | 高 |  | 左心房圓形加肺靜脈分支示意，比較典型、左共同幹、右副肺靜脈開口拓撲，屬解剖關係。 | [[summary-graphics/briefs/remaining-transfer-pulmonary-vein-anatomy\|brief]] |
| 180 | renal-aml-tuberous-sclerosis | `abd-renal-angiomyolipoma-v1.png` | 2 | 高 | ✓ | 剖面腎臟示 AML 脂肪、血管、平滑肌組成，右側 TSC 雙腎多發結節，屬解剖組成與分布示意。 | [[summary-graphics/briefs/remaining-nma-renal-aml-tuberous-sclerosis\|brief]] |
| 181 | renal-infarction | `abd-renal-infarction-v2.png` | 2 | 高 |  | 冠狀腎臟剖面楔形不強化區、底朝包膜尖朝腎竇及皮質環，屬解剖機轉示意。 | [[summary-graphics/briefs/abd-renal-infarction\|brief]] |
| 182 | renal-tuberculosis | `remaining-nma-renal-tuberculosis-v1.png` | 2 | 高 |  | 三格簡單腎臟線稿示乳突壞死、集尿系統狹窄與晚期鈣化，屬解剖受累示意。 | [[summary-graphics/briefs/remaining-nma-renal-tuberculosis\|brief]] |
| 183 | retrocaval-ureter | `abd-retrocaval-ureter-v3.png` | 2 | 高 |  | 斜位右腎與輸尿管繞到藍色 IVC 後方（虛線段）再出現的示意，屬解剖走行關係。 | [[summary-graphics/briefs/abd-retrocaval-ureter\|brief]] |
| 184 | ring-sling-syndrome | `remaining-bph-ring-sling-syndrome-v1.png` | 2 | 高 |  | 軸位關係示意：氣管、LPA、食道上下排列，呈現肺動脈吊帶走行於氣管食道之間。 | [[summary-graphics/briefs/remaining-bph-ring-sling-syndrome\|brief]] |
| 185 | sacroiliitis-spondyloarthropathy | `msk-sacroiliitis-spondyloarthropathy-v1.png` | 2 | 高 |  | 正面薦骨與兩側髂骨，SI 關節旁骨髓以珊瑚色標示，屬解剖受累分布示意。 | [[summary-graphics/briefs/msk-sacroiliitis-spondyloarthropathy\|brief]] |
| 186 | sarcoidosis-msk | `msk-sarcoidosis-msk-v1.png` | 2 | 高 |  | 放大手指三節指骨內花邊狀透亮病灶與軟組織腫脹輪廓，屬骨病灶型態示意。 | [[summary-graphics/briefs/msk-sarcoidosis-msk\|brief]] |
| 187 | scaphoid-fracture | `msk-scaphoid-fracture-v2.png` | 2 | 高 |  | 放大舟狀骨標近端、遠端、腰部骨折與逆行血流箭頭，屬解剖與血供示意。 | [[summary-graphics/briefs/msk-scaphoid-fracture\|brief]] |
| 188 | scrotal-trauma-imaging | `remaining-nma-scrotal-trauma-imaging-v1.png` | 2 | 高 |  | 兩欄橢圓睪丸剖面示白膜中斷與輪廓不規則，對比實質內線狀裂隙，屬病灶型態示意。 | [[summary-graphics/briefs/remaining-nma-scrotal-trauma-imaging\|brief]] |
| 189 | scurvy-skeletal | `msk-scurvy-skeletal-v2.png` | 2 | 高 |  | 遠端股骨示意標 Frankel 線、Trümmerfeld 帶與 Wimberger 環位置，屬解剖徵象線稿。 | [[summary-graphics/briefs/msk-scurvy-skeletal\|brief]] |
| 190 | small-bowel-obstruction-ct | `abd-small-bowel-obstruction-ct-v2.png` | 2 | 高 |  | 三張卡：結石上游擴張下游塌陷腸道、膽管內氣泡、腸腔內結石，屬 Rigler triad 機轉示意。 | [[summary-graphics/briefs/abd-small-bowel-obstruction-ct\|brief]] |
| 191 | spontaneous-skull-base-cephalocele | `spontaneous-skull-base-cephalocele-v1.png` | 2 | 高 | ✓ | 腦組織經硬腦膜與骨壁缺損疝入蝶竇外側隱窩的剖面示意，左側為文字 icon 卡。 | [[summary-graphics/briefs/spontaneous-skull-base-cephalocele\|brief]] |
| 192 | svc-syndrome | `remaining-transfer-svc-syndrome-v1.png` | 2 | 高 |  | 藍靜脈受外部腫塊壓迫、導管旁血栓阻塞及側支繞道回流示意，屬機轉示意。 | [[summary-graphics/briefs/remaining-transfer-svc-syndrome\|brief]] |
| 193 | tb-spondylitis | `msk-tb-spondylitis-v1.png` | 2 | 高 |  | 兩組矢狀椎體，TB 前方大而平滑膿瘍對比化膿性早期椎間盤破壞，屬型態示意。 | [[summary-graphics/briefs/msk-tb-spondylitis\|brief]] |
| 194 | tuberous-sclerosis | `tuberous-sclerosis-v3.png` | 2 | 高 | ✓ | 四格腦室與皮質示意示 SEN、皮質結節、放射狀移行線與 SEGA，彩色插圖承載位置資訊。；⚠ Cortical tubers 面板把皮質結節畫成凸出於腦表面外的藍色透鏡狀團塊，看起來像腦外病灶，而非皮質內病變。 | [[summary-graphics/briefs/tuberous-sclerosis\|brief]] |
| 195 | tuberous-sclerosis-renal | `abd-renal-angiomyolipoma-v1.png` | 2 | 高 | ✓ | 剖面腎臟示 AML 脂肪、血管、平滑肌組成，右側 TSC 雙腎多發結節，屬解剖組成與分布示意。 | [[summary-graphics/briefs/abd-renal-aml\|brief]] |
| 196 | urogenital-tuberculosis | `abd-urogenital-tuberculosis-v1.png` | 2 | 高 |  | 孤立腎、輸尿管、膀胱示意乳頭破壞、多處狹窄、putty kidney 與 thimble bladder。 | [[summary-graphics/briefs/abd-urogenital-tuberculosis\|brief]] |
| 197 | wandering-spleen | `abd-wandering-spleen-v1.png` | 2 | 高 |  | 正面軀幹輪廓示空的左上脾窩與異位至下腹的脾臟、血管蒂扭轉，屬解剖位置示意。 | [[summary-graphics/briefs/abd-wandering-spleen\|brief]] |
| 198 | atypical-teratoid-rhabdoid-tumor | `atypical-teratoid-rhabdoid-tumor-v1.png` | 1 | 低 |  | 神經模板 prompt 僅列族群、病理、幕上下位置與 CSF 播散，推測為腦解剖位置示意 | [[summary-graphics/briefs/atypical-teratoid-rhabdoid-tumor\|brief]] |
| 199 | breast-sarcoidosis | `remaining-bph-breast-sarcoidosis-v1.png` | 1 | 低 |  | prompt 僅見胸部 icon 帶淋巴結與警語，推測含乳房腫塊與淋巴結位置示意，資訊不足 | [[summary-graphics/briefs/remaining-bph-breast-sarcoidosis\|brief]] |
| 200 | brown-tumor | `msk-brown-tumor-v1.png` | 1 | 低 |  | prompt 只列禁止事項無構圖描述，推測為溶骨病灶與骨膜下吸收骨骼示意，資訊不足 | [[summary-graphics/briefs/msk-brown-tumor\|brief]] |
| 201 | crmo | `msk-crmo-v1.png` | 1 | 低 |  | prompt 無構圖描述，僅文字與限制；推測為骨骼位置（幹骺端、鎖骨內側、脊椎）示意 | [[summary-graphics/briefs/msk-crmo\|brief]] |
| 202 | spinal-cord-astrocytoma | `spinal-cord-astrocytoma-v1.png` | 1 | 低 |  | 構圖僅寫每項事實一格，推測含脊髓腫瘤偏心膨大與 hemosiderin cap 示意，未看圖資訊不足。 | [[summary-graphics/briefs/msk-spinal-cord-astrocytoma\|brief]] |
| 203 | takayasu-arteritis | `takayasu-arteritis-v1.png` | 1 | 低 |  | 構圖空白，依標題與文字推測為主動脈及分支狹窄、動脈瘤示意，未看圖。 | [[summary-graphics/briefs/takayasu-arteritis\|brief]] |
| 204 | vertebrobasilar-dolichoectasia | `vertebrobasilar-dolichoectasia-v1.png` | 1 | 低 |  | 構圖空白，依文字推測為擴張迂曲椎基底動脈與腦幹壓迫示意，未看圖。 | [[summary-graphics/briefs/vertebrobasilar-dolichoectasia\|brief]] |
| 205 | acro-osteolysis | `msk-acro-osteolysis-v1.png` | 1 | 中 |  | 四卡放大指骨線稿比較末端吸收、鈣化、DIP 侵蝕與骨膜下吸收；若畫成 X 光樣需改 C | [[summary-graphics/briefs/msk-acro-osteolysis\|brief]] |
| 206 | acute-aortic-syndrome | `remaining-chcv-acute-aortic-syndrome-v1.png` | 1 | 中 |  | 三型主動脈示意：內膜瓣、壁內暗紅新月血腫、潰瘍外凸，以彩色構造表現機轉而非 CT 灰階 | [[summary-graphics/briefs/remaining-chcv-acute-aortic-syndrome\|brief]] |
| 207 | acute-papillary-muscle-rupture | `remaining-transfer-acute-papillary-muscle-rupture-v2.png` | 1 | 中 |  | 因果流程卡為主，但含簡化 LV/LA 圖示斷裂乳突肌與逆流箭頭，插圖承載機轉 | [[summary-graphics/briefs/remaining-transfer-acute-papillary-muscle-rupture\|brief]] |
| 208 | adenoma-malignum | `abd-adenoma-malignum-v1.png` | 1 | 中 |  | 小子宮 icon 加子宮頸深部多囊間質示意，插圖承載病灶位置（子宮體下方、頸管周圍） | [[summary-graphics/briefs/abd-adenoma-malignum\|brief]] |
| 209 | adpkd-complications | `abd-adpkd-complications-v1.png` | 1 | 中 |  | 兩欄囊性腎 icon 比較出血暗紅囊與厚壁發炎暈，明言不畫假 MRI，插圖承載病變形態 | [[summary-graphics/briefs/abd-adpkd-complications\|brief]] |
| 210 | adult-intussusception | `abd-adult-intussusception-v1.png` | 1 | 中 |  | 套疊腸管與橫斷同心環示意 bowel-within-bowel 及 lead point，屬機轉線稿 | [[summary-graphics/briefs/abd-adult-intussusception\|brief]] |
| 211 | ameloblastoma | `remaining-bph-ameloblastoma-v1.png` | 1 | 中 |  | 側面下顎骨線稿畫後段多房 soap bubble 病灶與皮質膨脹；若生成成 X 光樣需改 C | [[summary-graphics/briefs/remaining-bph-ameloblastoma\|brief]] |
| 212 | aneurysmal-bone-cyst | `msk-aneurysmal-bone-cyst-v1.png` | 1 | 中 |  | 長骨位置圖標幹骺端、偏心膨脹囊與彩色切面液液層示意，插圖承載位置與形態 | [[summary-graphics/briefs/msk-aneurysmal-bone-cyst\|brief]] |
| 213 | angiography-standing-wave | `remaining-other-angiography-standing-wave-v1.png` | 1 | 中 |  | 兩條血管剪影比較規則對稱波紋與消失、另畫 FMD 串珠，血管壁形態本身承載資訊 | [[summary-graphics/briefs/remaining-other-angiography-standing-wave\|brief]] |
| 214 | anterior-mediastinum-masses | `remaining-chcv-anterior-mediastinal-masses-v1.png` | 1 | 中 |  | 同 #35 圖檔，四欄腫塊成分與甲狀腺連續性示意；prompt 另提軸位胸腔定位圖 | [[summary-graphics/briefs/remaining-chcv-anterior-mediastinal-masses\|brief]] |
| 215 | aortic-aneurysm-rupture | `remaining-transfer-aortic-aneurysm-rupture-v1.png` | 1 | 中 |  | 彩色主動脈橫斷示意畫周圍血腫雲、外滲 jet、壁內新月與增大輪廓，屬徵象機轉示意 | [[summary-graphics/briefs/remaining-transfer-aortic-aneurysm-rupture\|brief]] |
| 216 | aortic-nipple | `remaining-root2-aortic-nipple-v1.png` | 1 | 中 |  | 局部主動脈結輪廓小凸示意加靜脈 icon 與 肋間靜脈→頭臂靜脈 小流程，部分插圖承載解剖 | [[summary-graphics/briefs/remaining-root2-aortic-nipple\|brief]] |
| 217 | ascites-malignant-imaging | `abd-ascites-malignant-imaging-v1.png` | 1 | 中 |  | 腹膜增厚、網膜囊水滴與固定腸圈示意可辨，部分插圖承載徵象；不畫全軀幹 | [[summary-graphics/briefs/abd-ascites-malignant-imaging\|brief]] |
| 218 | bilateral-enlarged-kidneys-ddx | `abd-bilateral-enlarged-kidneys-ddx-v1.png` | 1 | 中 |  | 三欄腎臟 icon 比較多囊、浸潤低強化斑塊與兒童周邊皮質結節，形態分布靠插圖 | [[summary-graphics/briefs/abd-bilateral-enlarged-kidneys-ddx\|brief]] |
| 219 | biliary-tree-ultrasound | `remaining-other-biliary-tree-ultrasound-v1.png` | 1 | 中 |  | 兩條平行縱管，綠框暗腔膽管與藍色血流門靜脈分支，彩色區分構造的關係示意 | [[summary-graphics/briefs/remaining-other-biliary-tree-ultrasound\|brief]] |
| 220 | bowel-rotational-abnormalities | `abd-bowel-rotational-abnormalities-v1.png` | 1 | 中 |  | 十二指腸路徑 icon、SMA/SMV 紅藍圓與螺旋 whirlpool 符號，部分插圖承載解剖關係 | [[summary-graphics/briefs/abd-bowel-rotational-abnormalities\|brief]] |
| 221 | breast-dcis | `remaining-bph-breast-dcis-v1.png` | 1 | 中 |  | 兩張簡化乳房側面輪廓以點簇表現節段／線狀非腫塊強化分布，屬彩色分布示意 | [[summary-graphics/briefs/remaining-bph-breast-dcis\|brief]] |
| 222 | breast-fibromatosis | `remaining-bph-breast-fibromatosis-v1.png` | 1 | 中 |  | 矢狀乳房示意深部星芒腫塊貼胸壁筋膜，另有乳攝／US 平面病灶輪廓卡；若卡片成灰階需改 C | [[summary-graphics/briefs/remaining-bph-breast-fibromatosis\|brief]] |
| 223 | breast-mastitis-abscess | `remaining-bph-breast-mastitis-abscess-v1.png` | 1 | 中 |  | 乳房組織剖面比較瀰漫水腫充血與厚壁膿腔周邊血流符號，屬病生理示意 | [[summary-graphics/briefs/remaining-bph-breast-mastitis-abscess\|brief]] |
| 224 | calcified-liver-metastases | `abd-calcified-liver-metastases-v1.png` | 1 | 中 |  | 肝臟 icon 內軟組織結節帶白色鈣化點、結腸與 CT icon、治療前後結節示意 | [[summary-graphics/briefs/abd-calcified-liver-metastases\|brief]] |
| 225 | calcified-pulmonary-metastases | `remaining-root2-pulmonary-calcification-v1.png` | 1 | 中 |  | 中央肺臟帶結節與四張插圖卡，明言非模擬 CT；底部兩框區分轉移與代謝性鈣化 | [[summary-graphics/briefs/remaining-root2-pulmonary-calcification\|brief]] |
| 226 | candida-esophagitis | `abd-candida-esophagitis-v1.png` | 1 | 中 |  | 縱向食道管示意散在隆起斑塊到融合粗糙黏膜，表現雙重對比形態但為管狀線稿 | [[summary-graphics/briefs/abd-candida-esophagitis\|brief]] |
| 227 | cardiac-thrombus | `remaining-transfer-cardiac-thrombus-v1.png` | 1 | 中 |  | LV 輪廓心尖貼壁血栓與圓形／新月形血栓 icon；CMR 暗色新月小圖若成灰階則需改 C | [[summary-graphics/briefs/remaining-transfer-cardiac-thrombus\|brief]] |
| 228 | cavernous-sinus-schwannoma | `remaining-nma-cavernous-sinus-schwannoma-v1.png` | 1 | 中 |  | 中央連續啞鈴形腫瘤沿神經走行示意加三張文字卡，腫瘤形態承載資訊 | [[summary-graphics/briefs/remaining-nma-cavernous-sinus-schwannoma\|brief]] |
| 229 | cbct-vs-mdct | `remaining-other-cbct-vs-mdct-v1.png` | 1 | 中 |  | 左錐狀束到平板偵測器、右窄束到弧形多排偵測器的幾何示意，屬物理機轉圖 | [[summary-graphics/briefs/remaining-other-cbct-vs-mdct\|brief]] |
| 230 | cerebral-proliferative-angiopathy | `cerebral-proliferative-angiopathy-v1.png` | 1 | 中 |  | 神經模板，CPA 與 AVM 比較血管叢夾雜腦實質與 compact nidus，無序列事實，推測血管示意 | [[summary-graphics/briefs/cerebral-proliferative-angiopathy\|brief]] |
| 231 | chest-wall-malignancy | `msk-chest-wall-malignancy-v1.png` | 1 | 中 |  | 前胸肋骨肋軟骨交界腫塊、肋骨切面皮質中斷等局部示意；rings-and-arcs 卡若成 X 光樣需改 C | [[summary-graphics/briefs/msk-chest-wall-malignancy\|brief]] |
| 232 | chordoma | `msk-chordoma-v1.png` | 1 | 中 |  | 中軸骨骼輪廓三位置點與薦骨中線溶骨示意；T2 訊號卡若成灰階 MRI 樣需改 C | [[summary-graphics/briefs/msk-chordoma\|brief]] |
| 233 | congenital-adrenal-hyperplasia | `abd-congenital-adrenal-hyperplasia-v1.png` | 1 | 中 |  | 獨立增大腎上腺插畫呈腦回狀皺褶並保留中央髓質，插圖承載形態資訊 | [[summary-graphics/briefs/abd-congenital-adrenal-hyperplasia\|brief]] |
| 234 | cor-triatriatum | `remaining-transfer-cor-triatriatum-v1.png` | 1 | 中 |  | 非解剖位置的兩腔流向圖，以帶孔膜分隔近端肺靜脈腔與遠端腔，膜構造承載機轉 | [[summary-graphics/briefs/remaining-transfer-cor-triatriatum\|brief]] |
| 235 | corona-mortis | `remaining-other-corona-mortis-v1.png` | 1 | 中 |  | 抽象連接圖：閉孔與外髂／腹壁下血管節點經恥骨上枝後方的橋接，屬解剖關係示意 | [[summary-graphics/briefs/remaining-other-corona-mortis\|brief]] |
| 236 | cppd-chondrocalcinosis | `msk-cppd-chondrocalcinosis-v2.png` | 1 | 中 |  | 軟骨藍條內礦物點線、半月板與 TFCC 示意，插圖承載鈣化位置 | [[summary-graphics/briefs/msk-cppd-chondrocalcinosis\|brief]] |
| 237 | craniopharyngioma | `remaining-nma-craniopharyngioma-v1.png` | 1 | 中 |  | 兩個象徵性腫瘤剖面比較囊實混合帶白色鈣化與實質紫色腫塊，形態示意 | [[summary-graphics/briefs/remaining-nma-craniopharyngioma\|brief]] |
| 238 | crps | `msk-crps-v2.png` | 1 | 中 | ✓ | 看圖：彩色膝關節骨插畫以斑駁骨小梁表骨質減少、藍色表水腫，另有設備 icon | [[summary-graphics/briefs/msk-crps\|brief]] |
| 239 | cytotoxic-lesions-corpus-callosum | `remaining-nma-cytotoxic-lesions-corpus-callosum-v1.png` | 1 | 中 |  | prompt 為胼胝體解剖標示（body、splenium，已刪錯誤 isthmus 標線），插圖承載位置資訊 | [[summary-graphics/briefs/remaining-nma-cytotoxic-lesions-corpus-callosum\|brief]] |
| 240 | desmoid-tumor | `abd-desmoid-tumor-v1.png` | 1 | 中 | ✓ | 四卡為腫瘤大體示意：侵犯、膠原暗帶、強化梯度與病理拼圖；band sign 以大體暗帶表現，非模態影像 | [[summary-graphics/briefs/abd-desmoid-tumor\|brief]] |
| 241 | desmoplastic-small-round-cell-tumor | `remaining-bph-desmoplastic-small-round-cell-tumor-v1.png` | 1 | 中 |  | prompt 為前腹解剖輪廓上腹膜表面多發結節與骨盆腫塊，明令不畫 CT，屬分布示意 | [[summary-graphics/briefs/remaining-bph-desmoplastic-small-round-cell-tumor\|brief]] |
| 242 | diastematomyelia | `remaining-bph-diastematomyelia-v1.png` | 1 | 中 |  | 兩個軸向圓形示意比較單一或兩個硬膜囊與中隔性質，屬構造關係線稿，非訊號外觀 | [[summary-graphics/briefs/remaining-bph-diastematomyelia\|brief]] |
| 243 | discoid-meniscus | `msk-discoid-meniscus-v1.png` | 1 | 中 |  | 俯視正常新月形與盤狀半月板形態對比，形態本身承載資訊；bow-tie 為概念圖非 MRI | [[summary-graphics/briefs/msk-discoid-meniscus\|brief]] |
| 244 | egpa-churg-strauss | `remaining-rootch-egpa-churg-strauss-v1.png` | 1 | 中 |  | 兩個肺輪廓比較初次與追蹤影像的周邊實變位置變化，屬分布示意，非切面影像 | [[summary-graphics/briefs/remaining-rootch-egpa-churg-strauss\|brief]] |
| 245 | empyema-necessitans | `remaining-chcv-empyema-necessitans-v1.png` | 1 | 中 |  | 剖面層次示意（肺、胸膜腔、肋骨胸壁、皮下）與膿液穿出路徑，解剖線稿承載資訊 | [[summary-graphics/briefs/remaining-chcv-empyema-necessitans\|brief]] |
| 246 | epiphyseal-bone-tumors | `msk-epiphyseal-bone-tumors-v1.png` | 1 | 中 |  | 三個骨端示意比較病灶大小、偏心位置與硬化緣，形態位置承載鑑別資訊 | [[summary-graphics/briefs/msk-epiphyseal-bone-tumors\|brief]] |
| 247 | esophageal-stricture-etiology | `abd-esophageal-stricture-etiology-v1.png` | 1 | 中 |  | 三欄粉紅管狀示意比較短段漸細、長段狹窄與多發同心環，形態承載資訊 | [[summary-graphics/briefs/abd-esophageal-stricture-etiology\|brief]] |
| 248 | extrapulmonary-lesion-signs | `remaining-root2-extrapulmonary-lesion-signs-v1.png` | 1 | 中 |  | 胸壁與肺兩欄示意比較肺外寬基漸細與肺內銳角病灶，構造關係承載資訊 | [[summary-graphics/briefs/remaining-root2-extrapulmonary-lesion-signs\|brief]] |
| 249 | extratesticular-scrotal-mass-ddx | `abd-extratesticular-scrotal-mass-ddx-v1.png` | 1 | 中 |  | 三卡黃色脂肪概念插圖：經管連續、分離包膜、異質腫塊，屬形態示意 | [[summary-graphics/briefs/abd-extratesticular-scrotal-mass-ddx\|brief]] |
| 250 | facet-joint-osteoarthritis | `msk-facet-joint-osteoarthritis-v1.png` | 1 | 中 |  | 通用滑膜關節放大示意間隙變窄與骨贅，非脊椎切面；形態承載部分資訊 | [[summary-graphics/briefs/msk-facet-joint-osteoarthritis\|brief]] |
| 251 | facial-fracture-complications | `facial-fracture-complications-v1.png` | 1 | 中 |  | 上眶裂與眶尖解剖示意及腦神經標示，prompt 要求解剖精準箭頭，插圖承載資訊 | [[summary-graphics/briefs/facial-fracture-complications\|brief]] |
| 252 | facial-nerve-schwannoma | `facial-nerve-schwannoma-v1.png` | 1 | 中 |  | 顏面神經各段（膝狀神經節、迷路、鼓室、乳突段）路徑示意，承載位置資訊 | [[summary-graphics/briefs/facial-nerve-schwannoma\|brief]] |
| 253 | fibromuscular-dysplasia | `abd-fibromuscular-dysplasia-v1.png` | 1 | 中 |  | 單一動脈交替狹窄膨大的串珠狀示意加器官 icon，形態承載資訊 | [[summary-graphics/briefs/abd-fibromuscular-dysplasia\|brief]] |
| 254 | fibrosing-mediastinitis | `remaining-rootch-fibrosing-mediastinitis-v1.png` | 1 | 中 |  | 縱膈血管與氣道被纖維組織包覆狹窄的示意，構造關係承載資訊 | [[summary-graphics/briefs/remaining-rootch-fibrosing-mediastinitis\|brief]] |
| 255 | fitz-hugh-curtis-syndrome | `abd-fitz-hugh-curtis-syndrome-v1.png` | 1 | 中 |  | 肝臟包膜線狀橙色強化示意加骨盆 icon，解剖位置承載資訊 | [[summary-graphics/briefs/abd-fitz-hugh-curtis-syndrome\|brief]] |
| 256 | gallbladder-adenomyomatosis | `abd-gallbladder-adenomyomatosis-v2.png` | 1 | 中 | ✓ | 膽囊壁剖面與放大示意壁內小囊、高回音灶與 comet-tail 光芒，彩色解剖風格非灰階 | [[summary-graphics/briefs/abd-gallbladder-adenomyomatosis\|brief]] |
| 257 | gastric-adenocarcinoma | `abd-gastric-adenocarcinoma-v1.png` | 1 | 中 |  | 四卡胃輪廓示意局部增厚、息肉狀腫塊、潰瘍與僵硬窄胃，形態承載資訊 | [[summary-graphics/briefs/abd-gastric-adenocarcinoma\|brief]] |
| 258 | gastric-target-lesions | `abd-gastric-target-lesions-v1.png` | 1 | 中 |  | 黏膜丘狀隆起中央潰瘍與俯視牛眼圖示，徵象線稿承載資訊 | [[summary-graphics/briefs/abd-gastric-target-lesions\|brief]] |
| 259 | gestational-trophoblastic-disease | `abd-gestational-trophoblastic-disease-v1.png` | 1 | 中 |  | 兩欄子宮腔示意葡萄狀小囊與增厚胎盤，形態示意；雖提及 T2 但以構造為主 | [[summary-graphics/briefs/abd-gestational-trophoblastic-disease\|brief]] |
| 260 | giant-gastric-folds | `abd-giant-gastric-folds-v2.png` | 1 | 中 |  | 三欄胃橫切示意比較僵硬窄腔、厚壁大腔與巨大皺襞，形態承載資訊 | [[summary-graphics/briefs/abd-giant-gastric-folds\|brief]] |
| 261 | hand-wrist-soft-tissue-masses | `msk-hand-wrist-soft-tissue-masses-v1.png` | 1 | 中 |  | 四欄組織剖面示意 ganglion、TGCT、表皮囊腫、脂肪瘤的位置與成分 | [[summary-graphics/briefs/msk-hand-wrist-soft-tissue-masses\|brief]] |
| 262 | hemimegalencephaly | `hemimegalencephaly-v1.png` | 1 | 中 |  | 解剖示意單側半球增大、皮質增厚與同側腦室擴大，構造關係承載資訊 | [[summary-graphics/briefs/hemimegalencephaly\|brief]] |
| 263 | hemorrhagic-mass-vs-hematoma | `msk-hemorrhagic-mass-vs-hematoma-v1.png` | 1 | 中 |  | 橢圓積液示意液液平面與壁上橙色強化結節，形態示意為主 | [[summary-graphics/briefs/msk-hemorrhagic-mass-vs-hematoma\|brief]] |
| 264 | henoch-schonlein-purpura | `abd-henoch-schonlein-purpura-v1.png` | 1 | 中 |  | 小腸節段增厚水腫壁與橫切面示意加臨床 icon，形態承載資訊 | [[summary-graphics/briefs/abd-henoch-schonlein-purpura\|brief]] |
| 265 | hepatic-hydatid-cyst | `abd-hepatic-hydatid-cyst-v1.png` | 1 | 中 |  | 三個囊腫剖面示意 CE2 子囊、CE3a 內膜剝離、CE3b 基質，形態承載資訊 | [[summary-graphics/briefs/abd-hepatic-hydatid-cyst\|brief]] |
| 266 | hepatic-neoplasm-pediatric | `abd-hepatic-neoplasm-pediatric-v1.png` | 1 | 中 |  | 兩欄肝臟示意比較幼兒實質腫塊含鈣化與青少年 HCC，配年齡 icon | [[summary-graphics/briefs/abd-hepatic-neoplasm-pediatric\|brief]] |
| 267 | hepatic-schistosomiasis | `abd-hepatic-schistosomiasis-v1.png` | 1 | 中 |  | 門脈分支外圍纖維套袖與肝表面鈣化間隔示意，構造承載資訊 | [[summary-graphics/briefs/abd-hepatic-schistosomiasis\|brief]] |
| 268 | hht-liver | `remaining-nma-hht-liver-v1.png` | 1 | 中 |  | 象徵性肝臟與血管面板加肝動脈→門／肝靜脈分流流程，部分可改流程圖 | [[summary-graphics/briefs/remaining-nma-hht-liver\|brief]] |
| 269 | hip-labral-tear | `msk-hip-labral-tear-v1.png` | 1 | 中 |  | 髖臼唇三角剖面示意撕裂通至關節面與旁囊腫，構造為主；撕裂以亮線表示 | [[summary-graphics/briefs/msk-hip-labral-tear\|brief]] |
| 270 | hydronephrosis-mimics | `abd-hydronephrosis-mimics-v1.png` | 1 | 中 |  | 腎輪廓內相通分枝集尿系統 vs 分離囊腫示意，構造關係承載資訊 | [[summary-graphics/briefs/abd-hydronephrosis-mimics\|brief]] |
| 271 | hypertrophic-osteoarthropathy | `msk-hypertrophic-osteoarthropathy-v1.png` | 1 | 中 |  | 側面杵狀指、長骨骨膜增生、關節積液與胸腔 icon 示意 | [[summary-graphics/briefs/msk-hypertrophic-osteoarthropathy\|brief]] |
| 272 | hypothalamic-hamartoma | `hypothalamic-hamartoma-v2.png` | 1 | 中 |  | 下視丘解剖示意標出灰結節、乳頭體與漏斗間錯構瘤（無柄／有柄） | [[summary-graphics/briefs/hypothalamic-hamartoma\|brief]] |
| 273 | infectious-myositis | `msk-infectious-myositis-v1.png` | 1 | 中 |  | 紅色肌纖維、水腫與肌內膿瘍強化緣彩色示意，形態承載資訊 | [[summary-graphics/briefs/msk-infectious-myositis\|brief]] |
| 274 | innominate-artery-compression | `remaining-chcv-vascular-rings-slings-v1.png` | 1 | 中 |  | 前視與矢狀示意頭臂動脈跨越氣管前方造成前壁壓迫，構造關係承載資訊 | [[summary-graphics/briefs/remaining-chcv-vascular-rings-slings\|brief]] |
| 275 | kienbock-disease | `msk-kienbock-disease-v1.png` | 1 | 中 |  | 獨立月狀骨形狀從正常、硬化到塌陷碎裂的 icon 序列，形態演變承載資訊 | [[summary-graphics/briefs/msk-kienbock-disease\|brief]] |
| 276 | leukemia-skeletal-manifestations | `msk-leukemia-skeletal-manifestations-v1.png` | 1 | 中 |  | 骨小樑稀疏與幹骺端透亮帶位置示意；MRI 骨髓 T1 低卡可能以訊號表示 | [[summary-graphics/briefs/msk-leukemia-skeletal-manifestations\|brief]] |
| 277 | lipomyelomeningocele | `lipomyelomeningocele-v2.png` | 1 | 中 |  | 脊椎管內外 placode–lipoma 交界位置比較，構造關係承載資訊 | [[summary-graphics/briefs/lipomyelomeningocele\|brief]] |
| 278 | lymphangitic-carcinomatosis | `remaining-rootch-lymphangitic-carcinomatosis-v1.png` | 1 | 中 |  | 次級肺小葉多邊形增厚間隔與串珠結節示意，徵象線稿承載資訊 | [[summary-graphics/briefs/remaining-rootch-lymphangitic-carcinomatosis\|brief]] |
| 279 | meconium-peritonitis | `remaining-bph-meconium-peritonitis-v1.png` | 1 | 中 |  | 三格依序畫胎兒腸穿孔、胎便外漏與腹膜鈣化，屬病生理機轉示意；第三格鈣化可能偏影像樣。 | [[summary-graphics/briefs/remaining-bph-meconium-peritonitis\|brief]] |
| 280 | meniscal-tear-mri-signs | `msk-meniscal-tear-mri-signs-v1.png` | 1 | 中 |  | 左為俯視 C 形半月板、內側縱條移入髁間窩，右為大型 PCL 與碎片示意，屬解剖線稿非 MRI。 | [[summary-graphics/briefs/msk-meniscal-tear-mri-signs\|brief]] |
| 281 | metachromatic-leukodystrophy | `metachromatic-leukodystrophy-v1.png` | 1 | 中 | ✓ | 看圖：主圖為軸位腦部插畫，以藍白條紋畫白質虎斑紋並標 U-fiber 保留，屬彩色示意非灰階 MRI。 | [[summary-graphics/briefs/metachromatic-leukodystrophy\|brief]] |
| 282 | moyamoya-disease | `moyamoya-disease-v2.png` | 1 | 中 | ✓ | 看圖：冠狀血管解剖與數個軸位腦線稿，標 FLAIR／T1／SWI 但以線稿與箭頭表示，未畫灰階訊號。 | [[summary-graphics/briefs/moyamoya-disease\|brief]] |
| 283 | mucopolysaccharidosis-imaging | `mucopolysaccharidosis-imaging-v1.png` | 1 | 中 |  | 四格局部示意：頭圍增大輪廓、白質篩孔狀 PVS、頸椎管硬膜增厚壓迫脊髓、椎體前緣鳥嘴，屬解剖線稿。 | [[summary-graphics/briefs/mucopolysaccharidosis-imaging\|brief]] |
| 284 | musculoskeletal-amyloidosis | `msk-musculoskeletal-amyloidosis-v1.png` | 1 | 中 |  | 簡單關節示意加周圍小結節與表面侵蝕，T1/T2 以深灰色票表示而非假 MRI，色票界於 B/C 之間。 | [[summary-graphics/briefs/msk-musculoskeletal-amyloidosis\|brief]] |
| 285 | myocardial-infarction-imaging | `remaining-transfer-myocardial-infarction-imaging-v1.png` | 1 | 中 |  | 以心肌圓環示意急性水腫段、慢性變薄瘢痕段與心內膜下金色 LGE 帶，屬抽象心肌分布示意。 | [[summary-graphics/briefs/remaining-transfer-myocardial-infarction-imaging\|brief]] |
| 286 | neuropsychiatric-sle | `npsle-imaging-v1.png` | 1 | 中 | ✓ | 與 NPSLE 共用圖；看圖為三個灰色側面腦 icon，以楔形、亮點、斑塊塗色表示病灶分布。 | [[summary-graphics/briefs/remaining-nma-neuropsychiatric-sle\|brief]] |
| 287 | nf1-dystrophic-scoliosis | `msk-nf1-dystrophic-scoliosis-v2.png` | 1 | 中 |  | 五卡簡單骨形態小示意：短段側彎、楔形旋轉、椎體後緣 scalloping、肋骨變細，形態承載資訊。 | [[summary-graphics/briefs/msk-nf1-dystrophic-scoliosis\|brief]] |
| 288 | nonossifying-fibroma | `msk-nonossifying-fibroma-v1.png` | 1 | 中 |  | 長骨幹骺端輪廓畫偏心分葉透亮區與細硬化邊，明說淡色解剖示意非 X 光，但透亮描述近影像。 | [[summary-graphics/briefs/msk-nonossifying-fibroma\|brief]] |
| 289 | npsle-imaging | `npsle-imaging-v1.png` | 1 | 中 | ✓ | 看圖：三個灰色側面腦 icon 分別塗楔形梗塞、單一亮點、多發斑塊，器官 icon 塗色表示病灶。 | [[summary-graphics/briefs/npsle-imaging\|brief]] |
| 290 | ogilvie-syndrome | `abd-ogilvie-syndrome-v1.png` | 1 | 中 |  | 僅有標題文字；依 QA 圖為近端結腸擴張、遠端較細的結腸示意，屬解剖分布線稿。 | [[summary-graphics/briefs/abd-ogilvie-syndrome\|brief]] |
| 291 | orbital-subperiosteal-abscess | `remaining-bph-orbital-subperiosteal-abscess-v1.png` | 1 | 中 |  | 明示非 CT 的分層圖：篩竇、眶內側骨壁、骨膜、眶內容物，標骨膜下積液與外推箭頭。 | [[summary-graphics/briefs/remaining-bph-orbital-subperiosteal-abscess\|brief]] |
| 292 | organizing-pneumonia | `remaining-chcv-organizing-pneumonia-v1.png` | 1 | 中 |  | 平面肺形周邊斑塊、同心環 reversed halo（中央淡、外環深）與前後移行性肺形，屬分布示意。 | [[summary-graphics/briefs/remaining-chcv-organizing-pneumonia\|brief]] |
| 293 | ovarian-granulosa-cell-tumor | `abd-ovarian-granulosa-cell-tumor-v1.png` | 1 | 中 |  | 四格局部小圖：多房囊實腫塊、囊內紅色出血、多囊剖面、子宮內膜增厚，屬形態示意。 | [[summary-graphics/briefs/abd-ovarian-granulosa-cell-tumor\|brief]] |
| 294 | ovarian-mucinous-cystadenoma | `remaining-nma-ovarian-mucinous-cystadenoma-v1.png` | 1 | 中 |  | 大型象徵性多房囊腫，各房以不同半透明色表示訊號差異（stained glass），屬構造示意。 | [[summary-graphics/briefs/remaining-nma-ovarian-mucinous-cystadenoma\|brief]] |
| 295 | patellar-dislocation | `msk-patellar-dislocation-v2.png` | 1 | 中 |  | 五卡：分開的髕骨與外側股骨髁小剖面標骨挫傷位置，另有韌帶斷裂、游離片、液滴符號。 | [[summary-graphics/briefs/msk-patellar-dislocation\|brief]] |
| 296 | pericardial-calcification | `remaining-transfer-pericardial-calcification-v1.png` | 1 | 中 |  | 簡化心臟外圍斷續曲線狀鈣化示意，加「心包鈣化≠縮窄」大字等式與兩張文字卡。 | [[summary-graphics/briefs/remaining-transfer-pericardial-calcification\|brief]] |
| 297 | pericardial-germ-cell-tumor | `remaining-transfer-pericardial-germ-cell-tumor-v1.png` | 1 | 中 |  | 單一分葉腫塊含藍色囊、黃脂與白鈣化，旁畫小心臟示意心包位置，屬構造示意。 | [[summary-graphics/briefs/remaining-transfer-pericardial-germ-cell-tumor\|brief]] |
| 298 | peripheral-nerve-sheath-tumor-mri-signs | `abd-peripheral-nerve-sheath-tumor-mri-signs-v1.png` | 1 | 中 |  | 四獨立符號：神經連腫塊、深中心淡外環 target、內含小環、外緣脂肪邊，明說非 MRI，形態示意。 | [[summary-graphics/briefs/abd-peripheral-nerve-sheath-tumor-mri-signs\|brief]] |
| 299 | plantar-fibroma | `msk-plantar-fibroma-v1.png` | 1 | 中 |  | 小型足底輪廓，腱膜寬扁帶上一兩個梭形結節，訊號以文字與色塊表達，屬解剖示意。 | [[summary-graphics/briefs/msk-plantar-fibroma\|brief]] |
| 300 | popliteal-artery-entrapment | `msk-popliteal-artery-entrapment-v2.png` | 1 | 中 |  | 僅標題文字；依 QA v2 已去擬真掃描改為圖示，畫靜息與誘發姿勢血管差異與血栓動脈瘤。 | [[summary-graphics/briefs/msk-popliteal-artery-entrapment\|brief]] |
| 301 | portal-vein-thrombosis-cirrhosis | `abd-portal-vein-thrombosis-cirrhosis-v1.png` | 1 | 中 |  | 兩欄門靜脈縱切剖面：暗色不強化血栓 vs 強化腫瘤延伸連到肝腫塊，強化描述近 CT 外觀。 | [[summary-graphics/briefs/abd-portal-vein-thrombosis-cirrhosis\|brief]] |
| 302 | posterior-mediastinum-nerves | `remaining-chcv-posterior-mediastinum-nerves-v1.png` | 1 | 中 |  | 兩欄抽象側向關係圖，以肺根為參考標膈神經在前、迷走神經在後，屬相對解剖位置示意。 | [[summary-graphics/briefs/remaining-chcv-posterior-mediastinum-nerves\|brief]] |
| 303 | pulmonary-bulla-cyst-definitions | `remaining-chcv-pulmonary-bulla-cyst-definitions-v1.png` | 1 | 中 |  | 四欄平面形態圖（黑色氣腔、白底），比較 bulla、cyst、cavity、pneumatocele 壁厚與背景。 | [[summary-graphics/briefs/remaining-chcv-pulmonary-bulla-cyst-definitions\|brief]] |
| 304 | pulmonary-embolism-acute-vs-chronic | `remaining-chcv-pulmonary-embolism-acute-vs-chronic-v1.png` | 1 | 中 |  | 兩欄血管橫／縱切面：中央暗色血栓 vs 貼壁血栓與 web，色彩代表組織，近 CTA 外觀。 | [[summary-graphics/briefs/remaining-chcv-pulmonary-embolism-acute-vs-chronic\|brief]] |
| 305 | pulmonary-ossification | `remaining-root2-pulmonary-calcification-v1.png` | 1 | 中 |  | 與肺鈣化共用圖：三卡含鈣化轉移結節、轉移性鈣化與骨化示意，屬形態機轉示意。 | [[summary-graphics/briefs/remaining-root2-pulmonary-calcification\|brief]] |
| 306 | pulmonary-tb-imaging | `remaining-chcv-pulmonary-tb-v1.png` | 1 | 中 |  | 左卡純幾何三符號（實變、壞死淋巴結、胸水），右卡上肺空洞環與分枝末端小點示 tree-in-bud。 | [[summary-graphics/briefs/remaining-chcv-pulmonary-tb\|brief]] |
| 307 | sacral-chordoma | `msk-chordoma-v1.png` | 1 | 中 |  | 四張示意卡含中軸骨骼位置點與薦骨中線侵蝕，MRI 訊號卡可能以示意呈現，未看圖。 | [[summary-graphics/briefs/msk-chordoma\|brief]] |
| 308 | scrotal-emergencies | `remaining-nma-scrotal-emergencies-v1.png` | 1 | 中 |  | 三欄扁平 icon：扭轉精索、發炎副睪、筋膜層氣體點，icon 帶機轉資訊但較簡化。 | [[summary-graphics/briefs/remaining-nma-scrotal-emergencies\|brief]] |
| 309 | secondary-pulmonary-lobule | `remaining-chcv-secondary-pulmonary-lobule-v1.png` | 1 | 中 |  | 讀回備註示次級肺小葉結構與三種微結節分布型態，屬解剖分布示意，未看圖。 | [[summary-graphics/briefs/remaining-chcv-secondary-pulmonary-lobule\|brief]] |
| 310 | sinus-venosus-atrial-septal-defect | `remaining-transfer-sinus-venosus-atrial-septal-defect-v1.png` | 1 | 中 |  | SVC 藍管接右心房橢圓、交界標缺損及右上肺靜脈引流節點，拓撲示意介於 A 與 B 之間。 | [[summary-graphics/briefs/remaining-transfer-sinus-venosus-atrial-septal-defect\|brief]] |
| 311 | sjogren-syndrome-salivary-gland | `remaining-bph-sjogren-syndrome-salivary-gland-v1.png` | 1 | 中 |  | 臉部側面標腮腺加兩個腺體放大示意，含散在暗淡小灶，可能帶回音外觀但描述為示意。 | [[summary-graphics/briefs/remaining-bph-sjogren-syndrome-salivary-gland\|brief]] |
| 312 | spondylodiscitis | `msk-spondylodiscitis-v1.png` | 1 | 中 |  | 兩欄矢狀椎體椎間盤示意，感染終板破壞與椎旁積液對比 Modic 1，可能帶訊號示意。 | [[summary-graphics/briefs/msk-spondylodiscitis\|brief]] |
| 313 | struma-ovarii | `abd-struma-ovarii-v2.png` | 1 | 中 |  | 多房卵巢腫塊剖面以不同色調示各囊腔訊號，暗囊標 T2 低訊號，屬示意但帶訊號概念。 | [[summary-graphics/briefs/abd-struma-ovarii\|brief]] |
| 314 | subependymoma | `remaining-nma-subependymoma-v1.png` | 1 | 中 | ✓ | 冠狀與矢狀腦室示意標第四腦室與側腦室位置，T1/T2 灰圓僅為抽象色票，非切面。 | [[summary-graphics/briefs/remaining-nma-subependymoma\|brief]] |
| 315 | synovial-sarcoma | `msk-synovial-sarcoma-v1.png` | 1 | 中 |  | 關節旁小結節對比較大分葉腫塊，以三種色塊示 triple signal 概念，介於示意與訊號外觀。 | [[summary-graphics/briefs/msk-synovial-sarcoma\|brief]] |
| 316 | tuberculous-osteomyelitis | `msk-tuberculous-osteomyelitis-v1.png` | 1 | 中 |  | 長骨非特異溶骨病灶與鄰近軟組織積液，加骨、MRI、比較、檢體 icon 卡，主圖帶部分資訊。 | [[summary-graphics/briefs/msk-tuberculous-osteomyelitis\|brief]] |
| 317 | ureteral-endometriosis | `abd-ureteral-endometriosis-v2.png` | 1 | 中 |  | 輸尿管狹窄與上游擴張示意，以深藍色票示 T2 低訊號、紅點示出血，帶訊號概念。 | [[summary-graphics/briefs/abd-ureteral-endometriosis\|brief]] |
| 318 | vascular-rings-slings | `remaining-chcv-vascular-rings-slings-v1.png` | 1 | 中 |  | 構圖空白，依文字推測為血管環、肺動脈吊帶、無名動脈與氣管食道關係示意，未看圖。 | [[summary-graphics/briefs/remaining-chcv-vascular-rings-slings\|brief]] |
| 319 | ventricular-septal-defect | `remaining-root3-vsd-types-v1.png` | 1 | 中 |  | 四卡抽象中隔補片圖示膜周、肌部等缺損邊界關係，非完整心臟，介於 A 與 B。 | [[summary-graphics/briefs/remaining-root3-vsd-types\|brief]] |
| 320 | ac-joint-injury | `msk-ac-joint-injury-v2.png` | 1 | 高 |  | 四卡以局部肩帶線稿呈現 AC 水平間隙與 CC 垂直距離、韌帶附著，插圖承載解剖關係 | [[summary-graphics/briefs/msk-ac-joint-injury\|brief]] |
| 321 | accessory-breast-tissue | `remaining-bph-accessory-breast-tissue-v1.png` | 1 | 高 |  | 軀幹線稿畫雙側 milk line 與腋窩孤立腺體，插圖承載解剖分布位置資訊 | [[summary-graphics/briefs/remaining-bph-accessory-breast-tissue\|brief]] |
| 322 | accessory-cardiac-bronchus | `remaining-chcv-tracheal-bronchus-v1.png` | 1 | 高 |  | 前視支氣管樹平面線稿，畫出隆突上方與中間支氣管內側異常分支起源，解剖示意 | [[summary-graphics/briefs/remaining-chcv-tracheal-bronchus\|brief]] |
| 323 | acute-interstitial-pneumonia | `remaining-chcv-acute-interstitial-pneumonia-v1.png` | 1 | 高 | ✓ | 看圖：兩張彩色肺臟插畫表現雙側 GGO 下方依賴區實變與牽引性支氣管擴張分布 | [[summary-graphics/briefs/remaining-chcv-acute-interstitial-pneumonia\|brief]] |
| 324 | annuloaortic-ectasia | `remaining-transfer-annuloaortic-ectasia-v1.png` | 1 | 高 |  | 兩個縱向主動脈根部示意比較正常 STJ 腰部與擴張失去腰部，輪廓形態承載資訊 | [[summary-graphics/briefs/remaining-transfer-annuloaortic-ectasia\|brief]] |
| 325 | aortic-dissection | `remaining-chcv-aortic-dissection-v1.png` | 1 | 高 |  | 兩張縱向主動脈弓示意比較升主動脈是否有剝離瓣，Stanford 分型靠插圖位置表達 | [[summary-graphics/briefs/remaining-chcv-aortic-dissection\|brief]] |
| 326 | avascular-necrosis-knee | `msk-avascular-necrosis-knee-v1.png` | 1 | 高 | ✓ | 看圖：彩色膝關節骨骼解剖插畫畫蛇行壞死邊界、中央脂肪與雙線徵，非灰階 MRI | [[summary-graphics/briefs/msk-avascular-necrosis-knee\|brief]] |
| 327 | avulsion-fracture-attachments | `msk-avulsion-fracture-attachments-v2.png` | 1 | 高 |  | 三張側面半骨盆特寫標 ASIS、AIIS、坐骨粗隆附著點，屬解剖定位示意 | [[summary-graphics/briefs/msk-avulsion-fracture-attachments\|brief]] |
| 328 | axillary-lymph-node-levels | `remaining-bph-axillary-lymph-node-levels-v1.png` | 1 | 高 |  | 以胸小肌為界的抽象軸位關係圖分出 Level I–III 帶狀區，插圖承載解剖界標關係 | [[summary-graphics/briefs/remaining-bph-axillary-lymph-node-levels\|brief]] |
| 329 | axillary-web-syndrome | `remaining-bph-axillary-web-syndrome-v1.png` | 1 | 高 |  | 上肢外展軀幹線稿畫腋下延伸至上臂內側的淺層索狀帶，插圖承載位置資訊 | [[summary-graphics/briefs/remaining-bph-axillary-web-syndrome\|brief]] |
| 330 | boerhaave-syndrome | `remaining-chcv-boerhaave-syndrome-v1.png` | 1 | 高 | ✓ | 看圖：彩色食道胃交界解剖插畫，破口在橫膈上、周圍氣液外漏，屬解剖機轉示意 | [[summary-graphics/briefs/remaining-chcv-boerhaave-syndrome\|brief]] |
| 331 | bowed-legs-children-ddx | `msk-bowed-legs-children-ddx-v3.png` | 1 | 高 |  | 三欄下肢骨骼線稿比較生理性對稱彎曲、Blount 內側 beaking 與佝僂病幹骺端變化 | [[summary-graphics/briefs/msk-bowed-legs-children-ddx\|brief]] |
| 332 | breast-bpe | `remaining-bph-breast-bpe-v1.png` | 1 | 高 | ✓ | 看圖：四張彩色乳房剖面解剖插畫，相同腺體量僅改藍綠強化程度，非灰階 MRI | [[summary-graphics/briefs/remaining-bph-breast-bpe\|brief]] |
| 333 | bronchial-atresia | `remaining-chcv-bronchial-atresia-v1.png` | 1 | 高 |  | 明言非 CT：近端盲端支氣管、遠端分支黏液栓與周圍過度充氣稀疏血管示意 | [[summary-graphics/briefs/remaining-chcv-bronchial-atresia\|brief]] |
| 334 | bronchiolitis-imaging | `remaining-chcv-bronchiolitis-imaging-v1.png` | 1 | 高 | ✓ | 同細支氣管炎圖（已看）：支氣管樹與藍色 mosaic 多邊形彩色示意 | [[summary-graphics/briefs/remaining-chcv-bronchiolitis-imaging\|brief]] |
| 335 | buford-complex | `msk-buford-complex-v1.png` | 1 | 高 |  | 單張 en-face 肩盂圖標上前方位，前上盂唇缺如並畫粗索狀 MGHL，屬解剖示意 | [[summary-graphics/briefs/msk-buford-complex\|brief]] |
| 336 | calcific-tendinitis | `msk-calcific-tendinitis-v2.png` | 1 | 高 |  | 肱骨頭／棘上肌附著局部圖畫肌腱內沉積與緻密對模糊鈣化，設備 icon 對照 | [[summary-graphics/briefs/msk-calcific-tendinitis\|brief]] |
| 337 | carpal-arcs-lunate-dislocation | `msk-carpal-arcs-lunate-dislocation-v2.png` | 1 | 高 |  | 三張側位排列線稿（橈骨、月狀骨、頭狀骨）比較正常、perilunate 與 lunate 脫位 | [[summary-graphics/briefs/msk-carpal-arcs-lunate-dislocation\|brief]] |
| 338 | cavitary-lung-lesions | `remaining-chcv-cavitary-lung-lesions-v1.png` | 1 | 高 | ✓ | 看圖：四欄淺藍肺臟插畫與放大圓顯示空洞分布、壁形與衛星結節，風格化非擬真 CT | [[summary-graphics/briefs/remaining-chcv-cavitary-lung-lesions\|brief]] |
| 339 | cavitating-lung-nodule | `remaining-chcv-cavitary-lung-lesions-v1.png` | 1 | 高 | ✓ | 同空洞性肺病灶圖（已看）：彩色肺臟插畫比較分布與壁形 | [[summary-graphics/briefs/remaining-chcv-cavitary-lung-lesions\|brief]] |
| 340 | ccam | `remaining-bph-ccam-v1.png` | 1 | 高 |  | 兩張肺輪廓局部病灶比較大囊與微囊，並附放大小圖，囊腔大小形態靠插圖表達 | [[summary-graphics/briefs/remaining-bph-ccam\|brief]] |
| 341 | cerebral-pseudoaneurysm | `remaining-nma-cerebral-pseudoaneurysm-v1.png` | 1 | 高 |  | 平面血管剖面局部壁缺損通向不規則囊，非完整壁包覆，插圖承載假性動脈瘤機轉 | [[summary-graphics/briefs/remaining-nma-cerebral-pseudoaneurysm\|brief]] |
| 342 | charcot-arthropathy-foot | `msk-charcot-arthropathy-foot-v2.png` | 1 | 高 |  | 四張局部足骨示意：多關節中足、關節旁水腫上色、足弓塌陷碎裂與潰瘍竇道連骨 | [[summary-graphics/briefs/msk-charcot-arthropathy-foot\|brief]] |
| 343 | chronic-venous-insufficiency | `remaining-transfer-chronic-venous-insufficiency-v1.png` | 1 | 高 |  | 靜脈瓣膜閉合不全逆流箭頭與外壓阻塞機轉卡匯流至靜脈高壓，屬病生理示意 | [[summary-graphics/briefs/remaining-transfer-chronic-venous-insufficiency\|brief]] |
| 344 | cleidocranial-dysplasia | `msk-cleidocranial-dysplasia-v1.png` | 1 | 高 |  | 四張特寫：鎖骨發育不全、顱縫與 Wormian 骨、多生齒、骨盆骨化延遲，屬骨骼示意 | [[summary-graphics/briefs/msk-cleidocranial-dysplasia\|brief]] |
| 345 | closed-loop-obstruction | `remaining-nma-closed-loop-obstruction-v1.png` | 1 | 高 |  | C 形擴張小腸環兩端相鄰兩處轉折點與匯聚腸繫膜血管，插圖承載閉鎖環機轉 | [[summary-graphics/briefs/remaining-nma-closed-loop-obstruction\|brief]] |
| 346 | colloid-cyst | `remaining-nma-colloid-cyst-v1.png` | 1 | 高 |  | 矢狀腦室示意於第三腦室前上、Monro 孔旁畫小囊與 CSF 阻塞箭頭 | [[summary-graphics/briefs/remaining-nma-colloid-cyst\|brief]] |
| 347 | colorectal-cancer-obstruction | `abd-colorectal-cancer-obstruction-v1.png` | 1 | 高 |  | 短段結腸剖面環狀腫塊狹窄、上游擴張下游塌陷與沿腔箭頭，屬機轉示意 | [[summary-graphics/briefs/abd-colorectal-cancer-obstruction\|brief]] |
| 348 | column-of-bertin | `abd-column-of-bertin-v1.png` | 1 | 高 |  | 單一腎切面示意皮質柱伸入兩錐體間，其餘卡用等號 icon 不模擬掃描 | [[summary-graphics/briefs/abd-column-of-bertin\|brief]] |
| 349 | congenital-diaphragmatic-hernia | `remaining-bph-congenital-diaphragmatic-hernia-v1.png` | 1 | 高 |  | 兩張上視橫膈示意標前後左右，比較 Bochdalek 後外側與 Morgagni 前方缺損位置 | [[summary-graphics/briefs/remaining-bph-congenital-diaphragmatic-hernia\|brief]] |
| 350 | congenital-syphilis-imaging | `remaining-bph-congenital-syphilis-skeletal-v1.png` | 1 | 高 |  | 雙側近端脛骨正面示意，於生長板下內側畫溶骨缺口並以腓骨定向，屬解剖定位 | [[summary-graphics/briefs/remaining-bph-congenital-syphilis-skeletal\|brief]] |
| 351 | consolidation-vs-atelectasis | `remaining-chcv-consolidation-vs-atelectasis-v1.png` | 1 | 高 | ✓ | 看圖：藍灰肺葉線稿比較實變容積保留與塌陷縮小、葉裂牽引箭頭，屬機轉示意 | [[summary-graphics/briefs/remaining-chcv-consolidation-vs-atelectasis\|brief]] |
| 352 | coronary-allograft-vasculopathy | `remaining-transfer-coronary-allograft-vasculopathy-v1.png` | 1 | 高 |  | 兩卡比較長段同心內膜增厚與局部偏心斑塊，附圓形橫斷小圖，血管形態承載資訊 | [[summary-graphics/briefs/remaining-transfer-coronary-allograft-vasculopathy\|brief]] |
| 353 | corpus-callosum-dysgenesis | `corpus-callosum-dysgenesis-v1.png` | 1 | 高 | ✓ | 看圖：米色腦軸位線稿畫藍色腦室、Probst 束與矢狀面脂肪瘤，屬彩色解剖示意；⚠ 矢狀面板畫出完整弧形胼胝體，與 dysgenesis 主題不符（可能誤導） | [[summary-graphics/briefs/corpus-callosum-dysgenesis\|brief]] |
| 354 | cpam-congenital-pulmonary | `remaining-chcv-cpam-congenital-pulmonary-v1.png` | 1 | 高 | ✓ | 看圖：三張肺臟示意加放大圓比較大囊、小囊、微囊；超音波為風格化 icon | [[summary-graphics/briefs/remaining-chcv-cpam-congenital-pulmonary\|brief]] |
| 355 | cpfe-syndrome | `remaining-chcv-cpfe-syndrome-v1.png` | 1 | 高 | ✓ | 看圖：彩色肺臟插畫上肺氣腫空腔、下肺網狀蜂窩，表現分布的病理示意 | [[summary-graphics/briefs/remaining-chcv-cpfe-syndrome\|brief]] |
| 356 | cross-fused-renal-ectopia | `abd-cross-fused-renal-ectopia-v1.png` | 1 | 高 |  | 正面泌尿道示意：同側融合兩腎、一條輸尿管跨中線到對側膀胱角，插圖承載解剖 | [[summary-graphics/briefs/abd-cross-fused-renal-ectopia\|brief]] |
| 357 | dish | `msk-dish-v1.png` | 1 | 高 |  | 椎體側面線稿畫前側流動骨化橋接與保留椎間盤，解剖示意承載主要資訊 | [[summary-graphics/briefs/msk-dish\|brief]] |
| 358 | diverticulitis-vs-colon-cancer | `abd-diverticulitis-vs-colon-cancer-v1.png` | 1 | 高 |  | 兩欄結腸節段示意：發炎外凸憩室 vs 偏心腔內腫塊與淋巴結圈，形態承載資訊 | [[summary-graphics/briefs/abd-diverticulitis-vs-colon-cancer\|brief]] |
| 359 | dorsal-dermal-sinus | `remaining-bph-dorsal-dermal-sinus-v1.png` | 1 | 高 |  | 矢狀層次示意（皮膚、皮下、脊柱管）與向深部竇道，明令不畫 MRI，屬解剖線稿 | [[summary-graphics/briefs/remaining-bph-dorsal-dermal-sinus\|brief]] |
| 360 | duplex-collecting-system | `abd-duplex-collecting-system-v4.png` | 1 | 高 |  | 上下極兩條彩色引流路徑至膀胱，呈現 Weigert–Meyer 解剖關係，插圖承載資訊 | [[summary-graphics/briefs/abd-duplex-collecting-system\|brief]] |
| 361 | empty-sella | `empty-sella-v1.png` | 1 | 高 | ✓ | 蝶鞍冠狀解剖示意 CSF 充填、鞍膈、漏斗與壓扁垂體，解剖關係承載主要資訊；⚠ 冠狀示意中蝶鞍兩側畫成厚骨壁、未見海綿竇；鞍內 CSF 腔比例過大且似被漏斗分隔成雙腔 | [[summary-graphics/briefs/empty-sella\|brief]] |
| 362 | erosive-osteoarthritis | `msk-erosive-osteoarthritis-v2.png` | 1 | 高 |  | 放大指間關節示意中央骨面侵蝕與周邊骨贅（gull-wing 概念），形態承載資訊 | [[summary-graphics/briefs/msk-erosive-osteoarthritis\|brief]] |
| 363 | esophageal-atresia | `abd-esophageal-atresia-v1.png` | 1 | 高 |  | 上下食道盲端與上段捲曲鼻胃管示意，解剖關係承載核心資訊 | [[summary-graphics/briefs/abd-esophageal-atresia\|brief]] |
| 364 | esophageal-diverticula | `abd-esophageal-diverticula-v2.png` | 1 | 高 | ✓ | 四欄食道管腔線稿標出 Zenker、KJ、traction、epiphrenic 囊袋位置與方向 | [[summary-graphics/briefs/abd-esophageal-diverticula\|brief]] |
| 365 | esophageal-rings | `remaining-nma-esophageal-rings-v1.png` | 1 | 高 |  | 遠端食道與胃輪廓，A ring 與 B ring 以色帶標於不同高度，位置關係承載資訊 | [[summary-graphics/briefs/remaining-nma-esophageal-rings\|brief]] |
| 366 | evali-vaping-lung-injury | `remaining-chcv-evali-vaping-lung-injury-v1.png` | 1 | 高 | ✓ | 肺輪廓上以藍色斑塊表示雙側 GGO 與胸膜下保留，屬分布示意，右側為文字卡 | [[summary-graphics/briefs/remaining-chcv-evali-vaping-lung-injury\|brief]] |
| 367 | falciform-ligament-artery | `remaining-other-falciform-ligament-artery-v1.png` | 1 | 高 |  | 簡化矢狀示意肝動脈經鐮狀韌帶至前腹壁與臍，血管走行承載資訊 | [[summary-graphics/briefs/remaining-other-falciform-ligament-artery\|brief]] |
| 368 | femoroacetabular-impingement | `msk-femoroacetabular-impingement-v1.png` | 1 | 高 |  | 兩個髖關節剖面示意比較 Cam 頭頸交界凸起與 Pincer 過度覆蓋，形態承載資訊 | [[summary-graphics/briefs/msk-femoroacetabular-impingement\|brief]] |
| 369 | fibromatosis-colli | `remaining-bph-fibromatosis-colli-v1.png` | 1 | 高 |  | 胸鎖乳突肌縱向示意梭形腫大且肌纖維連續，解剖形態承載核心資訊 | [[summary-graphics/briefs/remaining-bph-fibromatosis-colli\|brief]] |
| 370 | forearm-fracture-dislocation | `msk-forearm-fracture-dislocation-eponyms-v1.png` | 1 | 高 |  | 三欄尺橈骨示意標出 Monteggia、Galeazzi、Essex-Lopresti 骨折與脫位位置 | [[summary-graphics/briefs/msk-forearm-fracture-dislocation-eponyms\|brief]] |
| 371 | gallbladder-ivc-anatomy | `remaining-other-gallbladder-ivc-anatomy-v1.png` | 1 | 高 |  | 上視肝臟示意膽囊窩至 IVC 的 Cantlie 平面與中肝靜脈，解剖關係承載資訊 | [[summary-graphics/briefs/remaining-other-gallbladder-ivc-anatomy\|brief]] |
| 372 | gastrocolic-fistula | `abd-gastrocolic-fistula-v1.png` | 1 | 高 |  | 胃大彎與橫結腸間廔管與對比劑通過示意，解剖連通關係承載資訊 | [[summary-graphics/briefs/abd-gastrocolic-fistula\|brief]] |
| 373 | glutaric-aciduria-type1 | `glutaric-aciduria-type1-v1.png` | 1 | 高 | ✓ | 彩色軸位與冠狀腦解剖示意標出外側裂、基底核與白質，非灰階影像 | [[summary-graphics/briefs/glutaric-aciduria-type1\|brief]] |
| 374 | hepatic-iron-overload-mri | `abd-hepatic-iron-overload-mri-v1.png` | 1 | 高 | ✓ | 肝、胰、脾、骨髓器官 icon 以深色表示受累分布，分布對比為核心資訊；⚠ 脾臟畫成腎形（有腎門、腎形輪廓與腎門血管），原發與續發兩欄皆同 | [[summary-graphics/briefs/abd-hemochromatosis-mri\|brief]] |
| 375 | hereditary-multiple-exostoses | `msk-hereditary-multiple-exostoses-v2.png` | 1 | 高 |  | 長骨幹骺端背離關節的外生骨贅、軟骨帽與髓腔連續示意 | [[summary-graphics/briefs/msk-hereditary-multiple-exostoses\|brief]] |
| 376 | hernia-incarceration-risk | `abd-groin-hernia-v1.png` | 1 | 高 | ✓ | 三欄以下腹壁血管、腹股溝韌帶、股靜脈為地標標示疝頸位置，內外側關係正確 | [[summary-graphics/briefs/abd-groin-hernia\|brief]] |
| 377 | herpes-simplex-encephalitis | `remaining-nma-herpes-simplex-encephalitis-v1.png` | 1 | 高 | ✓ | 冠狀與軸位腦 icon 塗色表示內側顳葉／島葉受累與基底核保留，中卡為 MRI 機器 icon | [[summary-graphics/briefs/remaining-nma-herpes-simplex-encephalitis\|brief]] |
| 378 | honeycombing-interstitial-lung-disease | `remaining-chcv-honeycombing-lung-v1.png` | 1 | 高 | ✓ | 胸膜下成群囊腔與牽引性支氣管擴張樹狀線稿，徵象示意承載資訊 | [[summary-graphics/briefs/remaining-chcv-honeycombing-lung\|brief]] |
| 379 | honeycombing-lung | `remaining-chcv-honeycombing-lung-v1.png` | 1 | 高 | ✓ | 胸膜下成群囊腔與牽引性支氣管擴張樹狀線稿，徵象示意承載資訊 | [[summary-graphics/briefs/remaining-chcv-honeycombing-lung\|brief]] |
| 380 | hypoxic-ischemic-encephalopathy | `hypoxic-ischemic-encephalopathy-v1.png` | 1 | 高 | ✓ | 矢狀腦解剖圖塗色分水嶺、深灰質與腦幹受累，白小腦徵以亮暗腦形 icon 表示 | [[summary-graphics/briefs/hypoxic-ischemic-encephalopathy\|brief]] |
| 381 | ild-distribution-patterns | `remaining-chcv-ild-distribution-patterns-v1.png` | 1 | 高 |  | 三個肺圖比較 UIP、NSIP、HP 分布與網狀圖案，分布承載資訊 | [[summary-graphics/briefs/remaining-chcv-ild-distribution-patterns\|brief]] |
| 382 | influenza-pneumonia-imaging | `remaining-chcv-covid19-chest-ct-v1.png` | 1 | 高 | ✓ | 兩個肺輪廓以斑片紋理表示 COVID 周邊 GGO 與流感斑片分布，屬分布示意 | [[summary-graphics/briefs/remaining-chcv-covid19-chest-ct\|brief]] |
| 383 | interlobular-septal-thickening | `remaining-chcv-interlobular-septal-thickening-v1.png` | 1 | 高 | ✓ | 三個網格線稿比較平滑、串珠、不規則小葉間隔增厚，徵象示意承載資訊 | [[summary-graphics/briefs/remaining-chcv-interlobular-septal-thickening\|brief]] |
| 384 | intracranial-lipoma | `remaining-nma-intracranial-lipoma-v1.png` | 1 | 高 | ✓ | 矢狀腦解剖圖標出胼胝體旁黃色脂肪瘤位置，右側為文字卡 | [[summary-graphics/briefs/remaining-nma-intracranial-lipoma\|brief]] |
| 385 | ivc-leiomyosarcoma | `abd-ivc-leiomyosarcoma-v1.png` | 1 | 高 |  | 藍色 IVC 管壁起源、內外生長腫塊與側枝示意，構造承載資訊 | [[summary-graphics/briefs/abd-ivc-leiomyosarcoma\|brief]] |
| 386 | klatskin-tumor | `abd-klatskin-tumor-v1.png` | 1 | 高 | ✓ | 四卡膽管匯流處狹窄、上游擴張、管周浸潤與 MRCP 樹狀線稿 | [[summary-graphics/briefs/abd-klatskin-tumor\|brief]] |
| 387 | left-ventricular-aneurysm-vs-pseudoaneurysm | `remaining-chcv-left-ventricular-aneurysm-vs-pseudoaneurysm-v1.png` | 1 | 高 |  | 真性寬頸心肌連續 vs 假性窄頸心肌中斷示意，構造關係承載資訊 | [[summary-graphics/briefs/remaining-chcv-left-ventricular-aneurysm-vs-pseudoaneurysm\|brief]] |
| 388 | lung-nodule-margins | `remaining-root2-lung-nodule-margins-v1.png` | 1 | 高 | ✓ | 平滑、分葉、毛刺三個立體結節形態示意加四個因素 icon，邊緣形態承載資訊 | [[summary-graphics/briefs/remaining-root2-lung-nodule-margins\|brief]] |
| 389 | lv-hypertrophy-ddx | `remaining-chcv-lv-hypertrophy-ddx-v1.png` | 1 | 高 | ✓ | 四個左心室短軸彩色環示意比較壁厚與 LGE 分布位置，屬分布示意 | [[summary-graphics/briefs/remaining-chcv-lv-hypertrophy-ddx\|brief]] |
| 390 | maisonneuve-fracture | `msk-maisonneuve-fracture-v1.png` | 1 | 高 |  | 全長脛腓骨正面線稿，近端腓骨骨折與遠端聯合損傷位置，解剖承載資訊 | [[summary-graphics/briefs/msk-maisonneuve-fracture\|brief]] |
| 391 | malrotation-volvulus | `abd-malrotation-volvulus-v2.png` | 1 | 高 | ✓ | 左為腸管 corkscrew 螺旋、右為 SMA 居中之腸繫膜血管 whirlpool，屬機轉示意線稿，看圖確認。 | [[summary-graphics/briefs/abd-malrotation-volvulus\|brief]] |
| 392 | meconium-ileus | `abd-meconium-ileus-v2.png` | 1 | 高 |  | 迴盲部局部示意：近端迴腸粗、末端胎便球、microcolon 與藍色對比劑逆流，明說非 X 光。 | [[summary-graphics/briefs/abd-meconium-ileus\|brief]] |
| 393 | medial-epicondyle-avulsion | `msk-medial-epicondyle-avulsion-v2.png` | 1 | 高 |  | 兩個簡化兒童肘部正面圖，標尺骨橈骨位置與內上髁碎片夾入關節，屬解剖示意線稿。 | [[summary-graphics/briefs/msk-medial-epicondyle-avulsion\|brief]] |
| 394 | mediastinal-mass-teratoma | `remaining-rootch-mediastinal-mass-teratoma-v1.png` | 1 | 高 |  | 單一縱膈腫塊向量剖面，以藍液、黃脂、白鈣、粉軟組織標示各成分，屬構造示意非擬真 CT。 | [[summary-graphics/briefs/remaining-rootch-mediastinal-mass-teratoma\|brief]] |
| 395 | medullary-sponge-kidney | `remaining-nma-medullary-sponge-kidney-v1.png` | 1 | 高 |  | 依 brief 為腎臟輪廓加放大集尿小管束的扁平示意，呈 paintbrush 對比充填，明說非掃描影像。 | [[summary-graphics/briefs/remaining-nma-medullary-sponge-kidney\|brief]] |
| 396 | melioidosis | `abd-melioidosis-v1.png` | 1 | 高 | ✓ | 看圖：肝脾器官圖示畫多發膿瘍與放大蜂窩狀多房膿瘍，US 格為彩色器官圖示，非擬真超音波。；⚠ 左一格標示為脾臟的紫色器官畫成腎形，有腎門凹與腎動靜脈樣血管進出，易誤認為腎臟。 | [[summary-graphics/briefs/abd-melioidosis\|brief]] |
| 397 | mesenteric-lymphoma-ultrasound | `abd-mesenteric-lymphoma-ultrasound-v1.png` | 1 | 高 |  | 極簡局部圖：上下兩團紫色融合淋巴結夾著黃色脂肪與平行紅藍血管，呈現 sandwich 構造關係。 | [[summary-graphics/briefs/abd-mesenteric-lymphoma-ultrasound\|brief]] |
| 398 | mesenteric-omental-cyst | `abd-mesenteric-omental-cyst-v1.png` | 1 | 高 |  | 中央不規則淡藍多房液區與細分隔，間隙有紅藍細管穿過，呈現病灶沿血管間隙延伸的構造。 | [[summary-graphics/briefs/abd-mesenteric-omental-cyst\|brief]] |
| 399 | methanol-toxicity | `methanol-toxicity-v1.png` | 1 | 高 | ✓ | 看圖：基底核軸位示意以紅色標雙側殼核，另配眼睛與冠狀腦 icon，屬彩色解剖線稿。 | [[summary-graphics/briefs/methanol-toxicity\|brief]] |
| 400 | mounier-kuhn-syndrome | `remaining-chcv-mounier-kuhn-syndrome-v1.png` | 1 | 高 |  | 兩個非寫實氣道樹對照，右側氣管與主支氣管擴大並有囊袋狀憩室外凸，屬構造示意。 | [[summary-graphics/briefs/remaining-chcv-mounier-kuhn-syndrome\|brief]] |
| 401 | multicystic-dysplastic-kidney | `remaining-bph-multicystic-dysplastic-kidney-v1.png` | 1 | 高 |  | 左右兩個冠狀腎臟示意，MCDK 不相通囊腔對比水腎相通腎盞，插圖承載構造差異。 | [[summary-graphics/briefs/remaining-bph-multicystic-dysplastic-kidney\|brief]] |
| 402 | multiple-myeloma-vs-bone-metastasis | `msk-multiple-myeloma-vs-bone-metastasis-v1.png` | 1 | 高 |  | 兩欄骨塊剖面：MM 多發穿鑿空洞與骨髓浸潤，轉移以溶骨／硬化／混合骨塊對照，屬病理形態示意。 | [[summary-graphics/briefs/msk-multiple-myeloma-vs-bone-metastasis\|brief]] |
| 403 | muscle-degloving-injury | `msk-muscle-degloving-injury-v1.png` | 1 | 高 |  | 極簡肌肉橫剖面：外橢圓肌層包內橢圓肌層，其間一圈液體，另畫縱向肌纖維回縮，屬構造示意。 | [[summary-graphics/briefs/msk-muscle-degloving-injury\|brief]] |
| 404 | mycotic-aneurysm | `remaining-transfer-mycotic-aneurysm-v1.png` | 1 | 高 |  | 單一主動脈不規則分葉囊狀外突，周圍發炎暈與壁外小氣泡，另有大小變化時間軸，屬形態示意。 | [[summary-graphics/briefs/remaining-transfer-mycotic-aneurysm\|brief]] |
| 405 | myositis-ossificans | `msk-myositis-ossificans-v1.png` | 1 | 高 |  | 中央大橢圓切面：外殼米白成熟骨化、中心粉紅未成熟組織，呈 zonal phenomenon 構造。 | [[summary-graphics/briefs/msk-myositis-ossificans\|brief]] |
| 406 | neonatal-chylothorax | `remaining-bph-neonatal-chylothorax-v1.png` | 1 | 高 |  | 簡化前視胸部示意：一側胸膜腔淡藍積液包繞受壓肺、對側正常，屬解剖分布示意。 | [[summary-graphics/briefs/remaining-bph-neonatal-chylothorax\|brief]] |
| 407 | neonatal-small-left-colon-syndrome | `remaining-bph-neonatal-small-left-colon-syndrome-v1.png` | 1 | 高 |  | 前視結腸示意並標病人左右：升結腸、橫結腸、脾曲與細小降結腸，屬解剖位置示意。 | [[summary-graphics/briefs/remaining-bph-neonatal-small-left-colon-syndrome\|brief]] |
| 408 | neuroblastoma-mediastinal | `remaining-bph-neuroblastoma-mediastinal-v1.png` | 1 | 高 |  | 軸位胸腔示意標前後、椎體與椎管，紫色旁脊椎腫塊含鈣化點並經椎孔延伸，屬解剖示意。 | [[summary-graphics/briefs/remaining-bph-neuroblastoma-mediastinal\|brief]] |
| 409 | neurofibromatosis-type-1 | `neurofibromatosis-type-1-v1.png` | 1 | 高 | ✓ | 看圖：眼球視神經梭形膨大、蝶骨構造、叢狀神經纖維瘤與雙側前庭神經瘤，屬彩色解剖插畫。 | [[summary-graphics/briefs/neurofibromatosis-type-1\|brief]] |
| 410 | normal-pressure-hydrocephalus | `normal-pressure-hydrocephalus-v2.png` | 1 | 高 | ✓ | 看圖：臨床 icon、冠狀腦示意畫擴大腦室與 Sylvian 裂、頂面腦溝擁擠及 DESH 文氏圖，屬彩色線稿。 | [[summary-graphics/briefs/normal-pressure-hydrocephalus\|brief]] |
| 411 | optic-nerve-meningioma | `optic-nerve-sheath-meningioma-v1.png` | 1 | 高 | ✓ | 與 ONSM 共用圖；看圖為詳細軸位眼眶解剖插畫，視神經鞘紅色雙軌，右側四張 icon 文字卡。 | [[summary-graphics/briefs/remaining-nma-optic-nerve-meningioma\|brief]] |
| 412 | optic-nerve-sheath-meningioma | `optic-nerve-sheath-meningioma-v1.png` | 1 | 高 | ✓ | 看圖：彩色軸位眼眶與篩竇解剖插畫，視神經鞘以紅線表 tram-track，右側四張文字卡。 | [[summary-graphics/briefs/optic-nerve-sheath-meningioma\|brief]] |
| 413 | orbital-cavernous-venous-malformation | `remaining-bph-orbital-cavernous-venous-malformation-v1.png` | 1 | 高 |  | 簡化軸位眼眶示意：眼球、視神經與肌錐，界清橢圓腫塊位於肌錐內、與視神經分離。 | [[summary-graphics/briefs/remaining-bph-orbital-cavernous-venous-malformation\|brief]] |
| 414 | osteochondral-lesion-talus | `msk-osteochondral-lesion-talus-v1.png` | 1 | 高 |  | 兩張通用骨軟骨剖面比較內側杯狀深缺損與外側淺薄片，另配放大鏡與碎片 icon。 | [[summary-graphics/briefs/msk-osteochondral-lesion-talus\|brief]] |
| 415 | osteopetrosis | `msk-osteopetrosis-v1.png` | 1 | 高 | ✓ | 看圖：全身骨骼、骨中骨、sandwich 椎體、Erlenmeyer 遠端股骨與骨折，為米白骨骼解剖插畫。 | [[summary-graphics/briefs/msk-osteopetrosis\|brief]] |
| 416 | parasitic-leiomyoma | `abd-parasitic-leiomyoma-v1.png` | 1 | 高 |  | 左側子宮輪廓、右側獨立漩渦狀肌瘤無蒂相連，血管自周圍組織供應，屬解剖關係示意。 | [[summary-graphics/briefs/abd-parasitic-leiomyoma\|brief]] |
| 417 | pectoralis-major-injury | `msk-pectoralis-major-injury-v2.png` | 1 | 高 |  | 簡單胸大肌扇形圖，胸骨在內、肱骨在外，撕裂符號、斷開纖維與血腫水滴，屬解剖示意。 | [[summary-graphics/briefs/msk-pectoralis-major-injury\|brief]] |
| 418 | pectus-excavatum | `remaining-transfer-pectus-excavatum-v1.png` | 1 | 高 |  | 軸位胸廓示意：前方凹陷胸骨、後方椎體，橫向 A 與縱向 B 量測箭頭，屬解剖量測示意。 | [[summary-graphics/briefs/remaining-transfer-pectus-excavatum\|brief]] |
| 419 | pediatric-athlete-upper-extremity-injury | `msk-pediatric-athlete-upper-extremity-injury-v1.png` | 1 | 高 |  | 近端肱骨、內上髁骨突、遠端橈骨生長板等獨立骨骼示意與腕伸展手勢，標示受累生長板。 | [[summary-graphics/briefs/msk-pediatric-athlete-upper-extremity-injury\|brief]] |
| 420 | pediatric-lateral-condyle-fracture | `remaining-bph-pediatric-supracondylar-fracture-v1.png` | 1 | 高 |  | 與髁上骨折共用圖：兒童肘部正面解剖卡通，標骨化骨與軟骨，外髁骨折線穿過軟骨。 | [[summary-graphics/briefs/remaining-bph-pediatric-supracondylar-fracture\|brief]] |
| 421 | pediatric-supracondylar-fracture | `remaining-bph-pediatric-supracondylar-fracture-v1.png` | 1 | 高 |  | 兩欄遠端肱骨正面概念圖，髁上骨折線在髁上方不入關節面，外髁骨折線進入關節，屬解剖示意。 | [[summary-graphics/briefs/remaining-bph-pediatric-supracondylar-fracture\|brief]] |
| 422 | pelizaeus-merzbacher-disease | `pelizaeus-merzbacher-disease-v1.png` | 1 | 高 | ✓ | 看圖：神經元與寡突膠細胞包髓鞘插畫及髓鞘化時間軸，右側四張文字卡，屬機轉示意。 | [[summary-graphics/briefs/pelizaeus-merzbacher-disease\|brief]] |
| 423 | pelvic-congestion-syndrome | `abd-pelvic-congestion-syndrome-v1.png` | 1 | 高 |  | 中央極簡子宮輪廓旁兩簇藍色迂曲靜脈，另一小管標逆流箭頭，屬解剖分布示意。 | [[summary-graphics/briefs/abd-pelvic-congestion-syndrome\|brief]] |
| 424 | penile-fracture | `remaining-nma-penile-fracture-v1.png` | 1 | 高 |  | 抽象陰莖海綿體橫切面，暗色白膜環局部缺口與旁邊紅色血腫，屬構造示意。 | [[summary-graphics/briefs/remaining-nma-penile-fracture\|brief]] |
| 425 | perilunate-injury | `msk-perilunate-injury-v3.png` | 1 | 高 |  | 上排兩欄側位只畫橈骨、月骨、頭狀骨抽象形狀並標掌背側，呈現脫位對位關係。 | [[summary-graphics/briefs/msk-perilunate-injury\|brief]] |
| 426 | perilymphatic-nodules-lung | `remaining-chcv-secondary-pulmonary-lobule-v1.png` | 1 | 高 |  | 大型次級肺小葉示意：六角間隔、中央細支氣管與動脈、周邊靜脈淋巴管，屬解剖示意。 | [[summary-graphics/briefs/remaining-chcv-secondary-pulmonary-lobule\|brief]] |
| 427 | perimesencephalic-sah | `perimesencephalic-sah-v1.png` | 1 | 高 | ✓ | 看圖：彩色軸位腦幹層級示意，以紅色標腳間池／橋前池出血，左右為 icon 文字卡。 | [[summary-graphics/briefs/perimesencephalic-sah\|brief]] |
| 428 | perineal-infection | `remaining-nma-perineal-infection-v1.png` | 1 | 高 |  | 簡化冠狀肛管示意，標提肛肌與內外括約肌，四種膿瘍空間位置，屬解剖定位示意。 | [[summary-graphics/briefs/remaining-nma-perineal-infection\|brief]] |
| 429 | pid-mimics-imaging | `remaining-nma-pid-mimics-imaging-v1.png` | 1 | 高 |  | 兩格器官示意：擴張輸卵管與 cogwheel 增厚皺襞切面、卵巢扭轉含周邊濾泡與扭轉蒂。 | [[summary-graphics/briefs/remaining-nma-pid-mimics-imaging\|brief]] |
| 430 | pinch-off-syndrome | `remaining-other-pinch-off-syndrome-v1.png` | 1 | 高 |  | 鎖骨與第一肋間夾擠導管的簡化解剖局部放大圖，另一示意畫斷裂片段，屬解剖機轉示意。 | [[summary-graphics/briefs/remaining-other-pinch-off-syndrome\|brief]] |
| 431 | pip-soft-tissue-swelling-ddx | `msk-pip-soft-tissue-swelling-ddx-v4.png` | 1 | 高 |  | 兩個放大 PIP 關節剖面對照：發炎側滑膜增厚、另一側皮下增厚，屬解剖構造示意。 | [[summary-graphics/briefs/msk-pip-soft-tissue-swelling-ddx\|brief]] |
| 432 | pituitary-macroadenoma | `remaining-nma-pituitary-macroadenoma-v1.png` | 1 | 高 |  | 簡化蝶鞍骨杯內紫色雪人形腫塊向鞍上延伸，上方藍色視交叉帶，屬解剖關係示意。 | [[summary-graphics/briefs/remaining-nma-pituitary-macroadenoma\|brief]] |
| 433 | pleural-calcification | `remaining-root2-pleural-calcification-v2.png` | 1 | 高 |  | 三卡簡化正面肺輪廓 icon（非 CT），以金色斑塊表示石綿斑塊、陳舊血胸、talc 分布。 | [[summary-graphics/briefs/remaining-root2-pleural-calcification\|brief]] |
| 434 | portal-venous-gas | `remaining-nma-portal-venous-gas-v1.png` | 1 | 高 |  | 兩個肝臟輪廓示意：周邊分支氣體 vs 近肝門中央分支氣體，以分布對照門脈氣與膽道氣。 | [[summary-graphics/briefs/remaining-nma-portal-venous-gas\|brief]] |
| 435 | postpartum-uterine-dehiscence-imaging | `abd-postpartum-uterine-dehiscence-imaging-v2.png` | 1 | 高 |  | 兩個放大子宮壁剖面：肌層缺損但漿膜完整 vs 全層缺損，屬構造對照示意。 | [[summary-graphics/briefs/abd-postpartum-uterine-dehiscence-imaging\|brief]] |
| 436 | primary-bone-lymphoma | `msk-primary-bone-lymphoma-v1.png` | 1 | 高 |  | 中央長骨局部：紫色髓內病灶與外側較大軟組織腫塊，皮質大致保留，屬病理形態示意。 | [[summary-graphics/briefs/msk-primary-bone-lymphoma\|brief]] |
| 437 | primary-pericardial-malignancy | `remaining-transfer-primary-pericardial-malignancy-v1.png` | 1 | 高 |  | 大型心臟剪影，只在外圍心包畫紫色結節狀增厚與藍色心包積液，屬解剖分布示意。 | [[summary-graphics/briefs/remaining-transfer-primary-pericardial-malignancy\|brief]] |
| 438 | prune-belly-syndrome | `abd-prune-belly-syndrome-v2.png` | 1 | 高 |  | 三個器官層級示意：薄腹壁肌、擴張輸尿管與膀胱、未下降睪丸，屬解剖構造示意。 | [[summary-graphics/briefs/abd-prune-belly-syndrome\|brief]] |
| 439 | pseudoangiomatous-stromal-hyperplasia | `remaining-bph-pseudoangiomatous-stromal-hyperplasia-v1.png` | 1 | 高 |  | 左為乳房橢圓腫塊示意，右為粉色纖維間質含分支空裂隙的組織學示意，屬構造示意。 | [[summary-graphics/briefs/remaining-bph-pseudoangiomatous-stromal-hyperplasia\|brief]] |
| 440 | psp-imaging-signs | `psp-imaging-signs-v2.png` | 1 | 高 | ✓ | 看圖：蜂鳥記憶圖、中腦輪廓上凸變平線稿、軸位中腦輪廓與面積比公式，皆為線稿。 | [[summary-graphics/briefs/psp-imaging-signs\|brief]] |
| 441 | pulmonary-artery-sarcoma | `remaining-rootch-pulmonary-artery-sarcoma-v1.png` | 1 | 高 |  | 藍色肺動脈縱切剖面，紫色分葉腔內腫塊撐大血管並有橘色強化區，屬構造示意。 | [[summary-graphics/briefs/remaining-rootch-pulmonary-artery-sarcoma\|brief]] |
| 442 | pulmonary-avm | `remaining-transfer-pulmonary-avm-v1.png` | 1 | 高 |  | 單一血管連接示意：供血肺動脈→動脈瘤囊→引流肺靜脈與流向箭頭，屬機轉示意。 | [[summary-graphics/briefs/remaining-transfer-pulmonary-avm\|brief]] |
| 443 | pulmonary-interstitial-emphysema | `remaining-chcv-pulmonary-interstitial-emphysema-v1.png` | 1 | 高 |  | 平面機制圖：肺泡壁破口、氣泡移至外側間質，另線狀囊狀符號，屬病生理機轉示意。 | [[summary-graphics/briefs/remaining-chcv-pulmonary-interstitial-emphysema\|brief]] |
| 444 | pulmonary-stenosis | `remaining-transfer-pulmonary-stenosis-v1.png` | 1 | 高 |  | 中央縱向瓣膜導管示意：RVOT、圓頂狀狹窄瓣、狹窄後擴張肺動脈與右心室肌壁 icon。 | [[summary-graphics/briefs/remaining-transfer-pulmonary-stenosis\|brief]] |
| 445 | radiation-induced-lung-disease | `remaining-rootch-radiation-induced-lung-disease-v1.png` | 1 | 高 |  | 肺輪廓上以淡橙 GGO 區對照照野，晚期瘢痕帶牽拉小氣道，屬病程與分布示意線稿。 | [[summary-graphics/briefs/remaining-rootch-radiation-induced-lung-disease\|brief]] |
| 446 | rasmussen-aneurysm | `remaining-rootch-rasmussen-aneurysm-v1.png` | 1 | 高 |  | 抽象肺空洞旁肺動脈分支與囊狀假性動脈瘤相連，呈現病灶與血管關係的機轉示意。 | [[summary-graphics/briefs/remaining-rootch-rasmussen-aneurysm\|brief]] |
| 447 | recurrent-pyogenic-cholangitis | `abd-recurrent-pyogenic-cholangitis-v1.png` | 1 | 高 |  | 肝臟與膽道樹示意，含膽管內色素結石、狹窄擴張交替與萎縮肝段，屬解剖受累示意。 | [[summary-graphics/briefs/abd-recurrent-pyogenic-cholangitis\|brief]] |
| 448 | remote-cerebellar-hemorrhage | `remote-cerebellar-hemorrhage-v1.png` | 1 | 高 | ✓ | 小腦 folia 紅色條紋出血、CSF 低容積到小腦下垂的流程插圖，承載徵象與機轉資訊。 | [[summary-graphics/briefs/remote-cerebellar-hemorrhage\|brief]] |
| 449 | renal-av-shunt-classification | `remaining-other-renal-av-shunt-classification-v1.png` | 1 | 高 |  | 紅動脈藍靜脈的直接瘻管對比多條細動脈分流網示意，承載血管結構關係資訊。 | [[summary-graphics/briefs/remaining-other-renal-av-shunt-classification\|brief]] |
| 450 | renal-lymphoma | `abd-renal-lymphoma-v1.png` | 1 | 高 |  | 不同腎臟示意多發／單發腫塊、後腹腔淋巴結延伸、腎周與腎竇浸潤，器官圖表示受累型態。 | [[summary-graphics/briefs/abd-renal-lymphoma\|brief]] |
| 451 | renal-lymphoma-imaging | `abd-renal-lymphoma-v1.png` | 1 | 高 |  | 四個腎臟小圖分別示多發結節、單發腫塊、腎周軟組織與瀰漫腫大，器官圖表示受累型態。 | [[summary-graphics/briefs/remaining-nma-renal-lymphoma-imaging\|brief]] |
| 452 | retropharyngeal-abscess | `remaining-bph-retropharyngeal-abscess-v1.png` | 1 | 高 |  | 抽象矢狀頸部分層圖：氣道、咽後壁、黃色積液、椎前軟組織並標前後，屬解剖位置示意。 | [[summary-graphics/briefs/remaining-bph-retropharyngeal-abscess\|brief]] |
| 453 | rheumatoid-arthritis-imaging | `msk-rheumatoid-arthritis-imaging-v2.png` | 1 | 高 |  | 中央兩骨端關節、藍色軟骨、紅色滑膜與邊緣侵蝕示意，手部僅小輪廓，屬解剖機轉示意。 | [[summary-graphics/briefs/msk-rheumatoid-arthritis-imaging\|brief]] |
| 454 | rhombencephalosynapsis | `rhombencephalosynapsis-v1.png` | 1 | 高 | ✓ | 小腦半球於中線融合、葉片連續的立體示意，插圖本身承載畸形型態資訊。 | [[summary-graphics/briefs/rhombencephalosynapsis\|brief]] |
| 455 | rib-tumor | `msk-rib-tumor-v1.png` | 1 | 高 |  | 三欄彎曲肋骨段示轉移、軟骨肉瘤基質鈣化與 Ewing 軟組織腫塊，屬病灶型態示意。 | [[summary-graphics/briefs/msk-rib-tumor\|brief]] |
| 456 | sant-spleen | `abd-sant-spleen-v2.png` | 1 | 高 | ✓ | 脾臟插圖加放大病灶圓，以紫色暗纖維帶及橙色放射強化表示 T2 與動態期，屬彩色示意非灰階切面。 | [[summary-graphics/briefs/abd-sant-spleen\|brief]] |
| 457 | sbo-causes-imaging | `abd-sbo-causes-imaging-v1.png` | 1 | 高 |  | 近端寬遠端窄的管狀腸道，加沾黏帶、疝口、腫瘤三種局部示意，屬阻塞機轉示意。 | [[summary-graphics/briefs/abd-sbo-causes-imaging\|brief]] |
| 458 | scfe-imaging | `msk-slipped-capital-femoral-epiphysis-v2.png` | 1 | 高 | ✓ | 矢狀面骨骺與股骨頸正常對比後向滑脫示意，標前後方位，插圖承載位移方向資訊。 | [[summary-graphics/briefs/msk-scfe-imaging\|brief]] |
| 459 | scheuermann-disease | `msk-scheuermann-disease-v1.png` | 1 | 高 |  | 側位胸椎三節前緣變矮形成楔形後凸示意，標前後方位，屬解剖型態示意。 | [[summary-graphics/briefs/msk-scheuermann-disease\|brief]] |
| 460 | sclerosing-pneumocytoma | `remaining-rootch-sclerosing-pneumocytoma-v1.png` | 1 | 高 |  | 淡色肺輪廓內圓形橙色結節，放大的平掃／強化概念以色彩表示，屬彩色示意。 | [[summary-graphics/briefs/remaining-rootch-sclerosing-pneumocytoma\|brief]] |
| 461 | scrotal-pearl | `abd-scrotal-pearl-v2.png` | 1 | 高 | ✓ | 彩色睪丸與鞘膜示意，陰囊珍珠在鞘膜腔內附聲影，對照實質內微石白點，屬解剖位置示意。 | [[summary-graphics/briefs/abd-scrotal-pearl\|brief]] |
| 462 | scrotal-trauma | `remaining-nma-scrotal-trauma-imaging-v1.png` | 1 | 高 |  | 兩欄橢圓睪丸剖面示白膜中斷與輪廓不規則，對比實質內線狀裂隙，屬病灶型態示意。 | [[summary-graphics/briefs/remaining-nma-scrotal-trauma-imaging\|brief]] |
| 463 | second-impact-syndrome | `second-impact-syndrome-v2.png` | 1 | 高 | ✓ | 兩次頭部撞擊流程加腦部薄 SDH 與中線偏移示意，插圖承載徵象與因果關係。 | [[summary-graphics/briefs/second-impact-syndrome\|brief]] |
| 464 | seronegative-spondyloarthropathy | `msk-seronegative-spondyloarthropathy-v1.png` | 1 | 高 |  | 兩組正面三節椎體，薄而對稱的邊緣骨橋對比粗大不對稱骨化，屬型態示意。 | [[summary-graphics/briefs/msk-seronegative-spondyloarthropathy\|brief]] |
| 465 | shwachman-diamond | `abd-shwachman-diamond-v1.png` | 1 | 高 |  | 大胰臟輪廓以黃色脂肪取代腺泡組織，另附酵素、嗜中性球、幹骺端小卡，主圖承載受累資訊。 | [[summary-graphics/briefs/abd-shwachman-diamond\|brief]] |
| 466 | skeletal-sarcoidosis | `msk-sarcoidosis-msk-v1.png` | 1 | 高 |  | 放大手指三節指骨內花邊狀透亮病灶與軟組織腫脹輪廓，屬骨病灶型態示意。 | [[summary-graphics/briefs/msk-sarcoidosis-msk\|brief]] |
| 467 | skene-gland-cyst | `remaining-nma-urethral-diverticulum-v1.png` | 1 | 高 |  | 兩欄抽象縱向尿道管，憩室以頸部相通對比 Skene 囊腫無交通，屬解剖位置示意。 | [[summary-graphics/briefs/remaining-nma-urethral-diverticulum\|brief]] |
| 468 | slipped-capital-femoral-epiphysis | `msk-slipped-capital-femoral-epiphysis-v2.png` | 1 | 高 | ✓ | 矢狀面骨骺與股骨頸正常對比後向滑脫示意，標前後方位，插圖承載位移方向資訊。 | [[summary-graphics/briefs/msk-scfe-imaging\|brief]] |
| 469 | small-airway-disease-imaging | `remaining-chcv-bronchiolitis-imaging-v1.png` | 1 | 高 | ✓ | 支氣管樹末端小結節示 tree-in-bud，次級小葉多邊形深淺色示 mosaic，彩色示意承載徵象。 | [[summary-graphics/briefs/remaining-chcv-bronchiolitis-imaging\|brief]] |
| 470 | small-bowel-hemangioma | `remaining-nma-small-bowel-hemangioma-v1.png` | 1 | 高 |  | 示意小腸段含黏膜下血管性小結節與小鈣化點，屬病灶型態示意。 | [[summary-graphics/briefs/remaining-nma-small-bowel-hemangioma\|brief]] |
| 471 | solitary-fibrous-tumor-hemangiopericytoma | `solitary-fibrous-tumor-hemangiopericytoma-v1.png` | 1 | 高 | ✓ | 顱骨與硬腦膜剖面示 SFT 窄基附著、flow voids、骨侵蝕，對比腦膜瘤廣基與鈣化。 | [[summary-graphics/briefs/solitary-fibrous-tumor-hemangiopericytoma\|brief]] |
| 472 | solitary-fibrous-tumor-pleura | `remaining-rootch-solitary-fibrous-tumor-pleura-v1.png` | 1 | 高 |  | 淡藍肺輪廓外側胸膜廣基光滑灰色腫塊，向胸腔內生長，屬病灶位置示意。 | [[summary-graphics/briefs/remaining-rootch-solitary-fibrous-tumor-pleura\|brief]] |
| 473 | spinal-avm | `spinal-avm-v2.png` | 1 | 高 | ✓ | 左側脊髓立體示意，中央藍色亮帶與表面迂曲靜脈，右側為文字卡，非灰階 MRI 切面。 | [[summary-graphics/briefs/spinal-avm\|brief]] |
| 474 | spinal-meningocele | `remaining-bph-spinal-meningocele-v1.png` | 1 | 高 |  | 抽象矢狀分層示意，CSF 囊經後方骨缺損突出、脊髓留在椎管內，屬解剖關係示意。 | [[summary-graphics/briefs/remaining-bph-spinal-meningocele\|brief]] |
| 475 | spinal-osteoblastoma | `msk-spinal-osteoblastoma-v2.png` | 1 | 高 |  | 腰椎軸位示意標前上後下，病灶侷限於後方骨性結構，屬解剖位置示意。 | [[summary-graphics/briefs/msk-spinal-osteoblastoma\|brief]] |
| 476 | splenic-angiosarcoma | `abd-splenic-angiosarcoma-v1.png` | 1 | 高 |  | 脾腫大合併不均質腫塊、脾周出血與肝骨轉移 icon，屬病灶分布示意。 | [[summary-graphics/briefs/abd-splenic-angiosarcoma\|brief]] |
| 477 | splenic-pyogenic-abscess | `abd-splenic-pyogenic-abscess-v1.png` | 1 | 高 |  | 脾臟輪廓內液化膿腔、周邊強化環與氣泡，另一無氣體版本，屬病灶型態示意。 | [[summary-graphics/briefs/abd-splenic-pyogenic-abscess\|brief]] |
| 478 | spondylolysis | `msk-spondylolysis-v2.png` | 1 | 高 |  | 放大腰椎後弓側斜示意，標 pars interarticularis 與裂隙，屬解剖位置示意。 | [[summary-graphics/briefs/msk-spondylolysis\|brief]] |
| 479 | spontaneous-coronary-artery-dissection | `remaining-transfer-spontaneous-coronary-artery-dissection-v1.png` | 1 | 高 |  | 冠狀動脈橫切面，壁內新月形血腫壓迫真腔，屬病生理機轉示意。 | [[summary-graphics/briefs/remaining-transfer-spontaneous-coronary-artery-dissection\|brief]] |
| 480 | spontaneous-osteonecrosis-knee | `msk-spontaneous-osteonecrosis-knee-v1.png` | 1 | 高 |  | 冠狀膝關節示意標內外側，股骨內髁軟骨下骨折線與水腫，屬解剖位置示意。 | [[summary-graphics/briefs/msk-spontaneous-osteonecrosis-knee\|brief]] |
| 481 | standing-arterial-wave | `remaining-other-angiography-standing-wave-v1.png` | 1 | 高 | ✓ | 動脈管壁規則波紋對比後續消失，及 FMD 串珠狀管形，以管狀示意承載型態資訊。 | [[summary-graphics/briefs/remaining-other-standing-arterial-wave\|brief]] |
| 482 | sternalis-muscle | `remaining-bph-sternalis-muscle-v1.png` | 1 | 高 | ✓ | 擬真解剖插畫示胸骨旁縱走胸骨肌位於胸大肌淺面，插圖承載解剖位置資訊。 | [[summary-graphics/briefs/remaining-bph-sternalis-muscle\|brief]] |
| 483 | subacute-combined-degeneration | `subacute-combined-degeneration-v1.png` | 1 | 高 | ✓ | 脊髓軸位示意以青綠色標後索倒 V 及外側柱受累，非灰階切面，插圖承載分布資訊。 | [[summary-graphics/briefs/subacute-combined-degeneration\|brief]] |
| 484 | superficial-siderosis | `superficial-siderosis-v1.png` | 1 | 高 | ✓ | 矢狀後顱窩與大腦凸面插畫，以黑線示表面 hemosiderin 分布，彩色示意承載部位資訊。 | [[summary-graphics/briefs/superficial-siderosis\|brief]] |
| 485 | synovial-osteochondromatosis | `msk-synovial-osteochondromatosis-v2.png` | 1 | 高 |  | 冠狀膝關節示意，滑膜隱窩內多個大小相近游離體，屬解剖位置示意。 | [[summary-graphics/briefs/msk-synovial-osteochondromatosis\|brief]] |
| 486 | tace-extrahepatic-collateral | `remaining-other-tace-extrahepatic-collateral-v1.png` | 1 | 高 |  | 肝臟輪廓周邊腫瘤接觸橫膈，肝動脈與肝外側枝兩箭頭供血，屬血流機轉示意。 | [[summary-graphics/briefs/remaining-other-tace-extrahepatic-collateral\|brief]] |
| 487 | tarsal-coalition-signs | `msk-tarsal-coalition-signs-v2.png` | 1 | 高 |  | 兩欄簡化後足骨，跟骨前突延長接舟狀骨對比距跟聯合，屬解剖示意。 | [[summary-graphics/briefs/msk-tarsal-coalition-signs\|brief]] |
| 488 | tarsal-tunnel-syndromes | `msk-tarsal-tunnel-syndromes-v1.png` | 1 | 高 |  | 兩個足側面輪廓，深腓神經在伸肌支持帶下、脛神經在屈肌支持帶下，屬解剖位置示意。 | [[summary-graphics/briefs/msk-tarsal-tunnel-syndromes\|brief]] |
| 489 | temporal-bone-inflammatory | `temporal-bone-inflammatory-v2.png` | 1 | 高 | ✓ | 三格外耳道剖面插畫示角質堆積、膽脂瘤骨侵蝕與腫瘤，另一格為年長糖尿病患者 icon。 | [[summary-graphics/briefs/temporal-bone-inflammatory\|brief]] |
| 490 | temporomandibular-joint-disorder-mri | `msk-tmj-internal-derangement-v3.png` | 1 | 高 |  | 2x2 矢狀 TMJ 示意閉口／開口與可復位／不復位的盤髁關係，屬解剖動態示意。 | [[summary-graphics/briefs/remaining-nma-temporomandibular-joint-disorder-mri\|brief]] |
| 491 | tevar-bird-beak-configuration | `remaining-root3-tevar-bird-beak-configuration-v1.png` | 1 | 高 |  | 主動脈弓小彎局部放大，支架近端未貼合形成鳥嘴間隙，屬解剖關係示意。 | [[summary-graphics/briefs/remaining-root3-tevar-bird-beak-configuration\|brief]] |
| 492 | thalassemia-skeletal-survey | `msk-thalassemia-skeletal-survey-v1.png` | 1 | 高 |  | 顱骨板障剖面示板障增寬與垂直骨小樑 hair-on-end，屬型態示意線稿。 | [[summary-graphics/briefs/msk-thalassemia-skeletal-survey\|brief]] |
| 493 | theca-lutein-cyst | `remaining-nma-theca-lutein-cyst-v1.png` | 1 | 高 |  | 兩個卵巢橢圓內充滿多個薄壁囊，屬器官受累型態示意。 | [[summary-graphics/briefs/remaining-nma-theca-lutein-cyst\|brief]] |
| 494 | thoracic-inlet-anatomy | `remaining-chcv-thoracic-inlet-anatomy-v1.png` | 1 | 高 | ✓ | 上方觀胸廓入口環狀示意標胸骨柄、第一肋、T1，頸肋改為通用骨頭 icon，主圖承載解剖邊界。 | [[summary-graphics/briefs/remaining-chcv-thoracic-inlet-anatomy\|brief]] |
| 495 | tmj-internal-derangement | `msk-tmj-internal-derangement-v3.png` | 1 | 高 |  | 2x2 矢狀 TMJ 示意閉口／開口與可復位／不復位的盤髁關係，屬解剖動態示意。 | [[summary-graphics/briefs/msk-tmj-internal-derangement\|brief]] |
| 496 | tracheal-bronchus | `remaining-chcv-tracheal-bronchus-v1.png` | 1 | 高 |  | 平面實線氣道示意，氣管支氣管由隆突上方分出、副心臟支氣管由中間支氣管分出盲端。 | [[summary-graphics/briefs/remaining-chcv-tracheal-bronchus\|brief]] |
| 497 | tracheoesophageal-fistula | `remaining-bph-tracheoesophageal-fistula-v1.png` | 1 | 高 |  | 兩張扁平示意，氣管藍、食道鮭色，Type A 盲袋無瘻管對比 Type C 遠端瘻管，屬解剖。 | [[summary-graphics/briefs/remaining-bph-tracheoesophageal-fistula\|brief]] |
| 498 | trigeminal-neuralgia-neurovascular-compression | `remaining-nma-trigeminal-neuralgia-neurovascular-compression-v1.png` | 1 | 高 |  | 兩組孤立神經與動脈示意：單純接觸對比壓痕與移位，屬解剖關係示意。 | [[summary-graphics/briefs/remaining-nma-trigeminal-neuralgia-neurovascular-compression\|brief]] |
| 499 | typhlitis | `abd-typhlitis-v1.png` | 1 | 高 |  | 孤立迴盲部示意，盲腸壁增厚水腫延伸至升結腸與末端迴腸，屬解剖受累示意。 | [[summary-graphics/briefs/abd-typhlitis\|brief]] |
| 500 | urachal-carcinoma | `abd-urachal-carcinoma-v3.png` | 1 | 高 |  | 正面下腹中線示膀胱、臍與虛線臍尿管，腫塊位於膀胱頂前上方，屬解剖位置示意。 | [[summary-graphics/briefs/abd-urachal-carcinoma\|brief]] |
| 501 | ureteral-filling-defect | `abd-ureteral-filling-defect-v1.png` | 1 | 高 | ✓ | 三格輸尿管剖面插畫示結石、可移動血塊與壁附著 UTUC，彩色示意承載型態資訊。 | [[summary-graphics/briefs/abd-ureteral-calculi-imaging\|brief]] |
| 502 | ureteritis-cystica | `remaining-nma-ureteritis-cystica-v1.png` | 1 | 高 |  | 平面剖開的輸尿管壁內多個黏膜下小囊突入管腔，屬病灶型態示意。 | [[summary-graphics/briefs/remaining-nma-ureteritis-cystica\|brief]] |
| 503 | ureteroenteric-anastomotic-stricture | `remaining-nma-ureteroenteric-anastomotic-stricture-v1.png` | 1 | 高 |  | 腎集尿系統與輸尿管接腸道導管，標吻合口狹窄與上游擴張，屬解剖示意。 | [[summary-graphics/briefs/remaining-nma-ureteroenteric-anastomotic-stricture\|brief]] |
| 504 | urethral-diverticulum | `remaining-nma-urethral-diverticulum-v1.png` | 1 | 高 |  | 兩欄抽象縱向尿道管，憩室以頸部相通對比 Skene 囊腫無交通，屬解剖位置示意。 | [[summary-graphics/briefs/remaining-nma-urethral-diverticulum\|brief]] |
| 505 | vascular-calcification-breast | `remaining-bph-vascular-calcification-breast-v1.png` | 1 | 高 | ✓ | 深色底上紅色血管壁沿走行的白色雙軌鈣化及不完整段，為彩色插畫而非灰階乳房攝影。 | [[summary-graphics/briefs/remaining-bph-vascular-calcification-breast\|brief]] |
| 506 | wilms-tumor | `abd-wilms-tumor-v1.png` | 1 | 高 |  | Wilms 腎內起源 claw sign 與靜脈腔延伸，對比神經母細胞瘤推移腎臟，屬解剖示意。 | [[summary-graphics/briefs/abd-wilms-tumor\|brief]] |
| 507 | xanthogranulomatous-cholecystitis | `abd-xanthogranulomatous-cholecystitis-v1.png` | 1 | 高 |  | 膽囊縱切剖面厚壁內多個淡色結節、黏膜線連續，屬病灶型態示意。 | [[summary-graphics/briefs/abd-xanthogranulomatous-cholecystitis\|brief]] |
| 508 | gout-imaging | `msk-gout-imaging-v1.png` | 0 | 中 |  | 骨皮質缺損與軟骨表面尿酸鹽帶剖面示意；DECT 為抽象 icon，可能帶色彩編碼需覆核 | [[summary-graphics/briefs/msk-gout-imaging\|brief]] |
| 509 | hcc-bone-metastasis | `msk-hcc-bone-metastasis-v2.png` | 0 | 中 |  | 溶骨缺損、軟組織腫塊、內部血管與骨掃描概念 icon，Q 註明無偽造 uptake | [[summary-graphics/briefs/msk-hcc-bone-metastasis\|brief]] |
| 510 | langerhans-cell-histiocytosis | `msk-langerhans-cell-histiocytosis-v1.png` | 0 | 中 |  | 顱骨內外板不等寬斜面缺損、扁平椎、齒槽骨流失示意，形態承載資訊 | [[summary-graphics/briefs/msk-langerhans-cell-histiocytosis\|brief]] |
| 511 | ntm | `remaining-chcv-ntm-v1.png` | 0 | 高 |  | 左為平面雙肺上肺空洞與纖維線，右為擴張支氣管加分枝小結節簡圖，表現型態分布。 | [[summary-graphics/briefs/remaining-chcv-ntm\|brief]] |
| 512 | pulmonary-fibrosis-signs | `remaining-chcv-honeycombing-lung-v1.png` | 0 | 高 | ✓ | 看圖：胸膜下蜂窩囊腔與牽引性支氣管擴張的藍色線稿，下方三個肺 icon 與文字卡。 | [[summary-graphics/briefs/remaining-chcv-honeycombing-lung\|brief]] |
| 513 | tree-in-bud | `remaining-chcv-tree-in-bud-v1.png` | 0 | 高 |  | 概念支氣管分支末端小芽，剖面示細支氣管腔內黃色黏液填塞，屬機轉示意。 | [[summary-graphics/briefs/remaining-chcv-tree-in-bud\|brief]] |

## A 類清單（建議改 Markdown 表格／流程圖）

| 次專科 | 概念 | 圖 | 信心 | 看圖 | 理由 | 題數 | brief |
|---|---|---|---|---|---|---|---|
| ABD | acute-pancreatitis-ultrasound | `abd-acute-pancreatitis-ultrasound-v1.png` | 中 | ✓ | 看圖：四卡為通用胰臟、膽囊結石、腸氣與檢核表插畫，資訊全在文字，插圖近裝飾 | 1 | [[summary-graphics/briefs/abd-acute-pancreatitis-ultrasound\|brief]] |
| ABD | androgen-insensitivity-syndrome | `abd-androgen-insensitivity-syndrome-v1.png` | 高 |  | 染色體、受體阻斷、人形剪影與器官檢核表等概念 icon，資訊由文字承載，可改清單 | 1 | [[summary-graphics/briefs/abd-androgen-insensitivity-syndrome\|brief]] |
| ABD | cirrhosis-morphology-imaging | `abd-cirrhosis-morphology-imaging-v1.png` | 高 | ✓ | 看圖：四卡僅結節肝插畫加縮小／放大立方體與放大鏡清單 icon，資訊全在文字 | 1 | [[summary-graphics/briefs/abd-cirrhosis-morphology-imaging\|brief]] |
| ABD | female-pelvis-cystic-lesions-location | `abd-female-pelvis-cystic-lesions-location-v1.png` | 中 |  | 抽象三層（子宮頸、陰道上段、陰道口）位置列表配囊腫 icon，本質近似位置表格 | 1 | [[summary-graphics/briefs/abd-female-pelvis-cystic-lesions-location\|brief]] |
| ABD | pancreas-divisum | `abd-pancreas-divisum-v1.png` | 中 |  | 明說為純引流流程圖：dorsal→minor papilla、ventral＋CBD→major papilla。 | 2 | [[summary-graphics/briefs/abd-pancreas-divisum\|brief]] |
| ABD | pancreatic-anatomic-variants | `abd-pancreas-divisum-v1.png` | 中 |  | 與 pancreas divisum 共用圖，為兩條引流路徑流程圖加胰臟 icon，可改 Mermaid 流程。 | 2 | [[summary-graphics/briefs/abd-pancreas-divisum\|brief]] |
| ABD | pancreatic-neuroendocrine-tumors | `abd-pancreatic-neuroendocrine-tumors-v1.png` | 中 |  | 三個局部結節符號（圓形、亮色富血管、中央液區）配醒目提醒句，插圖為簡單符號。 | 6 | [[summary-graphics/briefs/abd-pancreatic-neuroendocrine-tumors\|brief]] |
| ABD | passive-hepatic-congestion | `abd-passive-hepatic-congestion-v2.png` | 中 |  | 四卡獨立圖標：粗藍管、右房→IVC→肝靜脈流程箭頭、淡斑駁肝輪廓、心臟加波形，插圖近符號。 | 1 | [[summary-graphics/briefs/abd-passive-hepatic-congestion\|brief]] |
| ABD | pcos-mri | `abd-polycystic-ovary-syndrome-v2.png` | 高 | ✓ | 看圖：共用 PCOM/PCOS 圖，為多濾泡卵巢 icon、≠ 符號、月經與雄性素 icon、少女線稿，資訊在文字。 | 1 | [[summary-graphics/briefs/abd-pcos-mri\|brief]] |
| ABD | placenta-accreta-spectrum | `abd-placenta-accreta-spectrum-v1.png` | 中 | ✓ | 看圖：四列小 icon（灰胎盤黑帶、輪廓膨出、肌層變薄、迂曲血管）配一句文字，本質為徵象清單。 | 2 | [[summary-graphics/briefs/abd-placenta-accreta-spectrum\|brief]] |
| ABD | polycystic-ovary-syndrome | `abd-polycystic-ovary-syndrome-v2.png` | 高 | ✓ | 看圖：與 pcos-mri 共用圖，多濾泡卵巢 icon、≠ 符號與月經、雄性素 icon，資訊在文字。 | 0 | [[summary-graphics/briefs/abd-pcos-mri\|brief]] |
| ABD | portal-hypertension-collaterals | `abd-portal-hypertension-collaterals-v1.png` | 高 | ✓ | 看圖：三列「起點→箭頭→終點」側枝路徑文字，器官圖僅作提示，本質為流程表。 | 2 | [[summary-graphics/briefs/abd-portal-hypertension-collaterals\|brief]] |
| Breast | breast-mri-kinetics | `remaining-bph-breast-mri-kinetics-v1.png` | 高 | ✓ | 看圖：三條動態曲線（持續、平台、下降）座標圖加兩文字卡，屬參數關係圖 | 11 | [[summary-graphics/briefs/remaining-bph-breast-mri-kinetics\|brief]] |
| CH | acute-pe-ct-severity | `remaining-chcv-acute-pe-ct-severity-v1.png` | 高 | ✓ | 看圖：僅 RV/LV 兩抽象圓與量測箭頭加文字卡，仿 CT 已刪除，可改表格／清單 | 2 | [[summary-graphics/briefs/remaining-chcv-acute-pe-ct-severity\|brief]] |
| CH | cardiac-mediastinal-contours-cxr | `remaining-chcv-cardiac-mediastinal-contours-cxr-v1.png` | 高 | ✓ | 看圖：純文字卡與表格（左右輪廓構造、輪廓消失→病灶肺葉），無擬真胸片 | 1 | [[summary-graphics/briefs/remaining-chcv-cardiac-mediastinal-contours-cxr\|brief]] |
| CH | lobar-atelectasis | `remaining-chcv-lobar-atelectasis-v1.png` | 高 | ✓ | 抽象橢圓容積比較加四葉文字卡，Q 註明肺葉定位圖已移除，純文字為主 | 2 | [[summary-graphics/briefs/remaining-chcv-lobar-atelectasis\|brief]] |
| CH | marfan-syndrome | `remaining-root3-marfan-syndrome-v1.png` | 中 |  | 三張大卡各配單一簡單 icon（主動脈根部膨大、眼睛、全身徵象），資訊主要在文字，插圖近裝飾。 | 5 | [[summary-graphics/briefs/remaining-root3-marfan-syndrome\|brief]] |
| CH | silhouette-sign | `remaining-chcv-cardiac-mediastinal-contours-cxr-v1.png` | 高 | ✓ | 成圖為輪廓構成清單、介面示意方塊與輪廓消失對應肺葉表格，全為文字表格，無胸片樣面板。 | 6 | [[summary-graphics/briefs/remaining-chcv-cardiac-mediastinal-contours-cxr\|brief]] |
| CH | thoracic-lymphoma-hd-nhl | `remaining-chcv-thoracic-lymphoma-hd-nhl-v1.png` | 高 | ✓ | 淋巴結團、肺、胸膜皆為通用 icon，比較與共同重點全由文字承載，拿掉插圖資訊幾無損失。 | 2 | [[summary-graphics/briefs/remaining-chcv-thoracic-lymphoma-hd-nhl\|brief]] |
| CV | alcapa-bland-white-garland | `remaining-transfer-alcapa-bland-white-garland-v1.png` | 高 |  | 主體為圓角節點流程圖 主動脈→RCA→側支→LCA→肺動脈，全心解剖已移除，可改 Mermaid | 2 | [[summary-graphics/briefs/remaining-transfer-alcapa-bland-white-garland\|brief]] |
| CV | anomalous-pulmonary-venous-return | `remaining-transfer-anomalous-pulmonary-venous-return-v1.png` | 高 | ✓ | 看圖：三欄 PV 節點→LA／體靜脈的箭頭流程圖加三 icon 卡，可直接改 Mermaid | 2 | [[summary-graphics/briefs/remaining-transfer-anomalous-pulmonary-venous-return\|brief]] |
| CV | ascending-aortic-aneurysm | `remaining-transfer-ascending-aortic-aneurysm-v1.png` | 中 |  | 斜切橢圓示意高估直徑加三張量測檢核卡與警語，以量測原則文字為主 | 3 | [[summary-graphics/briefs/remaining-transfer-ascending-aortic-aneurysm\|brief]] |
| CV | cardiac-mri-iron-overload | `remaining-chcv-cardiac-mri-iron-overload-v1.png` | 高 | ✓ | 看圖：T2* 衰減曲線圖、三段閾值表與 icon，仿 MRI 已換成抽象 ROI 環 | 1 | [[summary-graphics/briefs/remaining-chcv-cardiac-mri-iron-overload\|brief]] |
| CV | coronary-av-fistula | `remaining-transfer-coronary-fistula-v1.png` | 中 |  | 節點流程圖 主動脈→冠狀動脈→正常支／瘻管→低壓受血結構，加三張 CTA 檢核卡 | 2 | [[summary-graphics/briefs/remaining-transfer-coronary-fistula\|brief]] |
| CV | coronary-fistula | `remaining-transfer-coronary-fistula-v1.png` | 中 |  | 同冠狀動脈瘻管圖：節點箭頭流程加檢核文字卡，可改 Mermaid | 2 | [[summary-graphics/briefs/remaining-transfer-coronary-fistula\|brief]] |
| CV | d-tga | `remaining-transfer-d-tga-v1.png` | 高 | ✓ | 純流程圖：體循環與肺循環兩個閉環加混合通道，無解剖插圖，適合改 Mermaid | 1 | [[summary-graphics/briefs/remaining-transfer-d-tga\|brief]] |
| CV | enlarged-coronary-sinus | `remaining-transfer-enlarged-coronary-sinus-v1.png` | 高 | ✓ | 兩欄因果流程（壓力→擴大；PLSVC→冠狀竇→右心房）加 DDx 小圖示，可改 Mermaid | 1 | [[summary-graphics/briefs/remaining-transfer-enlarged-coronary-sinus\|brief]] |
| CV | persistent-lsvc | `remaining-chcv-persistent-lsvc-v1.png` | 高 | ✓ | 看圖：PLSVC→冠狀竇→右心房與→左心房兩路徑方框流程圖，加兩張提醒卡，可直接改 Mermaid。 | 2 | [[summary-graphics/briefs/remaining-chcv-persistent-lsvc\|brief]] |
| CV | truncus-arteriosus | `remaining-root3-truncus-arteriosus-v1.png` | 中 | ✓ | 共同動脈幹分三箭頭到體、肺、冠狀循環節點的流程圖加清單，VSD 小圖僅輔助。 | 1 | [[summary-graphics/briefs/remaining-root3-truncus-arteriosus\|brief]] |
| GU | ovarian-lesion-t2-signal | `remaining-nma-ovarian-lesion-t2-signal-v1.png` | 中 |  | 三格簡單 icon（纖維條、血滴、黏稠液）對應 T2 低訊號三種成分，本質為對照表。 | 1 | [[summary-graphics/briefs/remaining-nma-ovarian-lesion-t2-signal\|brief]] |
| IR | balloon-catheter-compliance | `remaining-other-balloon-catheter-compliance-v1.png` | 高 |  | 直徑對壓力的兩條趨勢線示意圖，無數值軸，屬參數關係圖，可改文字或簡表 | 1 | [[summary-graphics/briefs/remaining-other-balloon-catheter-compliance\|brief]] |
| IR | embolic-materials | `remaining-other-embolic-materials-v1.png` | 高 | ✓ | 四種栓塞材料物件插圖（海綿、顆粒、線圈、膠）配一句文字，拿掉插圖資訊損失小 | 2 | [[summary-graphics/briefs/remaining-other-embolic-materials\|brief]] |
| MSK | milwaukee-shoulder | `msk-milwaukee-shoulder-v2.png` | 中 |  | 五張圖文卡各配結晶、斷裂肌腱積液、骨面、游離體、分析等小符號，資訊以條列文字為主。 | 1 | [[summary-graphics/briefs/msk-milwaukee-shoulder\|brief]] |
| MSK | nerve-entrapment-syndromes | `msk-nerve-entrapment-syndromes-v1.png` | 中 |  | 抽象神經束 icon 對照四組症候群與神經名稱，不畫手臂解剖，本質為對照表。 | 3 | [[summary-graphics/briefs/msk-nerve-entrapment-syndromes\|brief]] |
| MSK | pronator-syndrome | `msk-pronator-syndrome-v1.png` | 中 |  | 五卡：壓迫層級文字、骨刺 icon、通用神經受壓、肌肉水腫 icon、AIN 文字，插圖近裝飾。 | 1 | [[summary-graphics/briefs/msk-pronator-syndrome\|brief]] |
| MSK | quadrilateral-space | `msk-quadrilateral-space-v1.png` | 高 | ✓ | 五卡以文字為主，神經、動脈、肌肉、囊腫皆為通用裝飾圖，未做肩部定位，拿掉插圖資訊幾無損失。 | 1 | [[summary-graphics/briefs/msk-quadrilateral-space\|brief]] |
| MSK | ra-cervical-spine | `msk-ra-cervical-spine-v2.png` | 高 | ✓ | C1–C7 方塊、箭頭、放大鏡與清單板等抽象圖示，三種不穩定與 CT/MRI 重點全由文字承載。 | 2 | [[summary-graphics/briefs/msk-ra-cervical-spine\|brief]] |
| MSK | spinal-ewing-sarcoma | `spinal-ewing-sarcoma-v1.png` | 高 | ✓ | 四卡 icon：小圓細胞、薦骨、骨破壞方塊、MRI 機器與灰階色條，資訊在文字，插圖為通用圖示。 | 1 | [[summary-graphics/briefs/msk-spinal-ewing-sarcoma\|brief]] |
| NR | anti-nmda-encephalitis | `anti-nmda-encephalitis-v1.png` | 中 | ✓ | 看圖：臨床時間軸與五張文字卡配人物 icon；MRI 卡內一小張灰階腦切面僅為裝飾縮圖 | 1 | [[summary-graphics/briefs/anti-nmda-encephalitis\|brief]] |
| NR | behcet-disease-neuro | `remaining-nma-behcet-disease-neuro-v1.png` | 高 | ✓ | 看圖：左右兩欄文字配矢狀腦 icon 與血管血栓 icon，資訊全在文字，插圖為裝飾 | 1 | [[summary-graphics/briefs/remaining-nma-behcet-disease-neuro\|brief]] |
| NR | cerebral-venous-thrombosis-mri | `remaining-nma-dural-venous-sinus-thrombosis-v1.png` | 中 |  | 三卡配象徵性血管／序列／腦 icon 與底部提醒，資訊主要在文字 | 1 | [[summary-graphics/briefs/remaining-nma-dural-venous-sinus-thrombosis\|brief]] |
| NR | cholesterol-granuloma-petrous-apex | `cholesterol-granuloma-petrous-apex-v1.png` | 中 | ✓ | 看圖：中央立體骨塊囊腫為非解剖比例裝飾，T1/T2/FLAIR 小亮圓為 icon，資訊在文字 | 1 | [[summary-graphics/briefs/cholesterol-granuloma-petrous-apex\|brief]] |
| NR | congenital-aural-atresia | `remaining-nma-congenital-aural-atresia-v1.png` | 中 |  | 左側簡單外耳道阻塞示意，右側大型 顳骨 CT 判讀 四卡檢核清單為主，可改清單 | 2 | [[summary-graphics/briefs/remaining-nma-congenital-aural-atresia\|brief]] |
| NR | idiopathic-intracranial-hypertension | `remaining-nma-idiopathic-intracranial-hypertension-v1.png` | 高 | ✓ | 兩欄各四列影像徵象文字，左側小 icon 僅輔助，拿掉後以表格呈現損失小 | 1 | [[summary-graphics/briefs/remaining-nma-idiopathic-intracranial-hypertension\|brief]] |
| NR | intraventricular-tumors | `intraventricular-tumors-v1.png` | 高 | ✓ | 以人物 icon 表示年齡、僅一兩個腦室小圖，資訊主要在文字，可改表格 | 1 | [[summary-graphics/briefs/intraventricular-tumors\|brief]] |
| NR | joubert-syndrome | `remaining-nma-joubert-syndrome-v1.png` | 中 | ✓ | 三個構造方塊加總等於臼齒 icon 的方程式版面，構造小圖粗略，未呈現真正 molar tooth 切面 | 2 | [[summary-graphics/briefs/remaining-nma-joubert-syndrome\|brief]] |
| NR | large-vestibular-aqueduct | `large-vestibular-aqueduct-v1.png` | 高 | ✓ | 五格文字加耳朵、楔形量測、雙環、DNA icon，插圖無解剖資訊，可改表格 | 2 | [[summary-graphics/briefs/large-vestibular-aqueduct\|brief]] |
| NR | neuromyelitis-optica | `remaining-nma-neuromyelitis-optica-v1.png` | 中 |  | 三格以象徵性眼睛、長脊髓、腦 icon 搭配三條影像線索文字，插圖接近裝飾。 | 3 | [[summary-graphics/briefs/remaining-nma-neuromyelitis-optica\|brief]] |
| NR | otosclerosis | `otosclerosis-v1.png` | 高 | ✓ | 看圖：左右兩欄僅卵圓窗環與耳蝸螺旋 icon 加條列文字，插圖為通用符號，可改表格。 | 1 | [[summary-graphics/briefs/otosclerosis\|brief]] |
| NR | sciwora | `remaining-nma-sciwora-v1.png` | 中 | ✓ | 三步流程卡（神經缺損→X光/CT 正常→MRI），脊椎插圖多為通用正常構造，資訊主要在文字流程。 | 1 | [[summary-graphics/briefs/remaining-nma-sciwora\|brief]] |
| NR | skull-base-osteomyelitis | `skull-base-osteomyelitis-v2.png` | 高 | ✓ | 耳、鼻竇、牙齒、骨塊 icon 加箭頭與 T1 黑、T2 白方塊，資訊全在文字，插圖為通用圖示。 | 1 | [[summary-graphics/briefs/skull-base-osteomyelitis\|brief]] |
| NR | spontaneous-intracranial-hypotension | `remaining-nma-idiopathic-intracranial-hypertension-v1.png` | 中 | ✓ | 兩欄文字列各配小型腦部 icon（empty sella、眼球、橫竇等），資訊主要在文字，icon 僅輔助。 | 3 | [[summary-graphics/briefs/remaining-nma-idiopathic-intracranial-hypertension\|brief]] |
| OBGYN | ovarian-fibrothecoma | `remaining-nma-ovarian-fibrothecoma-v1.png` | 中 |  | 單一象徵性橢圓實質腫瘤加纖維條紋，配底部提醒文字，不畫骨盆，插圖近裝飾。 | 1 | [[summary-graphics/briefs/remaining-nma-ovarian-fibrothecoma\|brief]] |
| PED | neonatal-bowel-atresia-bubble-signs | `abd-neonatal-bowel-atresia-bubble-signs-v1.png` | 高 | ✓ | 看圖：三欄僅 1、2、3 個藍色圓泡並標胃、十二指腸、空腸，屬分類圖，可直接改表格。 | 1 | [[summary-graphics/briefs/abd-neonatal-bowel-atresia-bubble-signs\|brief]] |
| Physics | alara-principle | `remaining-other-alara-principle-v1.png` | 中 | ✓ | 看圖：四步驟流程卡配醫師、螢幕、掃描範圍與防護 icon；螢幕上胸片僅為裝飾縮圖 | 1 | [[summary-graphics/briefs/remaining-other-alara-principle\|brief]] |
| Physics | ct-scan-parameters | `remaining-other-ct-scan-parameters-v1.png` | 高 | ✓ | Pitch 定義公式卡加低／高 pitch 螺旋示意，屬物理參數關係，可改公式與表格 | 2 | [[summary-graphics/briefs/remaining-other-ct-scan-parameters\|brief]] |
| Physics | digital-radiography-detectors | `remaining-other-digital-radiography-detectors-v1.png` | 高 | ✓ | 直接與間接偵測器轉換流程（X 光→電荷／可見光→電荷），屬物理流程，可改 Mermaid | 1 | [[summary-graphics/briefs/remaining-other-digital-radiography-detectors\|brief]] |
| Physics | fluoroscopy-radiation-safety | `remaining-other-fluoroscopy-radiation-safety-v1.png` | 高 |  | 四個簡單 icon（碼錶、準直框、屏蔽與距離、劑量計）配防護原則，屬文字清單 | 5 | [[summary-graphics/briefs/remaining-other-fluoroscopy-radiation-safety\|brief]] |
| Physics | fluoroscopy-spatial-resolution-calculation | `remaining-other-fluoroscopy-spatial-resolution-calculation-v1.png` | 高 |  | Pixel 大小與 Nyquist 公式卡，已改純文字與尺規 icon，屬物理公式 | 1 | [[summary-graphics/briefs/remaining-other-fluoroscopy-spatial-resolution-calculation\|brief]] |
| Physics | half-value-layer | `remaining-other-half-value-layer-v1.png` | 高 |  | HVL 逐層減半物理示意與百分比數值，屬物理參數關係，可改表格 | 1 | [[summary-graphics/briefs/remaining-other-half-value-layer\|brief]] |
| Physics | iodinated-contrast-media | `remaining-other-iodinated-contrast-media-v1.png` | 高 |  | 碘 icon、離子性×單體／雙體分類格與血管外分布小圖，本質為分類表 | 22 | [[summary-graphics/briefs/remaining-other-iodinated-contrast-media\|brief]] |
| Physics | ionizing-radiation-type-classification | `remaining-other-ionizing-radiation-type-classification-v1.png` | 中 |  | 帶電粒子、光子、中子作用與次級電子示意，屬物理機轉分類，可改表格 | 1 | [[summary-graphics/briefs/remaining-other-ionizing-radiation-type-classification\|brief]] |
| Physics | mri-larmor-precession | `remaining-other-mri-larmor-precession-v1.png` | 中 |  | 物理概念向量圖：B₀ 軸、傾斜磁矩與進動軌跡，加三條文字，屬物理參數關係，可改文字加簡圖。 | 1 | [[summary-graphics/briefs/remaining-other-mri-larmor-precession\|brief]] |
| Physics | mri-pulse-sequence-identification | `remaining-other-mri-pulse-sequence-identification-v1.png` | 高 | ✓ | 看圖：SE／FSE／GRE 三條方框箭頭流程（激發→重聚→回波），純流程圖，可直接改 Mermaid。 | 2 | [[summary-graphics/briefs/remaining-other-mri-pulse-sequence-identification\|brief]] |
| Physics | mri-scan-time-parameters | `remaining-other-mri-scan-time-parameters-v1.png` | 高 | ✓ | 看圖：中央為 TR×Ny×NEX÷ETL 公式與時鐘箭頭，四張文字卡加名詞定義，純公式與參數關係。 | 1 | [[summary-graphics/briefs/remaining-other-mri-scan-time-parameters\|brief]] |
| Physics | mri-snr | `remaining-other-mri-snr-v1.png` | 高 |  | 三列對照體素方塊、碼錶、頻寬帶 icon 與取捨文字，屬參數取捨表，插圖為通用符號。 | 3 | [[summary-graphics/briefs/remaining-other-mri-snr\|brief]] |
| Physics | mri-tissue-signal-t1-t2-basics | `remaining-other-mri-tissue-signal-t1-t2-basics-v1.png` | 高 | ✓ | 看圖：2×2 表格（T1/T2 × 脂肪/水），以亮暗水滴標示，資訊本質為對照表，可改 Markdown 表格。 | 1 | [[summary-graphics/briefs/remaining-other-mri-tissue-signal-t1-t2-basics\|brief]] |
| Physics | photoelectric-effect-conditions | `remaining-other-photoelectric-effect-conditions-v1.png` | 中 |  | 簡單原子示意：光子入射、內層電子射出，另三卡說明結合能、吸收邊緣與高 Z，屬物理概念。 | 1 | [[summary-graphics/briefs/remaining-other-photoelectric-effect-conditions\|brief]] |
| Physics | proton-density-mri | `remaining-other-proton-density-mri-v1.png` | 高 |  | 體素方塊內氫點多寡對照，加長 TR／短 TE／PD 三張參數卡，屬物理參數關係。 | 1 | [[summary-graphics/briefs/remaining-other-proton-density-mri\|brief]] |
| Physics | xray-tissue-interactions | `remaining-other-xray-tissue-interactions-v1.png` | 高 | ✓ | 光電效應原子殼層與康普頓散射的射線物理示意，資訊為物理過程與文字標籤。 | 1 | [[summary-graphics/briefs/remaining-other-xray-tissue-interactions\|brief]] |
| Physics | xray-tube-output | `remaining-other-xray-tube-output-v1.png` | 高 |  | mAs 與 kVp 對光子量與能譜影響的能譜曲線圖，屬物理參數關係。 | 1 | [[summary-graphics/briefs/remaining-other-xray-tube-output\|brief]] |
| US | cirrhosis-ultrasound | `abd-cirrhosis-morphology-imaging-v1.png` | 高 | ✓ | 同肝硬化形態圖（已看）：立方體與 icon 表示體積增減，可改清單 | 2 | [[summary-graphics/briefs/abd-cirrhosis-morphology-imaging\|brief]] |
| US | doppler-optimization | `remaining-other-doppler-optimization-v1.png` | 高 | ✓ | 四個旋鈕參數卡加卡通慢流血管，資訊為 PRF、增益、wall filter 取捨，可改表格 | 1 | [[summary-graphics/briefs/remaining-other-doppler-optimization\|brief]] |
| US | doppler-ultrasound-physics | `remaining-other-doppler-ultrasound-physics-v1.png` | 中 |  | 兩條血管與聲束 45°／90° 夾角示意，屬物理參數關係，文字即可表達 | 1 | [[summary-graphics/briefs/remaining-other-doppler-ultrasound-physics\|brief]] |
| US | ultrasound-attenuation | `remaining-other-ultrasound-attenuation-v1.png` | 中 |  | 頻率與穿透深度關係的物理示意，同一深度尺標標高頻、低頻，屬參數關係，未看圖。 | 2 | [[summary-graphics/briefs/remaining-other-ultrasound-attenuation\|brief]] |
| US | ultrasound-fresnel-fraunhofer-zone | `remaining-other-ultrasound-fresnel-fraunhofer-zone-v1.png` | 中 |  | 單一探頭波束先收窄再發散，標近場、焦區、遠場，屬物理參數關係示意，未看圖。 | 1 | [[summary-graphics/briefs/remaining-other-ultrasound-fresnel-fraunhofer-zone\|brief]] |
| US | ultrasound-physics-basics | `remaining-other-ultrasound-physics-basics-v1.png` | 中 |  | 頻率、焦點、TGC、增益四個旋鈕配抽象波形與滑桿示意，屬參數關係圖，未看圖。 | 13 | [[summary-graphics/briefs/remaining-other-ultrasound-physics-basics\|brief]] |
| US | ultrasound-prf-depth | `remaining-other-ultrasound-prf-depth-v1.png` | 高 | ✓ | 淺部與深部脈衝發出、回音返回時間軸比較，加四張文字 icon 卡，屬物理參數關係。 | 1 | [[summary-graphics/briefs/remaining-other-ultrasound-prf-depth\|brief]] |
| US | ultrasound-reflection-scatter | `remaining-other-ultrasound-reflection-scatter-v1.png` | 高 |  | 光滑界面入射角等於反射角與小散射體多方向散射的射線物理圖，屬物理示意。 | 2 | [[summary-graphics/briefs/remaining-other-ultrasound-reflection-scatter\|brief]] |
| US | ultrasound-speed-artifact | `remaining-other-ultrasound-speed-artifact-v1.png` | 中 |  | 慢介質顯示位置偏深、快介質偏淺的深度定位誤差物理示意，可能含超音波畫面，未看圖。 | 1 | [[summary-graphics/briefs/remaining-other-ultrasound-speed-artifact\|brief]] |
| US | ultrasound-tissue-interaction | `remaining-other-ultrasound-reflection-scatter-v1.png` | 高 |  | 光滑界面入射角等於反射角與小散射體多方向散射的射線物理圖，屬物理示意。 | 2 | [[summary-graphics/briefs/remaining-other-ultrasound-tissue-interaction\|brief]] |
| US | ultrasound-transducer-physics | `remaining-other-ultrasound-transducer-physics-v1.png` | 中 |  | 壓電材料發射與接收形變的物理機轉示意，構圖描述僅有標題，未看圖。 | 4 | [[summary-graphics/briefs/remaining-other-ultrasound-transducer-physics\|brief]] |

## 限制

- 預分類不等於臨床核准；B 類即使看過圖未見錯誤，仍須醫師逐張覆核。
- 未看圖者的分類依 prompt 與 brief 推定，實際成圖可能偏離 prompt（尤其神經科與超音波系列）。
- `bowel-wall-us-gut-signature` 引用的 img-hosting 圖（upiD86y）在資產表無本機檔，未能看圖。
- 題目引用數僅計 frontmatter `concepts` 欄位；若題卡 `concepts` 被 Obsidian 改寫或缺欄，引用數會低估。
