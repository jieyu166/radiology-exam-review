"""Reproducible local-source triage; no source concepts are edited."""
import json, re, hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[3]
rows=json.loads((ROOT/'docs/reports/nr-summary-graphics/eligibility.json').read_text(encoding='utf-8'))['notes']
rows=[r for r in rows if r['decision']=='需先核實來源']
# Manually selected, conservative statements, with the original note's reference numbers.
drafts={
'adrenoleukodystrophy':('X-linked ALD：兒童腦型','只畫兒童腦型；不納入三區 DWI、Loes／HSCT 閾值及表型嚴重度排序。',[
'X-linked；ABCD1 突變，VLCFA 升高。[^1][^2]', '男童出現行為或學業退步，考慮 childhood cerebral ALD。[^2][^3][^10]', '典型為頂枕／peritrigonal 深部白質對稱 T2/FLAIR 高訊號。[^2][^3]', '早期可累及胼胝體壓部，呈後部優勢分布。[^2][^3][^10]', '周邊強化提示活動性發炎／脫髓鞘。[^3][^5][^10]']),
'cerebral-amyloid-angiopathy':('CAA：出血分布','只呈現出血標記；避開原文 cSS 幕下敘述、Boston 效能數字與診斷閾值。',[
'常見於老年人，出血偏腦葉／皮質－皮質下。[^1][^6]', 'SWI 或 GRE/T2* 用於偵測微出血與 hemosiderin。[^2]', 'Strictly lobar 微出血分布支持 CAA；後部優勢是傾向，並非必要。[^2][^3][^8]', 'cSS：沿腦溝／腦回的曲線狀磁敏感低訊號。[^2]', '深部基底核、視丘或腦橋出血分布較支持高血壓性小血管病。[^3]']),
'cholesterol-granuloma-petrous-apex':('Petrous apex cholesterol granuloma','避開最常見排行、治療與復發率；保留 MRI 訊號與 DWI 鑑別。',[
'膽固醇結晶引發異物巨細胞反應。[^1][^2]', '岩尖病灶：T1、T2 皆高訊號。[^1][^2]', 'FLAIR 不衰減；脂肪抑制後仍高訊號。[^1][^2]', '典型無中央強化。[^1][^2]', '典型不擴散受限；DWI 受限較提示 cholesteatoma／epidermoid。[^1][^2]']),
'clippers':('CLIPPERS','可濃縮橋腦 peppering 型態；診斷保持排除性，不畫類固醇診斷試驗或療程。',[
'以橋腦為主的慢性淋巴球性發炎，亦可侵犯幕上。[^1]', '點狀、曲線狀 peppering enhancement。[^1]', '典型僅極少血管源性水腫，無明顯佔位效應。[^2]', '出血不是典型表現。[^2]', '沒有特異性血清或 CSF 標記；須整合臨床並排除替代診斷。[^1][^3]']),
'cns-germinoma':('CNS germinoma：位置與 MRI','避開分期處置、精確比例與不同部位性別排序。',[
'好發兒童與青年。[^1][^2]', '中線位置：松果體區、鞍上／神經垂體；可同時出現 bifocal 病灶。[^2]', '松果體型可包覆既有鈣化：engulfed calcification。[^1][^3]', '實質部分可擴散受限、ADC 偏低。[^1][^2][^4]', '通常顯著、相對均勻強化。[^1][^2][^4]']),
'corpus-callosum-agenesis-signs':('Corpus callosum agenesis：三個影像徵象','避開孕週損傷的單一病因敘述；圖只比較軸位、冠狀位與枕角。',[
'軸位：側腦室額角與體部平行外移。[^1][^2]', 'Racing car：平行側腦室＋高位第三腦室。[^1][^2]', 'Moose head：冠狀位上翹分離額角＋高位第三腦室。[^1]', 'Colpocephaly：枕角／三角區不成比例擴大。[^1][^2]', 'Molar tooth sign 屬 Joubert 相關疾病，不是 ACC 徵象。[^3]']),
'cpa-masses':('CPA masses：常見三者','限 VS、meningioma、epidermoid；不加入灌注絕對判別與罕見病灶。',[
'先看強化、IAC 中心性、硬膜基底與 DWI。[^1][^3]', 'Vestibular schwannoma：IAC 為中心、可呈 ice-cream-cone、強烈強化。[^1][^6]', 'Meningioma：硬膜基底、dural tail、可鈣化。[^1][^6]', 'Epidermoid：近 CSF 訊號、DWI 受限、FLAIR 不完全抑制。[^1][^6]', 'Epidermoid 可沿腦池鑽縫、包繞血管神經。[^1][^6]']),
'ependymoma':('第四腦室 ependymoma','限兒童後顱窩典型影像，避免泛化所有分子亞型。',[
'兒童後顱窩病灶常起自第四腦室底。[^1]', '可經 Magendie 孔延伸至 cisterna magna。[^1]', '可經 Luschka 孔延伸至 CPA：plastic growth。[^1]', 'T1 低、T2 高且不均；可鈣化或出血。[^1]', '強化不均勻，可強弱相間。[^1]']),
'gbm':('Glioblastoma：典型 MRI','只保留未治療腫瘤形態；避開分子升級、治療追蹤與 rCBV cut-off。',[
'白質中心、不規則厚壁環狀強化。[^1][^2]', '中央壞死；可伴腫瘤內出血。[^1]', '瘤周 FLAIR 異常不只水腫，也可含非強化浸潤。[^3]', '可沿胼胝體跨中線，呈 butterfly pattern。[^2]', '實質部可 ADC 偏低；中央壞死區 ADC 較高。[^3][^4]']),
'glomus-jugulare':('Jugular paraganglioma','不使用惡性轉化百分比或術前栓塞建議。',[
'以頸靜脈孔為中心的富血管腫瘤。[^1]', 'CT：moth-eaten 侵蝕性骨破壞。[^1]', 'MRI：salt-and-pepper 外觀。[^1]', 'Flow voids 與強烈強化反映富血管。[^1]', '可有搏動性耳鳴、聽損及後組顱神經症狀。[^1]']),
'hemangioblastoma':('Hemangioblastoma：囊與壁結節','不列互有疑義的型態比例、VHL 診斷門檻與篩檢處置；典型並非唯一型態。',[
'成人小腦半球為典型位置。[^1][^2][^5]', '經典型態：cyst with mural nodule。[^1][^2]', '壁結節緊貼 pial surface，強烈強化。[^1][^2]', '典型囊壁不強化；結節旁可有 flow voids。[^1][^2]', '年輕或多發病灶須考慮 VHL 關聯。[^2][^4]']),
'hemichorea-hemiballism':('Diabetic striatopathy','不畫病理機轉定論；由糖尿病與單側紋狀體訊號濃縮。',[
'常與非酮性高血糖相關。[^1]', '通常單側尾狀核／殼核受累。[^1]', '影像病灶位於不自主運動症狀的對側。[^1]', '未增強 CT 高密度；T1WI 高訊號。[^1]']),
'intraventricular-tumors':('腦室內腫瘤：年齡與位置 DDx','四者同軸比較；不列舊比例或以年齡直接確診。',[
'Subependymoma：中年男性、常偶發；第四腦室常見。[^1]', 'Ependymoma：較常見於年輕族群。[^1]', 'Central neurocytoma：年輕成人、側腦室，可鈣化。[^1]', 'Choroid plexus tumor：兒童偏側腦室，成人較偏第四腦室。[^1]']),
'lipomyelomeningocele':('Lipomyelomeningocele vs lipomyelocele','限 placode–lipoma 界面定位；避開最常見型態與合併症排行。',[
'脂肪瘤附著於 neural placode 背側。[^1]', 'Lipomyelomeningocele：placode–lipoma 交界在脊椎管外。[^1]', '其蛛網膜下腔擴大，將交界面推出管外。[^1]', 'Lipomyelocele：交界面位於脊椎管內。[^1]']),
'methanol-toxicity':('Methanol toxicity','不列解毒處置；聚焦殼核與視覺病史，出血並非必有。',[
'臨床可有視覺障礙，嚴重可至失明。[^1][^2]', '典型為雙側殼核病灶，可見出血性壞死。[^1][^2]', '亦可累及皮質下白質、視神經或視交叉。[^2]', 'Formic acid 代謝毒性與視網膜、基底核損傷相關。[^1][^2]']),
'mucopolysaccharidosis-imaging':('MPS：神經影像與脊椎','不納入亞型嚴重度排行；保留四個可視化表現。',[
'可見 macrocephaly。[^1]', '擴大的 perivascular spaces 呈 cribriform pattern。[^1]', '硬腦膜增厚，可造成脊髓壓迫。[^1]', '脊椎可見 anterior vertebral body beaking。[^1]']),
'multinodular-vacuolating-neuronal-tumor':('MVNT：皮質下泡泡群','避開免疫染色全面陰性與不需追蹤斷語；影像可獨立成圖。',[
'一叢邊界清楚的 T2 高訊號泡泡。[^1][^2]', '主要位於皮質下白質，可延伸至覆蓋皮質。[^1][^2]', '通常不強化。[^1][^2]', '多為偶然發現，臨床惰性、可多年穩定。[^2]']),
'normal-pressure-hydrocephalus':('NPH：DESH 影像組合','避開壓力硬閾值、治療反應率及單一影像即確診；只示範組合。',[
'臨床：步態／平衡障礙、尿失禁、認知障礙。[^1]', '腦室擴大；Evans index >0.3 是常用量測線索。[^1][^2]', 'Sylvian fissures／insular cisterns 擴大。[^1][^2]', '高凸面與內側腦溝擁擠。[^1][^2]', 'DESH：腦室大＋Sylvian 大＋凸面擁擠，支持診斷。[^1]']),
'perimesencephalic-sah':('Perimesencephalic SAH pattern','只畫出血分布；不由型態定義成非動脈瘤性，不列免做 DSA 條件。',[
'早期 CT：出血中心在 interpeduncular／prepontine 池。[^1][^4]', '可延伸至 ambient、quadrigeminal 或近端 Sylvian 腦池。[^1][^4]', '大量 IVH 或遠端 Sylvian／前縱裂填滿偏非典型。[^1][^4]', '數天後血液再分布可使型態誤導。[^4][^6]', '型態不能單獨確診良性，須以血管影像排除動脈瘤。[^4][^5]']),
'pres':('PRES：典型影像與背景','機轉改為水腫表現，不把高血壓設為必要條件；不含糖尿病排除題。',[
'典型為 parieto-occipital 對稱 T2/FLAIR 高訊號。[^1]', '以 vasogenic edema 為主，DWI 多不受限。[^1]', '可見於子癇前症／子癇或產後。[^1]', '亦與腎病、免疫抑制或藥物毒性相關。[^1]', '多可逆，但不能只由名稱判定預後。[^1]']),
'rhombencephalosynapsis':('Rhombencephalosynapsis','不列精確胚胎損傷孕日；聚焦小腦融合。',[
'小腦蚓部缺失或發育不全。[^1][^2]', '兩側小腦半球在中線連續融合。[^1][^2]', '可伴齒狀核與上小腦腳融合。[^1][^2]', '可伴導水管狹窄及腦室擴大。[^1][^2]', '臨床可有共濟失調、異常眼動或頭部搖擺。[^2]']),
'spinal-avm':('Spinal dural AVF：MRI 線索','從廣泛四型筆記切出 SDAVF；不畫四型分類與 missing-piece 盛行率。',[
'年長男性、進行性脊髓症狀是常見背景。[^4][^5]', '靜脈高壓造成長節段中央 T2 高訊號與脊髓腫脹。[^4][^6]', '常累及下胸髓與圓錐。[^4][^6]', '脊髓表面迂曲 flow voids 提示擴張引流靜脈。[^4][^6]', 'Flow void 缺如不能排除；選擇性脊髓 DSA 用於確認與定位。[^4][^8]']),
'sturge-weber-syndrome':('Sturge–Weber：顱內表現','不沿用上矢狀竇常不顯影的廣泛斷言；保留典型形態與引流方向。',[
'軟腦膜靜脈血管畸形。[^1]', '淺層皮質靜脈引流異常，深部髓質／室管膜下靜脈代償。[^1][^4][^5]', 'CT 可見 tram-track 迴旋狀鈣化。[^1]', '患側腦萎縮、脈絡叢增大。[^1]', '可見軟腦膜強化。[^1]']),
'subacute-combined-degeneration':('Subacute combined degeneration','不列正常 CBC 比率與起始胸段硬規則；N2O 相關症狀仍需臨床檢驗。',[
'後索對稱雙側 T2 高訊號。[^1][^2][^3]', '軸位 inverted V／inverted rabbit ears。[^1][^2][^3]', '可延伸至外側柱，形成 combined involvement。[^1][^2][^3]', '通常無或僅輕微強化。[^1][^3]', 'N2O 使 B12 失活；銅缺乏可有近似影像。[^1][^3]']),
'subdural-empyema':('Subdural empyema','剔除各年齡比例與比較盛行率；形態＋DWI＋感染背景足夠成圖。',[
'新月形硬膜下積液，形狀可與慢性 SDH 相似。[^1][^2]', '膿液典型 DWI 高訊號、擴散受限。[^2]', '需結合強化、DWI 與臨床感染背景鑑別。[^1][^2]', '嬰幼兒常與細菌性腦膜炎相關。[^1][^2]', '大兒童與成人常與副鼻竇、耳源感染或術後背景相關。[^1][^2]']),
'superficial-siderosis':('Superficial siderosis','區分 classic 與 cortical 型；不列精確症狀比例或 microglia 髓鞘機轉。',[
'反覆出血可使腦表面 hemosiderin 沉積。[^1]', 'GRE／SWI 可見沿表面包覆的低訊號黑線。[^1]', 'Classic 型偏小腦、腦幹、顱神經及脊髓。[^1]', 'Classic 型常有感音性聽損與小腦性共濟失調。[^1]', 'Cortical 型偏大腦凸面腦溝，常與 CAA 相關。[^1]']),
'takayasu-arteritis':('Takayasu arteritis','不含 Hata 分型與流行病學精確比例；單一疾病血管後果可成圖。',[
'肉芽腫性大血管炎，好發年輕女性。[^1][^2]', '侵犯主動脈及主要分支，亦可累及肺動脈。[^1][^2]', '纖維化可形成狹窄或閉塞。[^1]', '血管壁破壞可形成動脈瘤。[^1][^2]']),
'temporal-bone-inflammatory':('外耳道病灶：常見 DDx','原四欄辨識資訊不等量；使用已有形態與背景，不添無來源特異性。',[
'Keratosis obturans：較年輕、EAC 角質碎片堆積，可雙側。[^1]', 'EAC cholesteatoma：軟組織密度合併局部骨侵蝕。[^1]', 'Necrotizing otitis externa：老年、糖尿病或免疫低下背景。[^1]', 'EAC carcinoma：不規則軟組織腫塊伴骨侵蝕。[^1]']),
'tuberous-sclerosis':('TSC：中樞神經影像','只呈現 CNS 四個結構；不畫跨器官盛行率與非 TSC 排除題。',[
'臨床可有發展遲緩、癲癇與皮膚病灶。[^1]', '室管膜下結節 SEN：沿側腦室分布，常鈣化。[^1]', 'Cortical tubers：皮質結節。[^1]', '白質可見放射狀移行線。[^1]', '可伴 subependymal giant cell astrocytoma（SEGA）。[^1]']),
'vertebrobasilar-dolichoectasia':('Vertebrobasilar dolichoectasia','不列 giant 閾值與缺血百分比；清楚區分形態和可能併發症。',[
'椎基底動脈擴張、延長與迂曲。[^1][^2]', '可有不強化的壁內／附壁血栓。[^1][^2]', '多數可無症狀。[^1][^2]', '可有腦幹或顱神經壓迫。[^1][^2]', '亦可有後循環 TIA 或缺血性中風。[^1][^2]'])}

reasons={
1:'T1 shortening 廣泛機轉清單，缺少每個 DDx 的對稱性／部位比較；低血糖絕不造成 T1 高訊號過度絕對，需核实原章節。',
2:'目前僅兩點且第一點部位頻率須核對；補臨床與 MRI 之前不宜充成四格。',
3:'原文明列 FXTAS 與 NIID-like DWI 相似性待人工判讀；不能以同一 DWI 外觀將四病並列。',
4:'已由主流程 brain-abscess 圖及 ring-enhancing DDx 覆蓋，不重建或覆寫。',
6:'僅定義、病因、DSA、處置四項；最常病因與處置仍為人工項，須补影像來源後再做。',
7:'目前三點主要是急性／亞急性訊號，T1 flow-void 混淆措辭需修；與 dural thrombosis 應先合併來源。',
8:'只有 C6 定位與皮節表，屬解剖定位而非單一病灶辨識圖。',
9:'混合 Chiari I/II/III、量測、CSF 與處置；Chamberlain line 原文寫硬顎→basion 為明顯待核句，先拆篇。',
13:'僅膿瘍與弓蟲兩點，缺少 PCNSL/PML 等常見免疫低下 DDx 同軸資訊。',
14:'位置、CT、T1 共三項且重複考點；約 2/3 比率屬人工項，需補 T2 變異／阻塞影像來源。',
15:'胚胎來源句與百分比為人工項；剩餘內耳正常／傳導聽損不能充分支撐四至六個影像格。',
18:'成人 papillary 為多數與整體典型實質為主可能將亞型泛化；應先查 adamantinomatous vs papillary 比較。',
19:'大多遺傳與多器官表現，單一 NR 圖的可用特異影像不足；可日後改為症候群專圖。',
20:'蛋白病理、FTD 分型、AD/DLB/PSP 萎縮與血管失智混合；須拆為 AD 等單病，不能整篇一图。',
21:'目前僅背景及 MRI/MRV 策略兩點；與 cerebral-venous-thrombosis-mri 合併查證後才有完整辨識骨架。',
23:'舊組織學三型與新 focal/multifocal 並列、血管名稱肋外疑誤；以共識重建影像型態後可做。',
26:'HINEST 為記憶清單，未提供各疾病可比較影像判別；不適合作為常見 DDx 圖。',
29:'只剩一條顳葉分布且多筆來源待研究；需補 DWI、出血、強化及非典型限制後才完整。',
30:'病因、血腫時序、量測、預後分數及處置混合；80% 深部比例和時序需核對，分布已可由 CAA 圖呈現。',
31:'DWI 高訊號與 ADC 受限混用，neurenteric/choroid plexus cyst 不能一律視為受限；先修來源再做囊性 DDx。',
32:'生殖細胞瘤族群與預後多病清單，與 CNS germinoma 候選重疊；本轮先單一 germinoma。',
33:'髓內常見 DDx 可做但原文 myxopapillary grade 1 過時；須先查新分類及排除髓外例外後重寫同軸比較。',
35:'Summary 的 molar tooth 三要素標題後缺實際三要素；須補來源與解剖畫法才適合生成。',
37:'僅分類與 Kearns–Sayre 排除題，沒有常見疾病的影像差異比較。',
38:'WHO 分子亞組、年齡、預後與位置四軸且多百分比；需更新來源，避免位置直接等同分子型。',
39:'主要為跨器官內分泌症候群與 pNET 治療相關內容，超出此次 NR 單病影像重點。',
41:'與 moyamoya-disease 既有圖重疊；舊筆記雙側必須／單側 probable 的診斷標準待更新。',
44:'廣泛感染、腫瘤、梗塞、白質病與 artifact 多軸；環狀子集已由 ring-enhancing DDx 覆蓋。',
45:'NMOSD/MOGAD/MS 混合且大量 facts 待研究，MOGAD 復發病程原題有爭議；需獨立三病同軸查證。',
46:'與 npsle-imaging 候選重疊；原 Summary 典型影像清單缺漏、mycotic emboli 語意需人工核對。',
47:'僅一條廣泛成因，缺 MRI/血管型態與臨床判別資料。',
49:'骨折三型、MRI 陷阱與處置混合；若之後做分型圖須先核對 Grauer 亞型與動態檢查安全前提。',
50:'與 optic-nerve-sheath-meningioma 成圖重疊；tram-track 非絕對特異，原 lymphoma 排除不能沿用。',
51:'15% 泛癌副腫瘤比例可能非神經系統群體；缺影像，不能把廣義發生率畫成 PNS 定論。',
52:'上呼吸道阻塞、淋巴腺炎與深頸膿瘍三主題；缺同軸病灶比較，須拆篇。',
54:'Dandy–Walker 使用後顱窩增大／天幕上抬舊定義，需與新診斷文獻對讀；融合單病另有候選。',
55:'只有成人／兒童好發清單，缺常見腫瘤 DWI、位置與囊實性對照。',
57:'骨侵蝕、ADI 量測、关節融合及 cranial settling；尚有待研究 facts，需確認關節種類與量測背景。',
58:'放射急慢性效應、壞死、次發腫瘤混合；ADC 與 U-fiber/CC 保留不可絕對化，需拆放射壞死子題。',
59:'Lesion quotient 來自 32 病灶小研究，不宜成主要 DDx 圖；須補灌注、DWI 重疊、MRS 與混合病灶限制。',
60:'僅 CJD 一個影像徵，其餘為 RPD 病因清單，缺可比較的常見診斷重點。',
61:'ADEM 復發分類、CADASIL 病程及偏頭痛舊術語有歧義；不是單一疾病影像概念。',
63:'四點多為定義與族群百分比，兒虐近 100% 與側彎 97% 不宜泛化；需補 MRI 具體表現。',
64:'正常解剖、生理變化與四種病灶混合；HH 與 empty sella 已有單病，其他先拆篇。',
66:'較罕見髓內 teratoma/hamartoma/dermoid 清單，來源僅題引書；epidermoid DWI 跨顱內外推需要直接脊髓來源。',
67:'Modic 1 椎間盤不強化、不呈高 T2 過度絕對；需查感染 vs Modic 的 endplate 與 DWI claw sign 再做 DDx。',
68:'年齡病因列表加整體死亡率；沒有常見 DDx 的影像區辨，無法直接縮為本輪圖。',
72:'不侵犯腦實質、不會 CSF 播散兩項為絕對斷言；保留於腦室腫瘤年齡位置 DDx，不另作單病圖。',
75:'只有舊 longitudinal/transverse 分類與比例；需補 otic capsule sparing/violating 與併發症判讀。',
77:'多種代謝病且 Wernicke 病理特徵性強化、PRES 血壓及 CO 保留殼核等過強句，須逐病拆出查證。',
78:'藥物清單橫跨中風、白質、骨與脊髓；非高血壓＋小腦作海洛因鑑別過度简化，需拆病。',
79:'遠端周邊髓鞘受壓不致症狀過度絕對，欠缺接觸 vs 神經形變比較；需新來源與精準 REZ 解剖。',
81:'open ring 已在 ring-enhancing DDx 呈現；腦室旁遠多於皮質下敘述待核，避免再造重複圖。',
83:'CAMS 分型與推測胚胎／體細胞機轉同時存在；腦、眼、顏面可另作簡圖，但需先直接來源確認核心組成。'}

out=[]
for idx,r in enumerate(rows):
    slug=r['slug']; path=ROOT/'vault/concepts'/f'{slug}.md'; raw=path.read_text(encoding='utf-8')
    record={'slug':slug,'source_concept':f'vault/concepts/{slug}.md','source_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'old_evidence_status':r['evidence_status'],'evidence_path':r['evidence_path']}
    if slug in drafts:
        title,reason,facts=drafts[slug]
        refs=dict(re.findall(r'(?m)^\[\^(\w+)\]:\s*(.*)$',raw))
        needed=list(dict.fromkeys(re.findall(r'\[\^(\w+)\]', '\n'.join(facts))))
        missing=[x for x in needed if x not in refs]
        assert not missing,(slug,missing)
        dest=ROOT/'vault/summary-graphics/briefs'/f'{slug}.md'
        assert not dest.exists(), f'Will not overwrite {dest}'
        graphic='DDx' if slug in ['cpa-masses','intraventricular-tumors','lipomyelomeningocele','temporal-bone-inflammatory'] else '單一疾病'
        text=f'---\nsource_concept: "{slug}"\nstatus: candidate-needs-source-readback\ngraphic_type: "{graphic}"\npublish: false\nsource_sha256: "{record["source_sha256"]}"\n---\n\n# {title}\n\n來源：[[concepts/{slug}]]\n\n> [!warning] 候選文案，尚未生成\n> 本稿逐篇讀取現有 Summary 與註腳後濃縮，並非本輪已重新核實全部原文。生成前須對圖中文字逐條讀回出處；仍須醫師覆核，原筆記研究／人工項狀態不變。\n\n## 圖中文字\n\n'+''.join('- '+f+'\n' for f in facts)+f'\n## 範圍與原文待釐清部分\n\n{reason}\n\n## 圖面構圖\n\n'+('採常見疾病分欄，突出每欄既有辨識特徵；空缺不自行補齊。' if graphic=='DDx' else '一個主要病灶示意＋四至五個辨識重點；僅畫本稿範圍。')+'繁體中文搭配 English medical terms；標示示意圖。不得新增百分比、診斷門檻、治療建議或未列的影像特徵。\n\n## 原筆記出處（保留原編號）\n\n'+''.join(f'[^{n}]: {refs[n]}\n' for n in needed)
        dest.write_text(text,encoding='utf-8')
        record.update(decision='新增候選文案',reason=reason,brief=str(dest.relative_to(ROOT)).replace('\\','/'),source_readback='pending',graphic_type=graphic)
    else:
        assert idx in reasons,(idx,slug)
        reason=reasons[idx].replace('核实','核實').replace('补','補').replace('一图','一圖').replace('本轮','本輪').replace('关節','關節').replace('简化','簡化')
        record.update(decision='重複範圍已覆蓋' if idx in [4,32,41,46,50,81] else '暫緩，原因已具體化',reason=reason,brief=None)
    out.append(record)
priority=['cpa-masses','multinodular-vacuolating-neuronal-tumor','normal-pressure-hydrocephalus','cholesterol-granuloma-petrous-apex','adrenoleukodystrophy','cerebral-amyloid-angiopathy','hemangioblastoma','subdural-empyema','hemichorea-hemiballism','spinal-avm']
report={'date':'2026-09-05','scope':'84 notes previously marked 需先核實來源','method':'Read each current Summary, local reference definitions and available evidence dispositions. Candidate is not source-verified or physician-approved. No source concept edits.','counts':dict(Counter(x['decision'] for x in out)),'priority10':priority,'notes':out}
base=ROOT/'docs/reports/nr-summary-graphics'
(base/'remaining84-triage.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
md='# NR 其餘 84 篇：逐篇製圖適合度複核\n\n逐篇讀取現有 Summary、原註腳及可用 evidence disposition。未以「未 verified」一律排除；長筆記若能切出穩定單病影像軸，仍列候選。**候選代表文案可濃縮，不代表原始文獻本輪已全部重新讀回，也不代表可直接發布。** 原概念與醫師覆核狀態完全保留。\n\n'+str(report['counts'])+'\n\n## 優先查核前 10\n\n'+''.join(f'{i+1}. `{slug}`\n' for i,slug in enumerate(priority))+'\n## 逐篇結果\n\n| 概念 | 結果 | 具體範圍／來源問題 |\n|---|---|---|\n'+''.join(f'| `{x["slug"]}` | {x["decision"]} | {x["reason"]} |\n' for x in out)+'\n## 有限外部查詢\n\n本輪只做補充定位查詢，沒有把搜尋結果視為所有新文案已核实。可供下一輪逐篇讀回：\n\n- [Krings & Geibprasert, Spinal Dural Arteriovenous Fistulas, PubMed](https://pubmed.ncbi.nlm.nih.gov/19213818/)：核對 A1485 書目與靜脈鬱血主軸；未下載 PDF。\n- [cSS 評讀最低標準](https://pmc.ncbi.nlm.nih.gov/articles/PMC7960322/)：檢索內容支持曲線狀 cSS 與圓點 CMB 的形態區分。\n- MVNT 原始影像系列 DOI 10.3174/ajnr.A5281 已定位，但本輪未完成該原文讀回；尤其「不需追蹤」未納入新圖稿。\n\n## 驗證\n\n84 筆均有具體結果；新增文案每點均保留既有來源編號，所有使用的註腳定義存在。生成前仍需 source read-back。沒有修改任何原 concept，沒有生成圖片。\n'
(base/'remaining84-triage.md').write_text(md.replace('核实','核實'),encoding='utf-8')
print(json.dumps({'counts':report['counts'],'new_briefs':len(drafts),'missing_footnotes':0},ensure_ascii=False))
