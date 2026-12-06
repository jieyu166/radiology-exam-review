# 新增 NR 13 篇：圖中文字來源讀回與圖稿 QA

日期：2026-09-06。使用內建 imagegen，13 張選用圖，0 篇 hold。所有內容仍待醫師覆核，publish: false。

本輪只查核圖上的四至五個辨識重點，不代表原概念整篇或五個平台均完成研究。多數 PMC 頁面直接開啟有 CAPTCHA；以下明記「索引全文／圖說」者，依本輪搜尋工具實際傳回的出版者文章文字讀回，並未宣稱已打開全文。GeneReviews 與 germinoma 的 Frontiers 頁面可直接讀取。沒有下載 PDF、登入或修改原 concept。

每張初始 prompt 存在本目錄的 `<slug>-imagegen-prompt.txt`；局部修正與選版理由另見 [[finish24-edit-log]]。

## adrenoleukodystrophy

覆核稿：[[summary-graphics/briefs/adrenoleukodystrophy]]

選用：`vault/summary-graphics/images/adrenoleukodystrophy-v1.png`

文字五點一致；T2後部對稱白質與T1+C周邊強化分框呈現，均標概念示意；仍待醫師核對。

### 圖中文字

- X-linked；ABCD1 致病變異，VLCFA 升高。
- 男童出現行為、認知或學業退步。
- 兒童腦型常呈頂枕深部白質對稱 T2/FLAIR 高訊號。
- 早期可累及胼胝體壓部。
- 病灶周邊強化提示活動性發炎／脫髓鞘。

### 本輪讀回來源

- GeneReviews. X-Linked Adrenoleukodystrophy. https://www.ncbi.nlm.nih.gov/books/NBK1315/ （本輪可讀 HTML Table 1 與 neuroimaging 段落；支援第 1–5 點）
- Differentiating Incidental From Pathologic Brain MRI Findings in Asymptomatic Boys With X-Linked Adrenoleukodystrophy: A Multicenter Study. https://pubmed.ncbi.nlm.nih.gov/41160796/ （本輪可讀摘要與圖說，支援第 3–5 點；保留『常』『可』以涵蓋其他起始位置）

## cerebral-amyloid-angiopathy

覆核稿：[[summary-graphics/briefs/cerebral-amyloid-angiopathy]]

選用：`vault/summary-graphics/images/cerebral-amyloid-angiopathy-v2.png`

五點文字一致，CAA皮質皮質下對比深部核團；v2移除不合理中線黑點，保留基底核示意。

### 圖中文字

- 老年人常見，出血偏腦葉／皮質－皮質下。
- GRE/T2* 或 SWI 偵測微出血與 hemosiderin。
- Strictly lobar 微出血分布支持 CAA。
- Cortical superficial siderosis：大腦凸面表層含鐵沉積。
- 深部基底核、視丘或腦橋出血，較支持高血壓性小血管病。

### 本輪讀回來源

- Jensen-Kondering U, et al. Neuroradiological Findings in Cerebral Amyloid Angiopathy with a Particular Consideration of the Boston Criteria 2.0: An Imaging Review. Biomolecules. 2024;14:1459. DOI 10.3390/biom14111459. https://pmc.ncbi.nlm.nih.gov/articles/PMC11592298/ （本輪讀搜尋索引之全文段落；直接 open 遇驗證頁。支援出血位置與 MRI 標記；非逐項 Boston 診斷流程）
- Frequency of deep-seated cerebral microbleeds in patients with lobar hemorrhages and histopathological evidence for cerebral amyloid angiopathy. Front Neurol. 2023. DOI 10.3389/fneur.2023.1146737. https://www.frontiersin.org/journals/neurology/articles/10.3389/fneur.2023.1146737/full （本輪讀索引摘要；深部出血不能作病理 CAA 絕對排除，因此圖用『較支持』）

## clippers

覆核稿：[[summary-graphics/briefs/clippers]]

選用：`vault/summary-graphics/images/clippers-v1.png`

文字四點一致，橋腦及小腦腳點狀曲線狀強化示意，沒有額外處置或診斷閾值。

### 圖中文字

- 發炎以橋腦與鄰近後腦為主，亦可延伸幕上。
- 點狀、曲線狀 peppering enhancement。
- 典型無明顯佔位效應。
- 沒有特異性血清或 CSF 標記；須排除替代診斷。

### 本輪讀回來源

- Dudesek A, et al. CLIPPERS: chronic lymphocytic inflammation with pontine perivascular enhancement responsive to steroids. Clin Exp Immunol. 2014;175:385–396. DOI 10.1111/cei.12204. https://pmc.ncbi.nlm.nih.gov/articles/PMC3927899/ （本輪讀搜尋索引之全文 introduction、Table 3、laboratory、conclusion；支援第 1–4 點）
- Tobin WO, et al. Diagnostic criteria for CLIPPERS. Brain. 2017;140:2415–2425. DOI 10.1093/brain/awx200. https://academic.oup.com/brain/article/140/9/2415/4096699 （本輪可讀索引摘要與診斷段落；直接 open 失敗；刪原候選水腫與出血句，避免本輪證據不足）

## cns-germinoma

覆核稿：[[summary-graphics/briefs/cns-germinoma]]

選用：`vault/summary-graphics/images/cns-germinoma-v1.png`

五點文字一致；均勻強化限定松果體型，DWI亮／ADC低分框，bifocal為可能而非必有，所有影像均為生成示意。

### 圖中文字

- 好發兒童與青年。
- 中線好發：松果體區、鞍上；可見 bifocal 病灶。
- 松果體型可包覆鈣化：engulfed calcification。
- 實質部分可擴散受限，ADC 偏低。
- 松果體型通常顯著、相對均勻強化。

### 本輪讀回來源

- Yang M, et al. Update on MRI in pediatric intracranial germ cell tumors—The clinical and radiological features. Front Pediatr. 2023;11:1141397. DOI 10.3389/fped.2023.1141397. https://www.frontiersin.org/journals/pediatrics/articles/10.3389/fped.2023.1141397/full （本輪可讀 HTML 正文及表格，支援第 1–5 點；原 brief 誤列 Liang，於新增引用更正作者。均勻強化限定松果體型，鞍上可不均）

## corpus-callosum-agenesis-signs

覆核稿：[[summary-graphics/briefs/corpus-callosum-agenesis-signs]]

選用：`vault/summary-graphics/images/corpus-callosum-agenesis-signs-v1.png`

五點影像文字正確，平行側腦室與枕角擴大、冠狀上翹額角分框；無把molar tooth混入。

### 圖中文字

- 軸位：側腦室平行、分離。
- Racing car：平行側腦室與外移額角。
- 冠狀位：上翹分離額角，呈 moose head。
- 可見高位第三腦室。
- Colpocephaly：枕角／三角區不成比例擴大。

### 本輪讀回來源

- Classical Imaging in Callosal Agenesis. J Pediatr Neurosci. 2018. https://pmc.ncbi.nlm.nih.gov/articles/PMC5982481/ （本輪讀索引正文與圖說，支援 racing car／moose head；不沿用將高位第三腦室當 racing car 定義的原句）
- Congenital and Acquired Abnormalities of the Corpus Callosum: A Pictorial Essay. 2013. https://pmc.ncbi.nlm.nih.gov/articles/PMC3763572/ （本輪讀索引全文 developmental abnormalities 節，支援第 1–5 點；刪不相干的 molar tooth 比較）

## ependymoma

覆核稿：[[summary-graphics/briefs/ependymoma]]

選用：`vault/summary-graphics/images/ependymoma-v2.png`

文字五點一致；v2去除錯誤腦室背景，改用清楚Luschka至CPA及Magendie向下的延伸路徑圖，未新增型態。

### 圖中文字

- 兒童後顱窩型常起自第四腦室底。
- 可經 Magendie 孔向下延伸。
- 可經 Luschka 孔延伸至 CPA：plastic growth。
- T1 通常低、T2 通常高且不均；可鈣化或出血。
- 強化不均勻，可強弱相間。

### 本輪讀回來源

- Yuh EL, et al. Imaging of ependymomas: MRI and CT. Childs Nerv Syst. 2009. https://pmc.ncbi.nlm.nih.gov/articles/PMC2744772/ （本輪讀索引全文與 Fig. 1–4，支援第 2–5 點）
- EANO guidelines for the diagnosis and treatment of ependymal tumors. Neuro Oncol. 2018. https://pmc.ncbi.nlm.nih.gov/articles/PMC5909649/ （本輪讀索引影像段落，支援第四腦室底與異質強化；不將古老分級／亞型放入圖）

## gbm

覆核稿：[[summary-graphics/briefs/gbm]]

選用：`vault/summary-graphics/images/gbm-v2.png`

文字四點一致；v2將跨中線腫瘤移至額角前方的胼胝體膝部與雙側額葉白質，避免原圖錯跨深灰質／腦室。

### 圖中文字

- 不規則厚壁環狀強化。
- 中央壞死；可伴腫瘤內出血。
- 瘤周 FLAIR 異常可同時含水腫與非強化浸潤。
- 可沿胼胝體跨中線，呈 butterfly pattern。

### 本輪讀回來源

- Case-Based Review: newly diagnosed glioblastoma. Neurooncol Pract. 2015. https://pmc.ncbi.nlm.nih.gov/articles/PMC6668273/ （本輪讀索引全文 imaging 段落，支援厚壁壞死與瘤周浸潤）
- Glioblastoma Multiforme and Anaplastic Astrocytoma. Holland-Frei Cancer Medicine. https://www.ncbi.nlm.nih.gov/books/NBK12526/ （本輪可讀影像段落，支援出血與胼胝體跨中線；僅採穩定形態，不採舊分子分類）

## glomus-jugulare

覆核稿：[[summary-graphics/briefs/glomus-jugulare]]

選用：`vault/summary-graphics/images/glomus-jugulare-v1.png`

五點文案一致；局部骨破壞與salt-and-pepper視覺化，均為生成示意，細部顱底定位仍須醫師覆核。

### 圖中文字

- 以頸靜脈孔為中心的富血管腫瘤。
- CT：moth-eaten 侵蝕性骨破壞。
- MRI：salt-and-pepper 外觀。
- Flow voids 與強烈強化反映富血管。
- 可有搏動性耳鳴或聽損。

### 本輪讀回來源

- Thelen J, Bhatt AA. Multimodality imaging of paragangliomas of the head and neck. Insights Imaging. 2019. https://pmc.ncbi.nlm.nih.gov/articles/PMC6399371/ （本輪讀索引全文 jugular paraganglioma 段落；支援第 1、2、5 點）
- Pegge SAH, et al. Pulsatile Tinnitus: Differential Diagnosis and Radiological Work-Up. Curr Radiol Rep. 2017. https://pmc.ncbi.nlm.nih.gov/articles/PMC5263210/ （本輪讀索引全文及 Fig. 5，支援第 1–5 點；移除未在本輪讀到的後組顱神經症狀，避免過量）

## hemangioblastoma

覆核稿：[[summary-graphics/briefs/hemangioblastoma]]

選用：`vault/summary-graphics/images/hemangioblastoma-v3.png`

五點文案一致；v1/v2壁結節未接觸表面且箭頭偏移，v3改局部結構示意，結節位囊壁並接觸pial弧線，箭頭指向正確。

### 圖中文字

- 成人小腦半球為典型位置。
- 經典型態：cyst with mural nodule。
- 壁結節接觸 pial surface，強烈強化。
- 典型囊壁不強化；結節旁可有 flow voids。
- 年輕或多發病灶須考慮 VHL 關聯。

### 本輪讀回來源

- Advanced magnetic resonance imaging findings of cerebellar hemangioblastomas: A report of three cases and a literature review. 2022. https://pmc.ncbi.nlm.nih.gov/articles/PMC8902200/ （本輪讀索引正文與三例圖說，支援第 1–4 點；囊壁不強化保留『典型』，原文另有少見強化囊壁）
- Hemangioblastoma and von Hippel-Lindau disease: genetic background, spectrum of disease, and neurosurgical treatment. 2020. https://pmc.ncbi.nlm.nih.gov/articles/PMC7575510/ （本輪讀索引全文 MRI 段與 Fig. 3–4，支援 pial contact 與 VHL）
- Ordookhanian C, et al. Management Strategies and Outcomes for VHL-related Craniospinal Hemangioblastomas. J Kidney Cancer VHL. 2017;4:37–44. https://pmc.ncbi.nlm.nih.gov/articles/PMC5573741/ （本輪讀索引摘要與 radiographic diagnosis，支援年輕、多發的 VHL 關聯）

## lipomyelomeningocele

覆核稿：[[summary-graphics/briefs/lipomyelomeningocele]]

選用：`vault/summary-graphics/images/lipomyelomeningocele-v2.png`

v1交界面位置錯誤已淘汰；v2以幾何示意清楚比較左管外與右管內，CSF擴大與第3點放左欄，文字四點正確。

### 圖中文字

- 脂肪瘤附著於 neural placode 背側。
- Lipomyelomeningocele：placode–lipoma 交界在脊椎管外。
- 蛛網膜下腔擴大，將交界面推出管外。
- Lipomyelocele：交界面位於脊椎管內。

### 本輪讀回來源

- Surgical management of lipomyelomeningocele in children: Challenges and considerations. Surg Neurol Int. 2017. https://pmc.ncbi.nlm.nih.gov/articles/PMC5421405/ （本輪讀索引正文，支援背側脂肪瘤、管外界面及與 lipomyelocele 管內界面之區別）
- Spinal dysraphism illustrated; Embroyology revisited. Indian J Radiol Imaging. 2017. https://pmc.ncbi.nlm.nih.gov/articles/PMC5761168/ （本輪讀索引全文與 lipomyelomeningocele 圖說，支援蛛網膜下腔擴張及界面外移）

## methanol-toxicity

覆核稿：[[summary-graphics/briefs/methanol-toxicity]]

選用：`vault/summary-graphics/images/methanol-toxicity-v1.png`

四條文字正確；雙側外側殼核示意與視覺障礙相符；保留影像非專一及病史檢驗限制。

### 圖中文字

- 臨床可有視覺障礙，嚴重可至失明。
- 典型為雙側殼核病灶，可見出血性壞死。
- 亦可累及皮質下白質或視神經。
- 影像並非專一，須結合中毒病史與檢驗。

### 本輪讀回來源

- Blanco M, et al. CT and MR Imaging Findings in Methanol Intoxication. AJNR. 2006;27:452–454. https://pmc.ncbi.nlm.nih.gov/articles/PMC8148792/ （本輪讀索引全文，支援視覺症狀、雙側殼核、白質與視神經，且明確說明殼核壞死不具專一性；刪候選之視交叉與過度概括機轉句）
- Kuteifan K, et al. Necrosis and haemorrhage of the putamen in methanol poisoning shown on MRI. Neuroradiology. 1998;40:158–160. DOI 10.1007/s002340050558. https://pubmed.ncbi.nlm.nih.gov/9561519/ （本輪可讀摘要，支援雙側殼核出血性壞死與深部白質水腫）

## mucopolysaccharidosis-imaging

覆核稿：[[summary-graphics/briefs/mucopolysaccharidosis-imaging]]

選用：`vault/summary-graphics/images/mucopolysaccharidosis-imaging-v1.png`

四條文字正確；腦內擴大 PVS、增厚硬腦膜壓迫脊髓與前側椎體 beaking 示意相符；不宣稱特定亞型。

### 圖中文字

- 可見 macrocephaly。
- 擴大的 perivascular spaces 呈 cribriform pattern。
- 硬腦膜增厚，可造成脊髓壓迫。
- 脊椎可見 anterior vertebral body beaking。

### 本輪讀回來源

- Zafeiriou DI, Batzios SP. Brain and Spinal MR Imaging Findings in Mucopolysaccharidoses: A Review. AJNR. 2013;34:5–13. DOI 10.3174/ajnr.A2832. https://pmc.ncbi.nlm.nih.gov/articles/PMC7966323/ （本輪讀索引全文與圖說，支援 cribriform PVS 與硬腦膜增厚壓迫；不沿用該舊文把所有 PVS 的 FLAIR 訊號比成CSF之可能混淆句）
- Imaging findings of mucopolysaccharidoses: a pictorial review. Insights Imaging. 2013. https://pmc.ncbi.nlm.nih.gov/articles/PMC3731470/ （本輪讀索引全文 brain/spine 與 Fig. 4–5，支援 macrocephaly 與 anterior beaking）

## pres

覆核稿：[[summary-graphics/briefs/pres]]

選用：`vault/summary-graphics/images/pres-v1.png`

頂枕皮質下對稱 FLAIR 高訊號位置、前後方向與五條文字正確；血管源性水腫示意為細胞間水分；保留通常無限制擴散及不能由名稱判預後。

### 圖中文字

- 典型為 parieto-occipital 對稱 T2/FLAIR 高訊號。
- 以 vasogenic edema 為主，通常無擴散受限。
- 可見於子癇前症／子癇或產後。
- 亦與腎病、免疫抑制或藥物毒性相關。
- 多可逆，但不能只由名稱判定預後。

### 本輪讀回來源

- Posterior Reversible Encephalopathy Syndrome: Clinical Features and Outcome. Front Neurol. 2020. https://pmc.ncbi.nlm.nih.gov/articles/PMC7034490/ （本輪讀索引全文 risk factors/imaging 段落，支援後部 vasogenic edema 與相關背景）
- Posterior reversible encephalopathy in the intensive care unit. Intensive Care Med. 2017. https://pubmed.ncbi.nlm.nih.gov/28190431/ （本輪可讀摘要，支援雙側頂枕型態、子癇／腎病／藥物背景，並指出可有不可逆損害）
- Cerebrovascular Disease in the Setting of Posterior Reversible Encephalopathy Syndrome. Front Neurol. 2021. https://pmc.ncbi.nlm.nih.gov/articles/PMC8635685/ （本輪讀索引正文，支援少數出現擴散受限，故圖用通常而非必然；不列敏感性或預後比例）
