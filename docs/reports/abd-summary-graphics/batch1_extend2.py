from pathlib import Path
import json
p=Path(__file__).with_name('batch-1-content.json');d=json.loads(p.read_text(encoding='utf-8'))
def add(slug,title,points,source,**kw):
    if d.get(slug,{}).get('generated_source'): return
    d[slug]=dict(title=title,points=points,source=source,**kw)
d['acute-appendicitis-imaging']['source']=d['acute-appendicitis-imaging']['source'].replace('Doria AS, et al. ','')
add('adpkd-complications','ADPKD｜囊腫出血 vs 感染',
['出血：囊腫可呈 T1 高訊號','感染：壁增厚、強化與周圍發炎','DWI 高訊號並非感染專屬','影像可能重疊；結合發燒與檢驗'],
'ACR. [Appropriateness Criteria: Autosomal Dominant Polycystic Kidney Disease](https://acsearch.acr.org/list/TopicNarrativePdf?topicId=359)，2026版公開索引之囊腫感染與出血段落。',access='官方PDF之公開搜尋索引擷取段落，未下載或逐頁閱讀PDF',layout='Two columns, enlarged cystic kidney concept icons. Left cyst has dark red hemorrhage; right has thick wall and surrounding inflammatory halo. Bottom text stresses overlap. No false MRI images or fixed ADC threshold.')
add('adrenal-adenoma','Adrenal adenoma｜腎上腺腺瘤',
['Lipid-rich：細胞內脂肪為辨識重點','未顯影 CT：均質、≤10 HU 支持腺瘤','Opposed-phase：可見訊號下降','Lipid-poor 可不降訊號；須整合判讀'],
'[Adrenal imaging for adenoma characterization: imaging features, diagnostic accuracies and differential diagnoses](https://pmc.ncbi.nlm.nih.gov/articles/PMC5258164/)；[Washed up: the end of an era for adrenal incidentaloma CT](https://pmc.ncbi.nlm.nih.gov/articles/PMC12204974/)。',qualifier='≤10 HU需套用均質病灶及臨床背景，不把washout當成專一確診，也不以2025作者提議冒充所有指南已改版。',layout='Adrenal nodule icon, intracellular tiny fat droplets, a plain CT scanner icon with ≤10 HU, two identical conceptual circles labeled In-phase and Opposed-phase only if those labels fit: the latter darker. No actual scans.')
add('adrenocortical-carcinoma','ACC｜腎上腺皮質癌',
['大型、異質性腎上腺腫塊','內部可有壞死與不均強化','可侵犯腎靜脈與 IVC','可有荷爾蒙分泌；須結合生化'],
'[Adrenocortical Carcinoma with Inferior Vena Cava Thrombus on 18F-FDG-PET-Computed Tomography](https://pmc.ncbi.nlm.nih.gov/articles/PMC6958943/)，原始病例及討論段落。',qualifier='保留「可」；單一病例不轉成固定盛行率或影像診斷效能。',layout='Four conceptual cards. Isolated heterogeneous adrenal mass with pale necrosis; a generic blue tube with intraluminal extension; laboratory icon. Avoid full torso vascular anatomy and do not put tumor inside renal collecting system.')
add('adult-intussusception','成人腸套疊｜Adult intussusception',
['Bowel-within-bowel：腸管套入腸管','CT 可呈 target 或 sausage 外觀','找 lead point，並評估阻塞與缺血','短暫、無阻塞的腸套疊也可能被偶然發現'],
'[Intussusception in Adults: The Role of MDCT in the Identification of the Site and Cause of Obstruction](https://pmc.ncbi.nlm.nih.gov/articles/PMC4706914/)；[Adult intussusception: A case series and review](https://pmc.ncbi.nlm.nih.gov/articles/PMC5437388/)。',qualifier='不將成人CT偶見短暫腸套疊與手術族群混為一談；不提供一律手術結論。',layout='Simple telescoping bowel diagram, transverse concentric bowel-within-bowel rings, small optional lead point highlighted without cancer label, and clock icon for transient. No full bowel anatomy.')
add('androgen-insensitivity-syndrome','完全型 AIS｜影像與臨床線索',
['CAIS：46,XY，對 androgen 無反應','外生殖器通常呈女性表型','子宮缺如或僅有殘存 Müllerian 結構','睪丸可位於腹內、腹股溝或陰唇'],
'Gottlieb B, Trifiro MA. [Androgen Insensitivity Syndrome, GeneReviews](https://www.ncbi.nlm.nih.gov/books/NBK1429/?report=reader)；[Androgen insensitivity syndrome: a review](https://pmc.ncbi.nlm.nih.gov/articles/PMC10118986/)。',qualifier='本圖明確限於完全型CAIS，不能泛化PAIS；使用中性現代用語，子宮結構保留罕見殘存限定。',layout='Only dignified nonsexual medical conceptual icons: chromosome 46,XY, receptor with blocked response, neutral person silhouette, reproductive-organ checklist and paired testis symbols separate from body. Do not draw external genitalia or a uterus as present.')
add('anomalous-pancreatobiliary-duct-union','胰膽管異常匯合｜PBM',
['胰管與膽管在十二指腸壁外匯合','Oddi 括約肌無法有效控制匯合處','可出現胰液與膽汁逆流','可合併膽管囊腫；膽道癌風險增加'],
'[Endoscopic diagnosis of pancreaticobiliary maljunction](https://pmc.ncbi.nlm.nih.gov/articles/PMC3024475/)；[Reflux-Associated Cholecystopathy: Analysis of 76 Gallbladders](https://pmc.ncbi.nlm.nih.gov/articles/PMC8722026/)。',layout='Very simple abstract Y-shaped two ducts joining ABOVE a clearly separate shaded band representing duodenal wall; junction outside wall. Use bidirectional reflux arrows in branches. Avoid complex realistic pancreas anatomy. No lengths or thresholds.')
add('autoimmune-pancreatitis','Autoimmune pancreatitis｜典型影像',
['胰臟可呈 sausage-like 腫大','Capsule-like rim：周邊包膜樣低訊號','延遲期強化是重要線索','典型徵象不一定齊全；須整合其他證據'],
'[Autoimmune pancreatitis in the context of IgG4-related disease: Review of imaging findings](https://pmc.ncbi.nlm.nih.gov/articles/PMC4223252/)；[Autoimmune pancreatitis: A review](https://pmc.ncbi.nlm.nih.gov/articles/PMC4205450/)。',qualifier='未使用原稿將PSC與IgG4-related sclerosing cholangitis混同的敘述；rim敏感度有限，不聲稱必要條件。',layout='Standalone smoothly swollen pancreas icon with thin dark external rim, two conceptual time-phase panels showing more even later color enhancement. No sausages or food metaphor, no steroid prescription.')
add('biliary-atresia','Biliary atresia｜US 辨識重點',
['嬰兒膽汁鬱積：需考慮膽道閉鎖','Triangular cord：門脈前方高回音纖維組織','膽囊可偏小、形態不規則或不可見','正常膽囊或缺乏典型徵象不能排除'],
'[Diagnostic Imaging of Biliary Atresia](https://pmc.ncbi.nlm.nih.gov/articles/PMC9574267/)；[Ultrasound findings in paediatric cholestasis: how to image the patient and what to look for](https://pmc.ncbi.nlm.nih.gov/articles/PMC7010886/)。',layout='Four conceptual cards, infant icon, a blue portal-vein circle with a bright fibrous triangular patch placed anteriorly above it in an abstract schema, irregular small gallbladder icon, caution icon. NO real ultrasound or numeric thickness.')
add('biliary-hamartoma','Biliary hamartomas｜von Meyenburg complexes',
['肝內散在多發微小囊性病灶','CT：低密度，通常無明顯強化','MRI：T1 低、T2 高訊號','US 可見 comet-tail；膽管通常正常'],
'[Imaging findings of biliary hamartomas](https://pmc.ncbi.nlm.nih.gov/articles/PMC4320340/). World Journal of Gastroenterology 2005；6例影像系列。',qualifier='以6例系列及討論支持典型外觀，未將小樣本寫成固定效能；不以影像單独保證診斷。',layout='Standalone liver with many tiny scattered cyst dots. Conceptual dark/light circles for T1/T2 and small comet-tail glyph, no star-shaped calcifications, no fake CT or MRCP.')
add('budd-chiari-syndrome','Budd–Chiari syndrome｜肝靜脈流出阻塞',
['直接線索：肝靜脈／IVC 阻塞或異常血流','肝實質可呈不均勻強化','尾狀葉可肥大，並伴腹水','慢性病程可形成肝內側枝'],
'[Budd-Chiari Syndrome Imaging Diagnosis: State of the Art and Future Perspectives](https://pmc.ncbi.nlm.nih.gov/articles/PMC10341099/)；[Imaging and interventions in Budd-Chiari syndrome](https://pmc.ncbi.nlm.nih.gov/articles/PMC3158894/)。',qualifier='肝實質變化／尾狀葉肥大／腹水均非專一。定義排除心臟／心包疾病，見來源；圖僅呈現辨識線索。',layout='Liver icon with hepatic venous outlet blocked above liver, do not block the portal vein entering inferiorly. Other cards: patchy color liver, standalone posterior liver schematic only if caudate location is reliable otherwise use text with simple organ icon, branching venous collaterals.')
add('calcified-liver-metastases','鈣化肝轉移｜Calcified liver metastases',
['常見來源：colorectal primary','Mucinous adenocarcinoma 可出現鈣化','CT 比 MRI 更易顯示鈣化','治療後也可出現；鈣化不等於腫瘤消失'],
'[Malignant abdominal rocks: where do they come from?](https://pmc.ncbi.nlm.nih.gov/articles/PMC3864229/)；[Liver metastases: The role of magnetic resonance imaging](https://pmc.ncbi.nlm.nih.gov/articles/PMC10600959/)。',layout='Liver icon containing soft-tissue nodules with tiny white calcium specks, colon icon, CT scanner icon, before/after conceptual nodule retaining viable soft tissue despite calcium. No fake radiologic images or declaring cure.')
add('candida-esophagitis','Candida esophagitis｜食道念珠菌感染',
['背景：免疫抑制或食道滯留','症狀可有吞嚥疼痛','雙重對比：縱向排列的 plaque-like 缺損','嚴重時融合成 shaggy 外觀'],
'[Dots, lines, contours, and ends: An image-based review of esophageal pathology](https://pmc.ncbi.nlm.nih.gov/articles/PMC8187835/)；[The Spectrum of Benign Esophageal Lesions: Imaging Findings](https://pmc.ncbi.nlm.nih.gov/articles/PMC2713885/)。',qualifier='圖呈現鋇劑經典徵象，並非主張鋇劑優於內視鏡或能單独確診；不使用過時的固定敏感度。',layout='Simple longitudinal esophagus tube, discrete raised plaques along length then confluent ragged lining. Do not simulate endoscopy or barium radiographs; no drug treatment.')
add('cross-fused-renal-ectopia','Crossed fused renal ectopia｜交叉融合異位腎',
['兩腎融合並位於同一側','異位腎的輸尿管通常跨過中線','回到原側膀胱入口引流','不同於 horseshoe kidney；須辨認各自集尿系統'],
'[Crossed fused renal ectopia: case report and review of the literature](https://pmc.ncbi.nlm.nih.gov/articles/PMC5698184/)；[Imaging of renal pseudotumors in children: a comprehensive review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12394270/)。',qualifier='保留「通常」以容納罕見單輸尿管變異；不呈現六型排序或盛行率。',layout='Frontal conceptual urinary tract: two kidney moieties fused vertically on viewer left of dashed central midline. Two independent ureters: one stays viewer left to left bladder corner, second crosses dashed midline to viewer right bladder corner. One bladder centered below. No kidney on viewer right; avoid left/right labels.')
add('congenital-adrenal-hyperplasia','CAH｜先天性腎上腺增生',
['皮質類固醇合成酵素缺乏','US：腎上腺可瀰漫或結節性增大','Cerebriform：皮質呈腦回狀皺褶','皮髓質分化可保留；正常大小不能排除'],
'[Ultrasound of the adrenal gland in children](https://pmc.ncbi.nlm.nih.gov/articles/PMC7844468/)；[Imaging of disorder of sex development](https://pmc.ncbi.nlm.nih.gov/articles/PMC6078506/)。',qualifier='不沿用原稿的高固定效能／腫瘤盛行率；保留正常腎上腺不能排除CAH。',layout='Standalone enlarged adrenal gland with lobulated cerebriform surface and preserved contrasting central medulla; small kidneys only as scale-free icons. Do not draw literal brains in adrenal location, no genital illustrations.')
add('diverticulitis-vs-colon-cancer','憩室炎 vs 大腸癌｜CT 鑑別線索',
['憩室炎：受累節段內可見發炎憩室','大腸癌：偏心增厚、突兀 shoulder 邊緣','區域淋巴結較支持腫瘤','兩者可重疊：壁增厚、周圍發炎皆可見'],
'[What radiologists should know about tomographic evaluation of acute diverticulitis of the colon](https://pmc.ncbi.nlm.nih.gov/articles/PMC5397004/)；[Imaging findings of right colon diverticulitis that mimics colon cancer](https://pmc.ncbi.nlm.nih.gov/articles/PMC2740321/)。',qualifier='均為傾向性線索；原稿halo sign非專一，本圖未把它當排癌依據。',layout='Two columns of short colon segments. Left an inflamed outward diverticulum with surrounding pink fat. Right asymmetric intraluminal mass with abrupt shoulder and adjacent lymph-node circles. Shared warning at bottom. No realistic CT or diagnostic percentages.')
add('colon-volvulus','Colonic volvulus｜乙狀結腸 vs 盲腸',
['Sigmoid：明顯擴張的閉鎖腸圈','Cecal：扭轉後盲腸可移至上腹／左上腹','共同徵象：whirl 與 bird-beak','須評估腸壁強化與穿孔徵象'],
'[Acute Colonic Pseudo-obstruction and Volvulus: Pathophysiology, Evaluation, and Treatment](https://pmc.ncbi.nlm.nih.gov/articles/PMC8292003/)；[Diagnosis of colonic volvulus: findings on multidetector CT with three-dimensional reconstructions](https://pmc.ncbi.nlm.nih.gov/articles/PMC3473716/)。',qualifier='「可」移位只描述常見loop torsion型，不聲稱所有cecal volvulus均在左上腹；不提供內視鏡／手術決策。',layout='Two isolated conceptual colon loops without whole-body location: elongated sigmoid loop twisted at base, rounder distended cecum twisted at base. Separate whirl spiral and tapering beak diagrams. No mirrored full torso anatomy or fake CT.')
add('bladder-injury-ct-cystography','膀胱破裂｜腹膜內 vs 腹膜外',
['Intraperitoneal：外滲對比劑可包繞腸圈','Extraperitoneal：外滲主要在膀胱周圍','兩種型態可能同時存在','逆行性 CT cystography 須充分膨脹膀胱'],
'[Lower Urinary Tract Injuries Following Blunt Trauma: A Review of Contemporary Management](https://pmc.ncbi.nlm.nih.gov/articles/PMC3222924/)；[Kidney and uro-trauma: WSES-AAST guidelines](https://pmc.ncbi.nlm.nih.gov/articles/PMC6886230/)。',qualifier='僅比較破裂外滲型態，未涵蓋完整5型或處置；一般靜脈對比劑延遲CT不能取代適當逆行膀胱攝影。',layout='Two simple conceptual bladder diagrams: IP leak from superior dome into space around a few bowel loops above; EP leak from side into perivesical space below and outside peritoneal boundary. Do not show EP fluid coating bowel. No catheter insertion instructions or fill volume.')
p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
