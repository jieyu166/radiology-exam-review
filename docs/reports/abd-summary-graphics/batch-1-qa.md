# ABD Batch 1：圖稿與覆核 QA

本批 63 篇全部完成判定：35 張獨立圖、1 篇共用圖（acalculous-cholecystitis 與 acute-cholecystitis），27 篇暫緩。共覆蓋 36 篇概念。

所有圖稿為 AI 生成的教學示意，已逐張讀回文字、訊號方向及可辨識的解剖關係；仍需醫師覆核，全部 publish: false。原概念只讀，未發布或上傳。

## 來源存取與範圍

逐篇文案均記錄 article/chapter 級來源、存取層級及限定。多數為公開搜尋索引擷取的文章摘要／段落，部分官方公開 HTML；未宣稱五平台全文均已閱讀。遇 PMC 驗證頁後以公開索引或出版者頁的可讀內容核對，未將無法讀取的內容當成全文讀取。

暫緩項目逐篇理由在 manifest 與 brief：多器官解剖、技術、分期、管理流程、廣泛病灶譜，或原稿有重要絕對化敘述需先由醫師釐清。圖稿只覆蓋其明示範圍，不取代完整原筆記。

## 靜態驗證

```json
{
  "assigned": 63,
  "status_counts": {
    "hold": 27,
    "generated": 35,
    "shared": 1
  },
  "selected_images": 35,
  "exact_initial_prompts": 35,
  "resolved_wikilinks": 255,
  "question_links": 153,
  "original_sha256_unchanged": 63,
  "errors": 0
}
```

已驗證 PNG 可讀、選定版與 imagegen 原始檔 SHA-256 一致、63 篇原概念雜湊未變、frontmatter、圖片嵌入與所有 wikilink 目標存在。這是檔案與連結查核，未宣稱 Obsidian GUI 逐篇操作測試。

## 每張讀回與修正

- **abdominal-sarcoidosis**：逐字與示意圖讀回：首版肝門漏字，edit1 已修正；4重點與非專一性均保留。肝脾為獨立圖示，非解剖定位圖。
- **acquired-cystic-kidney-disease**：4點讀回正確，保留正常大小或縮小、年數相關而非透析致病；囊腫與實質結節以概念圖區分。
- **acute-appendicitis-imaging**：4點文字與盲端闌尾概念正確；無口徑數值，壓迫圖沒有把闌尾畫成扁平。
- **acute-cholecystitis**：左右膽囊有／無結石清楚，重症背景與共有3徵象、壁增厚非專一均讀回正確。沒有處置指示。
- **acute-hepatitis-us**：4點文字讀回；starry sky明亮分枝為概念圖非US，膽囊水腫與非專一性保留。
- **acute-pancreatitis-ultrasound**：讀回四項文字正確；膽囊及膽管結石、腸氣遮蔽為概念圖，未偽造 US 影像，保留臨床檢驗與限制。
- **acute-pyelonephritis**：楔形低強化方向、條紋狀強化與腎周發炎圖示讀回，4點文字正確；不新增cortical rim sign。
- **adenoma-malignum**：讀回文字與子宮頸位置正確；深部多囊間質及實質區示意清楚，未新增 ADC 閾值或宣稱影像可確診。
- **adenomyosis-mri**：4點讀回，JZ位於內膜腔之外且內膜腔保留；小高訊號灶及收縮陷阱均正確，無厚度量測。
- **adpkd-complications**：出血／感染左右比較與4點文字正確；DWI非專屬與影像重疊警示清楚，不以單徵象確診。
- **adrenal-adenoma**：均質≤10 HU與opposed-phase下降正確；圖示非真實影像。版面將lipid-rich文字重複於器官／細胞兩格，屬排版冗餘，不新增醫療內容；仍待醫師覆核。
- **adrenocortical-carcinoma**：4點讀回；異質腫塊在腎上方、靜脈內延伸以獨立血管圖示，保留可侵犯與可分泌用詞。
- **adult-intussusception**：首版多出空白第五格，edit1已去除；4點、target／sausage與套疊示意正確，保留短暫偶見限定。
- **androgen-insensitivity-syndrome**：首版自行將AR畫成膜上受體，edit1移除為抽象無反應圖示；CAIS限定、46XY、Mullerian殘存及睪丸位置文字正確。
- **anomalous-pancreatobiliary-duct-union**：讀回確認四項文字正確，胰膽管 Y 型匯合位於十二指腸壁外，以概念示意呈現；Oddi 控制、逆流與癌症風險均保留限定，未新增量測。
- **ascites-malignant-imaging**：初版網膜囊圖可能誤認胃內液體，edit1 改單純水滴；讀回四項原文正確，腹膜與固定腸圈示意可辨，保留 CT 不能單靠確診的限制。
- **autoimmune-pancreatitis**：讀回 sausage-like、包膜樣低訊號及延遲強化正確；四點保留徵象不一定齊全與證據整合，未新增硬化性膽管炎分型或治療。
- **bilateral-enlarged-kidneys-ddx**：讀回三欄 PKD、浸潤病灶、兒童周邊皮質結節與底部限定正確；為形態比較，未列全 DDx 或宣稱可單靠影像區分。
- **biliary-atresia**：讀回 infant cholestasis、門脈前方纖維、膽囊異常及不能排除限定正確；纖維位於藍色門脈概念圓前上方，無錯誤量測線。
- **biliary-hamartoma**：初版 CT/T1 點狀病灶偏亮，edit1 修正為暗點；T2 亮點、US comet-tail 及通常正常膽管讀回正確。
- **bladder-injury-ct-cystography**：讀回腹膜內外滲包繞腸圈、腹膜外膀胱周圍與混合型示意一致；逆行性及充分膨脹文字保留，未加入治療建議。
- **bowel-rotational-abnormalities**：初版 DJ junction 與 SMA/SMV 文字錯置，edit1 全部修正；讀回四點正確，概念路徑與 spiral 無左右或旋轉方向斷言。
- **budd-chiari-syndrome**：初版尾狀葉標色不可靠，edit1 移除局部分葉與簡化側枝流出；讀回肝靜脈/IVC 阻塞、不均勻強化、腹水及慢性側枝四點正確。
- **calcified-liver-metastases**：讀回 CRC、mucinous、CT 顯示鈣化及治療後不等於腫瘤消失四點正確；白色鈣化與保留腫瘤細胞概念一致。
- **candida-esophagitis**：讀回四項文案正確，縱向 plaque 與融合 shaggy 概念一致；第五欄僅食道全貌示意，未新增臨床主張。
- **choledochal-cyst**：讀回 Type I 肝外擴張、IVA 肝內外擴張圖文一致，膽囊與擴張膽管分開；MRCP 文案完整，未自增其他分型。
- **chronic-cholecystitis**：四項文字完整；收縮結石、增厚壁及時鐘對應緩慢持續強化，未加陰性排除或硬性急慢性區分。
- **cirrhosis-morphology-imaging**：初版分葉標色與膽囊放大暗示不可靠，edit1 改抽象體積增減及查核圖示；四項形態文字完整，無錯誤尾狀葉定位。
- **colon-volvulus**：讀回乙狀結腸閉鎖腸圈、盲腸可移位、whirl/bird-beak 及腸壁/穿孔四點正確；使用獨立腸圈而非全腹部定位，不將盲腸移位寫成必然。
- **colorectal-cancer-obstruction**：edit1 移除穿過阻塞的箭頭與額外標籤；四項主文完整，transition point 位於腫瘤狹窄處，上游較寬、左側腫瘤位置符合示意。
- **column-of-bertin**：逐字讀回4點正確；皮質與錐體間組織連續、外輪廓平滑。等號為同步表現概念，非真實US或CT。
- **congenital-adrenal-hyperplasia**：edit1 移除放大腎上腺下兩腎的位置/比例暗示，酵素改齒輪圖示；讀回四點正確，皮髓分化與 cerebriform 為彩色示意非 US 訊號。
- **cross-fused-renal-ectopia**：讀回兩腎位於同側且融合、兩集尿系統分開，各自膀胱入口；示意為上位交叉腎輸尿管跨中線，非宣稱最常見分型，通常限定保留。
- **desmoid-tumor**：4點文字正確；低訊號膠原帶、局部侵犯與組織成分差異以概念圖呈現，非真實MRI；保留band sign非專屬。
- **diverticulitis-vs-colon-cancer**：edit1 移除重複漏字條目；讀回發炎憩室、偏心腫瘤肩狀邊緣、淋巴結傾向及兩者重疊限定完整。

## 暫緩清單

- **abdominal-organ-vertebral-levels**：多器官椎體定位解剖表，非單一疾病或常見 DDx；不縮成疾病圖。
- **acute-mesenteric-ischemia**：原筆記將保留強化與可逆、pneumatosis與不可逆過度直接對應，且混合處置；需先醫師重整分型與腸活性判斷，暫不生成可能誤導急症決策的圖。
- **adnexal-tumor-claw-sign**：跨器官起源判定徵象與技術；需要保留多平面解剖及陷阱，不宜濃縮成單一病圖。
- **adpkd-diagnostic-criteria**：年齡、家族史與不同基因型的診斷／排除門檻交織，屬診斷標準表；保留完整筆記覆核。
- **adrenal-imaging**：多病灶、內分泌表現與技術混合，部分舊比例需覆核；本批另做 adrenal-adenoma 與 ACC，不能宣稱覆蓋全篇。
- **adrenal-incidentaloma-washout**：涉及 incidentaloma 風險分層、washout 技術及處置，單用門檻易誤將 pheochromocytoma 等判為 adenoma；不製作脫離情境的門檻圖。
- **adrenal-lesions**：多疾病綜合與重複影像技術內容，非精簡單一疾病；另有 adenoma／ACC 圖但未覆蓋本篇全部範圍。
- **appendix-anatomy**：闌尾解剖、位置及淋巴引流，非疾病或 DDx。
- **bclc-hcc**：分期、肝功能、體能與治療選擇交織；須核對現行完整版本，不適合本次單病影像圖。
- **bladder-cancer-ajcc8-staging**：AJCC 分期表需完整保留 T/N/M 層次；非本次影像疾病摘要範圍。
- **bosniak-classification**：Bosniak 版本、壁／分隔厚度、結節定義與追蹤交織，不截取少數門檻以免誤分類。
- **bowel-wall-layers**：正常腸壁解剖層次，非疾病或 DDx。
- **bowel-wall-us-gut-signature**：正常US五層與組織界面技術，非疾病或 DDx。
- **cervical-cancer-staging**：癌症分期、多器官侵犯與淋巴結判定，須完整版本覆核；不濃縮成少數影像徵象。
- **ceus-liver-nodule-patterns**：CEUS 多期判讀與 LI-RADS 適用族群交織，原稿概括所有背景需修正；不能只以 washout 做無條件良惡性圖。
- **ceus-microbubble-agents**：藥劑、成分與技術範圍，非單一疾病或 DDx。
- **chemical-shift-artifact**：MRI 物理與偽影技術，非疾病或 DDx。
- **chemical-shift-mri**：MRI 技術與跨器官應用，非疾病或 DDx。
- **cholangiocarcinoma-precursors**：BilIN／IPNB 前驅病變分類與最常見敘述須先釐清；本輪不把未核實優先次序畫入圖。
- **cirrhotic-liver-nodules**：再生、異生、早期HCC跨病理連續光譜與多模態分期，資訊量超過本次4–6點圖的安全範圍。
- **colorectal-cancer-screening**：依年代、國家與風險分層的篩檢指南，不是疾病影像摘要。
- **congenital-hydronephrosis**：產前／產後 UTD、UTI、VUR、追蹤與介入條件混合；需完整年齡風險分層，不做簡化處置圖。
- **contrast-enhanced-ultrasound**：對比劑物理、技術與適應症，非疾病／DDx。
- **contrast-induced-aki**：CA-AKI／CI-AKI 因果、腎功能門檻、給藥及預防處置複雜，須完整指南版本覆核。
- **contrast-media-safety**：孕哺、腎功能、過敏與年代指南混合；少數要點圖易造成不完整用藥建議。
- **ct-urography**：多期掃描與 split-bolus 協定，屬技術而非疾病／DDx。
- **double-contrast-barium-study**：雙重對比原理與操作技術，非單一疾病／DDx。

## 重製

每張初始 prompt：`abd-<slug>-imagegen-prompt.txt`；需要修圖者另存 `abd-<slug>-imagegen-edit1.txt`。選定原始 imagegen 路徑及 QA 記錄在 `batch-1-content.json`。只將已接受版本放入 manifest.image；拒收初版未嵌入圖庫。
