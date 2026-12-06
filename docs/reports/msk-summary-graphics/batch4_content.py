"""Production input only; do not rerun after physician edits to generated briefs."""
from pathlib import Path
import json
OUT=Path(__file__).parent
records=[]
def add(slug,title,points,refs,layout,scope='',shared=None):
    records.append(dict(slug=slug,title=title,type='DDx' if 'vs' in title or '比較' in title else '單一疾病',points=points,refs=refs,cites=[[i+1 for i in range(len(refs))] for _ in points],layout=layout,scope=scope or '本圖僅涵蓋列示影像辨識重點，未涵蓋治療、完整分期或診斷效能；原筆記與關聯考題仍需醫師覆核。',shared=shared or []))
def source(title,pmc):
    return f'{title}. https://pmc.ncbi.nlm.nih.gov/articles/{pmc}/ （2026-09-08：讀取搜尋工具提供的原文索引段落；部分直接開啟遭驗證頁，未宣稱全文讀畢。）'
add('scaphoid-fracture','Scaphoid fracture｜舟狀骨骨折',[
 '腰部（waist）為常見骨折位置。','近端極仰賴逆行血供；骨折後須留意不癒合與 AVN。','X 光陰性仍可能有骨折；MRI 有助找隱匿性骨折。','CT 評估骨折形態與癒合；MRI 協助評估血供。'],
 [source('Acute scaphoid fractures: guidelines for diagnosis and treatment','PMC7047900'),source('Radiographic evaluation of vascularity in scaphoid nonunions: A review','PMC7672797')],
 'One central isolated scaphoid enlarged, proximal pole at bottom adjacent to a tiny radius icon and distal tubercle at top. Clearly label 近端 and 遠端 and waist fracture. Blood flow arrow inside scaphoid runs distal to proximal, interrupted at waist. Three concise imaging cards. No full carpal rows or spurious anatomy.')
add('slipped-capital-femoral-epiphysis','SCFE｜股骨頭骨骺滑脫',[
 '骨骺相對股骨頸向後、下、內側移位。','Klein 線切過骨骺的範圍減少或未切過；需比較雙側。','生長板增寬、不規則；MRI 可偵測 preslip 水腫。','不穩定滑脫避免強迫 frog-leg 擺位。'],
 [source('Imaging modalities in patients with slipped capital femoral epiphysis','PMC5421351')],
 'Two simple sagittal proximal femur schematic panels normal and posterior epiphyseal slip with orientation labels 前 at left 後 at right. Keep femoral head seated in acetabulum and illustrate relative neck change, do not draw hip dislocation. Klein line description as TEXT ONLY because sagittal panel is not AP. Four short cards.',
 '共用於 SCFE 兩篇筆記；股骨頭維持髖臼內，圖示強調骨骺與股骨頸相對位移。原 scfe-imaging 的 frog-leg 建議須加不穩定滑脫限制；保留原文供醫師改寫。', ['scfe-imaging'])
add('scheuermann-disease','Scheuermann disease｜結構性後凸',[
 '青少年結構性後凸，常位於胸椎。','連續椎體前方楔形變是核心線索。','可伴終板不規則與 Schmorl nodes。','站立側位評估；伸展時通常不易矯正。'],
 [source('Scheuermann Kyphosis: Current Concepts and Management','PMC10587050')],
 'Large lateral thoracic vertebral segment, anterior at left posterior at right. Three adjacent vertebrae have shorter ANTERIOR left margins and taller posterior right margins creating posterior convex kyphosis. Tiny disc protrusions into endplates show Schmorl nodes. Do not show coronal scoliosis. Text no numerical angles.',
 '刻意不把有來源邊界差異的 >5°／≥5°、整體後凸角門檻畫成唯一診斷規則；醫師可於原 concept 核對採用之標準。')
add('sclerosing-bone-dysplasias','硬化性骨發育不良｜三種型態比較',[
 'Osteopoikilosis：多發小骨島，常見於關節周圍。','Osteopathia striata：沿骨長軸的髓質硬化條紋。','Melorheostosis：皮質流蠟樣增厚，可合併鄰近軟組織異常。','依分布與型態辨識；勿只看「骨頭變白」。'],
 [source('Sclerosing bone dysplasias: a pictorial essay','PMC11736858'),source('Sclerosing bone dysplasias: genetic, clinical and radiology update','PMC5258139')],
 'Three aligned stylized long bones on white background, identical size. Left small discrete teal dots in metaepiphyseal medulla only, middle parallel longitudinal teal stripes inside medullary cavity only, right flowing wax-like thickening along one OUTER cortex with adjacent soft tissue extension. Never place stripes into soft tissue. Each caption directly under matching bone.')
add('sarcoidosis-msk','骨骼 Sarcoidosis｜花邊狀指骨病灶',[
 '指骨可見多發囊狀透亮病灶，形成 lacy／花邊狀外觀。','可伴皮質侵蝕與手指軟組織腫脹。','長骨與中軸骨病灶在 MRI 可更容易被發現。','影像表現可重疊；需结合全身病史與必要的組織診斷。'.replace('结合','結合')],
 [source('Imaging Plays a Key Role in the Diagnosis and Control of the Treatment of Bone Sarcoidosis','PMC10377349'),source('Musculoskeletal involvement in sarcoidosis','PMC4083650')],
 'Single enlarged stylized finger with 3 phalanges separated by joints. Lace-like interconnected small lucencies confined to phalangeal bone, subtle swollen soft tissue silhouette. Right clinical-imaging cards. No lacy pattern on adjacent unrelated tissues.',
 '共用骨骼型圖稿；sarcoidosis-msk 的肌肉結節與急性踝關節表現不在本圖範圍。原文「非 true synovitis」過於絕對，待醫師核對；本圖不沿用。', ['skeletal-sarcoidosis'])
add('scurvy-skeletal','Scurvy｜兒童骨骼影像',[
 '維生素 C 缺乏，可見骨質減少。','Frankel line：幹骺端緻密線。','Trümmerfeld zone：緊鄰緻密線、朝骨幹側的透亮帶。','Wimberger ring：骨骺周圍緻密環；可伴骨膜下出血。'],
 [source('A Narrative Review on Pediatric Scurvy: The Last Twenty Years','PMC8840722')],
 'Large distal femur schematic: bone shaft at top, metaphysis below shaft, horizontal growth plate near bottom, separate rounded epiphysis at bottom. Frankel dense teal line immediately ABOVE growth plate in metaphysis; lucent Trummerfeld thin band immediately ABOVE Frankel line toward shaft. Wimberger ring outlines separate epiphysis BELOW growth plate. All three label pointers must target correct distinct layers. No knee joint or tibia needed.',
 '方向以「朝骨幹側」取代模糊的上／下；醫師重點核對三條箭頭與生長板相對位置。僅列常見辨識點，不把單一徵象視為確診。')
add('synovial-osteochondromatosis','Synovial chondromatosis｜滑膜軟骨瘤病',[
 '滑膜來源的軟骨結節，可脫落為關節內游離體。','常見多個大小相近的結節，可有 ring-and-arc 鈣化。','CT 看鈣化與侵蝕；MRI 顯示未鈣化結節與病灶範圍。','定位「滑膜／關節內」有助影像與病理對照。'],
 ['Murphey MD, et al. Imaging of synovial chondromatosis with radiologic-pathologic correlation. RadioGraphics 2007;27:1465–1488. https://pubmed.ncbi.nlm.nih.gov/17848703/ （2026-09-08：PubMed 摘要讀回；非全文。）'],
 'Central simple coronal knee joint schematic with many same-sized round loose bodies in widened SYNOVIAL RECESSES outside articular cartilage, some attached to inner synovial lining, most free within capsule. Ring and arc mineralization zoom of one nodule. Never embed loose bodies inside bone marrow.')
add('synovial-sarcoma','Synovial sarcoma｜小腫瘤也會偽裝',[
 '常在關節附近深部軟組織；名稱不代表起源於滑膜。','小病灶可邊界清楚、訊號均勻，甚至像 ganglion。','較大病灶可呈不均勻訊號；triple sign 並非專一。','評估強化的實質成分與侵犯範圍；不能僅憑囊狀外觀判良性。'],
 [source('Synovial Sarcoma in the Extremity: Diversity of Imaging Features for Diagnosis and Prognosis','PMC10571652'),source('Imaging features of primary and metastatic extremity synovial sarcoma: a single institute experience of 78 patients','PMC4614246')],
 'Two panels small rounded periarticular SOFT TISSUE nodule vs larger lobulated heterogeneous soft tissue mass outside knee capsule, with 3 texture colors as schematic triple signal not real MRI. Caution band at bottom. No assertion all tumors have triple sign.',
 '原 concept「T2 非純水般明亮」不能排除近乎全囊性小肉瘤；以讀回文獻保留其良性偽裝，待醫師核對原稿。')
(OUT/'batch4-content1.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf-8')
print(len(records))
