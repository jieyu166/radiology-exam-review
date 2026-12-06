"""Six explicitly transferred topics from batch 2; authoring source, not runtime."""
from pathlib import Path
import json
OUT=Path(__file__).parent
ROOT=OUT.parents[2]
ACCESS=' （2026-09-08：讀取搜尋工具所回傳的原文章節索引／摘要，未宣稱全文讀畢。）'
records=[]
def add(slug,title,kind,points,refs,cites,layout,scope):
    records.append(dict(slug=slug,title=title,type=kind,points=points,refs=[r+ACCESS for r in refs],cites=cites,layout=layout,scope=scope,shared=[]))

add('femoroacetabular-impingement','FAI｜Cam 與 Pincer 的形態差異','DDx',[
 'Cam：股骨頭頸交界凸出、球形與 offset 改變。',
 'Pincer：髖臼對股骨頭過度覆蓋；兩型可混合。',
 'MRI 同時評估骨形態、盂唇與軟骨損傷。',
 'FAI syndrome 需症狀、理學徵象與影像配合。'],[
 'Magnetic resonance imaging of the hip: anatomy and pathology. https://pmc.ncbi.nlm.nih.gov/articles/PMC7571513/',
 'The Warwick Agreement on femoroacetabular impingement syndrome: an international consensus statement. https://pubmed.ncbi.nlm.nih.gov/27629403/'],[[1],[1],[1],[2]],
 'Two matched simple hip sectional diagrams. Femoral shaft extends DOWN-RIGHT, femoral head TOP-LEFT inside blue acetabular socket. LEFT Cam: small coral bump at SUPEROLATERAL head-neck junction, socket normal. RIGHT Pincer: femoral head-neck contour normal, acetabular rim overextends along SUPEROLATERAL edge in coral. Carefully separate femoral bump from acetabular rim. No measured angles or crossover sign diagram. Two facts below and two wide bottom caution cards.',
 '原 concept 導讀將 crossover sign 直接等同 pincer，與自身投照陷阱段有張力；圖稿不採等號診斷或未統一角度門檻。症狀、理學徵象與影像三者採 Warwick 共識；原手術與分組統計未納入。')

add('glenoid-labral-lesions','肩盂唇｜前下損傷與前上變異','DDx',[
 'Bankart：前下盂唇撕脫，伴骨膜破裂。',
 'Perthes：骨膜完整，盂唇無明顯移位。',
 'ALPSA：骨膜袖套完整，盂唇沿肩胛頸內側移位。',
 'Buford：前上盂唇缺如＋索狀中盂肱韌帶；可合併其他傷害。'],[
 'Magnetic resonance imaging in glenohumeral instability. https://pmc.ncbi.nlm.nih.gov/articles/PMC3194043/',
 'Radiographic Evaluation of Patients with Anterior Shoulder Instability. https://pmc.ncbi.nlm.nih.gov/articles/PMC5685955/',
 'The Buford complex: a review of embryology, imaging, technical considerations, and clinical significance. https://doi.org/10.1016/j.xrrt.2024.12.005'],[[1,2],[1],[1,2],[3]],
 'Three upper comparison cards of SAME enlarged anterior glenoid rim section: beige bone, triangular navy labrum, thin teal periosteal line. Label medial LEFT, lateral joint surface RIGHT. Bankart has labral separation PLUS visibly BROKEN periosteal line. Perthes labrum stays rim position with lifted but CONTINUOUS periosteal line. ALPSA labrum rolls LEFT along medial scapular neck while periosteal sleeve remains CONTINUOUS. Bottom wide fourth card Buford only: en-face glenoid outlined labrum, label anterior RIGHT superior TOP, absent TOP-RIGHT labral segment, separate thick teal cord labelled MGHL. Do not mix anterosuperior variant and anteroinferior injury. Exact fact captions, clean schematic, no clocks.',
 '縮至三種前下損傷與 Buford 比較，不涵蓋所有 SLAP 分型。2025 review 指 Buford 先天或幼年不穩定後形成尚未確定；原概念「先天」「與不穩定無關」不作絕對陳述。正常變異存在不排除合併 SLAP／其他損傷。')

add('hand-wrist-soft-tissue-masses','手腕腫塊｜常見 DDx 線索','DDx',[
 'Ganglion：液體訊號，典型無實質內部強化。',
 'TGCT：腱鞘旁實質結節，含血鐵質可有 blooming。',
 'Epidermal cyst：皮下角質內容物，T2 訊號可多變。',
 'Lipoma：訊號跟隨皮下脂肪，脂肪抑制後降低。',
 '先看位置、囊實性與血流；非典型病灶需進一步評估。'],[
 'Soft Tissue Masses of the Hand: A Review of Clinical Presentation and Imaging Features. https://pmc.ncbi.nlm.nih.gov/articles/PMC9955517/',
 'Focal hand lesions: review and radiological approach. https://pmc.ncbi.nlm.nih.gov/articles/PMC4035494/',
 'Pseudotumoural soft tissue lesions of the hand and wrist: a pictorial review. https://pmc.ncbi.nlm.nih.gov/articles/PMC3259322/'],[[2],[1],[2,3],[1],[1,2]],
 'Four equal columns using isolated simple tissue cutaway diagrams instead of complex whole hands. Ganglion blue fluid sac with thin neck to a small joint capsule. TGCT brown solid lobulated nodule beside a longitudinal white tendon inside sheath; small dark dots for hemosiderin but no MRI scan. Epidermal cyst cream layered keratin in sac immediately below skin line, separate from tendon. Lipoma yellow lobulated fat below skin with small T1 bright / fat-sat muted color swatches (not fake scans). Five exact captions. Bottom clinical caution; all four are differential clues, no definitive arrows to diagnosis.',
 '原筆記 EIC 固定第三常見的排序與不同系列不一致（例如 PMID12132864）；本圖不排名。鈣化並非 EIC 絕不可能；本次不以鈣化單徵象診斷 pilomatricoma。保留原題另核。圖僅列四種常見辨識類型，未替代完整腫瘤鑑別。')

add('maisonneuve-fracture','Maisonneuve｜踝傷要看到近端腓骨','單一疾病',[
 '近端腓骨骨折可合併遠端脛腓聯合損傷。',
 '同時找內踝骨折或三角韌帶損傷。',
 '只看踝片可能漏掉高位腓骨骨折。',
 '懷疑時評估全長脛腓骨正、側位，並檢查踝部合併傷。'],[
 'Pathoanatomy and Injury Mechanism of Typical Maisonneuve Fracture. https://pmc.ncbi.nlm.nih.gov/articles/PMC7767678/',
 'Management of syndesmotic injuries of the ankle. https://pmc.ncbi.nlm.nih.gov/articles/PMC5644422/',
 'Management of syndesmotic injuries: What is the evidence? https://pmc.ncbi.nlm.nih.gov/articles/PMC5112340/'],[[1],[1],[2,3],[2,3]],
 'One full length frontal tibia-fibula drawing from knee to ankle. LARGE TIBIA on image LEFT (medial), SLENDER FIBULA on image RIGHT (lateral). Red oblique fracture in proximal quarter of FIBULA, never tibia. Circle distal syndesmosis between bones near ankle RIGHT. Circle deltoid soft tissue BELOW medial malleolus on LEFT of ankle. Label tibia and fibula correctly. No continuous tear drawn along entire interosseous membrane, no claimed force sequence. Four short numbered caption cards on right.',
 '原稿機轉段一方面寫先 AITFL、一方面寫 PER，完整損傷順序及骨間膜是否全段連續破裂須醫師另核；本圖只畫遠端與近端必查位置。CT必要性、手術與動態超音波之絕對句未納入。')

add('medial-epicondyle-avulsion','兒童內上髁撕脫｜別漏掉關節內碎片','單一疾病',[
 '外翻牽拉可使肱骨內上髁骨化中心撕脫。',
 '碎片可夾入關節，即使脫位已復位也要找。',
 '內上髁骨化通常早於滑車；位置異常時核對骨化中心。',
 '急性撕脫不等於所有 Little League elbow 過度使用傷。'],[
 'Intra-articular displacement of an avulsed medial epicondyle ossification centre in the paediatric elbow: a radiographic finding not to be missed. https://pmc.ncbi.nlm.nih.gov/articles/PMC6855874/',
 'Medial Epicondyle Avulsion Fracture with Joint Entrapment in Children. https://pmc.ncbi.nlm.nih.gov/articles/PMC7500228/',
 '原 concept 機轉段已區分急性骨折及慢性骨骺增寬／碎裂，導讀與同義詞把兩者等同，需醫師覆核。'],[[1],[1,2],[1,2],[3]],
 'Two frontal simplified pediatric elbows, medial on image LEFT (ulna) and lateral RIGHT (radius head under capitellum). Left normal medial epicondylar center is small navy oval at LEFT outer edge of distal humerus; trochlea beneath central medial humerus. Right injury has EMPTY dashed original medial epicondyle site at LEFT, and SAME navy fragment now lodged in humeroulnar JOINT GAP between trochlea and ulna, not inside bone. One arrow from empty site to trapped fragment. Preserve radius on RIGHT both panels. No other numbered ossification centers or ages. Four exact captions.',
 '圖稿聚焦急性內上髁撕脫及夾陷，不畫處置門檻。第4點係原concept內部急慢性內容矛盾之範圍說明，非新查證治療建議。請醫師核對「Little League elbow」同義詞、>5mm 即手術句及正常骨化時序的個別變異。')

add('meniscal-tear-mri-signs','桶柄狀半月板撕裂｜Double PCL sign','單一疾病',[
 '縱向撕裂的半月板碎片可移入髁間窩。',
 'Double PCL：碎片位於 PCL 前下方，形成另一條低訊號帶。',
 '追查原半月板缺損，並用多平面確認移位碎片。',
 '此徵象不能保證 ACL 完整；仍須直接評估 ACL。'],[
 'Magnetic resonance imaging of the knee. https://pmc.ncbi.nlm.nih.gov/articles/PMC7571514/',
 'Double Posterior Cruciate Ligament Sign on Magnetic Resonance Imaging: Imaging Variants, Mimics, and Clinical Implications. https://pmc.ncbi.nlm.nih.gov/articles/PMC5868891/',
 'Combined Medial And Lateral Bucket Handle Meniscus Tears With Associated Complete Anterior Cruciate Ligament Tear: A Case Report. https://pubmed.ncbi.nlm.nih.gov/38013541/'],[[1],[1,2],[1,2],[2,3]],
 'Left top-down schematic of a single C-shaped meniscus: inner longitudinal strip displaced centrally toward notch while both horn ends remain connected, peripheral crescent remains. Right large simplified sagittal notch schematic: label anterior LEFT, posterior RIGHT. Navy curved PCL from high central femoral origin curves DOWN-RIGHT to posterior tibial insertion. A smaller teal curved meniscus fragment lies PARALLEL, ANTERIOR and INFERIOR to PCL (LEFT and BELOW), separate from tibial insertion. Label PCL and 移位半月板 only; no duplicate actual ligament. Clearly educational schematic not fake MRI. Four numbered exact captions.',
 '原稿與同稿STATdx摘要在 ACL完整／撕裂及內外側移位規律上有張力。公開病例可見完整ACL撕裂仍有double PCL；新圖只說不能據此保證ACL完整，不宣稱盛行率。未重查登入STATdx，亦未沿用手術紅區絕對句。')

if __name__=='__main__':
    for r in records:
        p=ROOT/f'vault/summary-graphics/briefs/msk-{r["slug"]}.md'
        if p.exists():
            t=p.read_text(encoding='utf-8')
            if 'status: pending-source-review' in t:p.write_text(t.replace('status: pending-source-review','status: pending'),encoding='utf-8')
    (OUT/'batch2-root-content.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
