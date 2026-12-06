from batch4_content import add, source, records, OUT
import json
records.clear()
add('sacroiliitis-spondyloarthropathy','Sacroiliitis｜影像與臨床一起判讀',[
 'MRI 液體敏感序列可顯示關節旁骨髓水腫。','同時評估侵蝕、脂肪化與強直等結構變化。','骨髓水腫並非 SpA 專屬；機械應力等也可出現。','MRI 是診斷的一部分，不能單靠一個亮點確診。'],
 [source('Imaging of sacroiliitis: Current status, limitations and pitfalls','PMC6414763'),source('Australian Consensus Statements for the Assessment and Management of Non-radiographic Axial Spondyloarthritis','PMC8814294')],
 'Simple frontal sacrum in center with ilium on either side. Highlight marrow regions immediately on both sides of SI joints in coral. Keep joint gaps visible. Four concise cards and one magnified SI joint patch. No quantitative diagnostic thresholds or score.',
 '原 concept 軟骨厚薄及髂骨側變化需醫師對照原圖；本次只畫 MRI 辨識與非專一性，未以 ASAS 分類門檻當臨床診斷規則。')
add('seronegative-spondyloarthropathy','脊椎炎｜Syndesmophyte 型態比較',[
 'AS：典型為薄、邊緣性、較對稱的 syndesmophytes。','Psoriatic／reactive arthritis：可呈粗大、非邊緣性、不對稱骨化。','型態是鑑別線索，仍需整合薦腸關節與臨床表現。'],
 [source('Imaging the spine in arthritis—a pictorial review','PMC3259357'),source('Diagnostic imaging of psoriatic arthritis. Part I: etiopathogenesis, classifications and radiographic features','PMC4834372')],
 'Two frontal vertebral stacks of 3 rectangular vertebral bodies. Left AS thin symmetric vertical bridges right at vertebral corners across discs. Right PsA/reactive thick asymmetric curving bridges arising offset from corners on vertebral sides. No DISH third panel, no fake scan, no stage progression arrows.',
 '限縮為兩種典型骨化型態；原稿 HLA-B27 百分比與「皆 RF(-)」的絕對措辭未採入。影像可重疊，不由對稱性單獨定病名。')
add('shoulder-dislocation','肩關節前 vs 後脫位｜對應損傷',[
 '前脫位：Hill-Sachs 位於肱骨頭後外側。','前脫位：Bankart 位於前下方盂唇／盂緣。','後脫位：Reverse Hill-Sachs 位於肱骨頭前內側。','後脫位：可伴後方盂唇／盂緣的 Reverse Bankart。'],
 [source('Imaging of traumatic shoulder injuries – Understanding the surgeon’s perspective','PMC8899241'),source('Spectrum of magnetic resonance imaging findings in clinical glenohumeral instability','PMC3137866')],
 'Two columns infographic. Each column shows isolated spherical humeral head in simplified axial cross-section, not actual dislocated joint. Orientation for BOTH: anterior TOP posterior BOTTOM, medial LEFT lateral RIGHT. Left Hill-Sachs notch MUST be bottom-right posterolateral quadrant. Right reverse Hill-Sachs notch MUST be top-left anteromedial quadrant. All notch arrows land on exact notches. Bankart relationships described in cards below as text, avoid glenoid drawing at mismatched slice. Label educational orientation schematic. No dislocation motion arrow.',
 '重點核對前後／內外方向、缺損與箭頭。圖中為骨頭缺損的定位示意，不代表同一切面一定同時顯示所有病灶。')
add('spinal-osteoblastoma','Spinal osteoblastoma｜脊椎後方骨腫瘤',[
 '常由脊椎後方骨性結構起始。','可呈膨脹性溶骨病灶，伴硬化邊與基質礦化。','CT 評估骨破壞與礦化；MRI 看神經受壓與周邊反應。','MRI 水腫可能大於腫瘤本體；勿把所有水腫都當侵犯。'],
 [source('Diagnostic and Management Options of Osteoblastoma in the Spine','PMC6391855'),source('Imaging of primary tumors of the spine: A pictorial essay','PMC4931792')],
 'One lumbar vertebra axial schematic anterior TOP posterior BOTTOM. Large oval vertebral body top, spinal canal center, pedicles lateral, lamina and spinous process bottom. Lesion confined to one posterior lamina bottom-right expanding it, canal preserved. Separate zoom with lytic lesion and flecks of mineralization, soft pale halo labeled 周邊反應. Do not place tumor in spinal cord or anterior body.',
 '不採固定大小單独確診，大小與病灶形態仍須原稿對照。影像只能支持 osteoblastoma，與其他骨腫瘤的疑義仍需病理。'.replace('單独','單獨'))
add('spondylolysis','Spondylolysis｜Pars 壓力性損傷',[
 '病灶位於 pars interarticularis，常見於腰椎。','MRI 可在早期顯示骨髓水腫。','CT 清楚顯示皮質裂隙、硬化與骨性缺損。','Spondylolysis 不等於一定已有椎體滑脫。'],
 [source('Magnetic resonance imaging vs. computed tomography in the diagnosis and classification of spondylolysis and spondylolisthesis—a narrative review','PMC11558484'),source('Spondylolysis: A review and reappraisal','PMC2843565')],
 'Educational schematic of one lumbar posterior arch enlarged from lateral-oblique view. Superior and inferior articular processes connected by a narrow bony isthmus, label pars interarticularis and mark a small fracture through that isthmus, NOT through pedicle or vertebral body. Include enlarged isolated bridge detail with a fracture and marrow edema halo. Only depict one lesion no actual displaced vertebral bodies.',
 '須由醫師確認 pars 與 pedicle 的位置不同；图稿不涵蓋分級、治療與復出時程。'.replace('图','圖'))
add('spontaneous-osteonecrosis-knee','SIFK｜重新理解傳統 SONK',[
 '傳統 SONK 許多病例屬軟骨下不全骨折（SIFK）光譜。','MRI：軟骨下低訊號線，伴骨髓水腫樣訊號。','常見於股骨內側髁；須查看半月板與關節面。','部分病灶可進展為壞死或塌陷；骨髓水腫本身不專一。'],
 [source('Subchondral insufficiency fracture of the knee: review of current concepts and radiological differential diagnoses','PMC9068663')],
 'Coronal knee schematic with femur above tibia, small fibula on image RIGHT labeled 外側, image LEFT labeled 內側. Only medial femoral condyle LEFT highlighted. Thin dark fracture line lies within bone immediately ABOVE cartilage and roughly parallel to articular surface, pale marrow edema halo extends upward. Do not place line in joint gap, meniscus or lateral condyle.',
 '與 avascular-necrosis-knee 的系統性 AVN 圖不同，不能把 SONK 舊名稱與所有 AVN 混同。原稿命名由醫師覆核；本圖不提供預後尺寸門檻。')
add('sufe-vs-perthes-disease','SCFE vs Perthes｜位移或骨骺變化',[
 'SCFE：骨骺與股骨頸的相對位置改變。','SCFE：看生長板與 Klein 線，並比較雙側。','Perthes：股骨頭骨骺缺血性壞死，可見硬化、碎裂與變扁。','兩者早期 X 光可能不明顯；MRI 可提供進一步線索。'],
 [source('Imaging modalities in patients with slipped capital femoral epiphysis','PMC5421351'),'Dillman JR, Hernandez RJ. MRI of Legg-Calve-Perthes disease. AJR 2009;193:1394–1407. https://pubmed.ncbi.nlm.nih.gov/19843759/ （2026-09-08：PubMed 書目／摘要及原 concept 引用核對。）',source('Improving osteoarticular characterization in magnetic resonance imaging: the role of simulated computed tomography sequences','PMC11887474')],
 'Two simple proximal femoral epiphysis teaching diagrams, NOT real radiographs. SCFE side: geometric cap epiphysis shifted on neck/growth plate, label 相對位移 without anatomical direction arrow. Perthes side: epiphysis cap visibly flattened and fragmented with intact neck below, label 硬化／碎裂／變扁. Keep no pelvis acetabulum to avoid a hip dislocation impression. No age cutoffs, Capener triangles or Klein lines drawn.',
 '比較病理與影像本質；不採原稿「必拍frog-leg」與 Capener 徵象的絕對特異性。SCFE 不穩定時擺位限制另見 [[summary-graphics/briefs/msk-slipped-capital-femoral-epiphysis]]。')
add('tarsal-coalition-signs','Tarsal coalition｜跟舟 vs 距跟',[
 'Calcaneonavicular：跟骨前突延長，對應 anteater sign。','Talocalcaneal：距跟聯合可見 C sign。','橋接可為骨性、軟骨性或纖維性。','CT／MRI 協助確認橋接；單一徵象缺如不能排除。'],
 [source('Tarsal Coalitions: Radiographic, CT, and MR Imaging Findings','PMC4071469'),source('Tarsal Coalitions: A Practical Approach to a Not-So-Rare Entity','PMC6100515')],
 'Two columns with simplified hindfoot bones. Calcaneonavicular on left: calcaneus horizontal heel bone left/back, anterior process extends RIGHT toward navicular situated in front of talar head; highlight actual bridge between calcaneus anterior process and navicular, label anteater sign. Talocalcaneal on right: talus stacked ABOVE calcaneus, bridge BETWEEN them at middle subtalar facet. Display C sign as small separate C-shaped abstract symbol with caption rather than inaccurate giant C over bones. No bridge from talus to navicular on right.',
 '醫師須核對跟舟橋與距跟橋是否落在正確骨間；C sign 屬投影線索而非所有距跟聯合都具有的確診標準。')
add('tarsal-tunnel-syndromes','Tarsal tunnel｜前方 vs 內踝後方',[
 'Anterior tarsal tunnel：深腓神經（deep peroneal nerve）。','位置在踝前／足背的伸肌支持帶下。','Posterior tarsal tunnel：脛神經（tibial nerve）。','位置在內踝後下方的屈肌支持帶下。'],
 [source('Nerve entrapment syndromes of the lower limb: a pictorial review','PMC10545616')],
 'Two clear side-view foot silhouettes heel LEFT toes RIGHT. Left anterior tunnel: orange nerve at anterior ankle crease/dorsum immediately under a small retinaculum strap. Right medial foot: visible medial malleolus bump with orange nerve coursing BEHIND (left of) and BELOW malleolus under flexor retinaculum then plantarward. Use large location spot and matching nerve text, no detailed muscle branches or other nerves.',
 '原稿「80%可找到原因」與「約50%特發性」無共同分母，未放入圖稿。限定神經與位置配對，不替代完整神經電生理／影像診斷。')
add('tb-spondylitis','TB vs Pyogenic｜脊椎感染線索',[
 'TB：可有較大、邊界清楚、薄壁平滑的椎旁膿瘍。','TB：可沿韌帶下延伸；早期椎間盤相對保留。','Pyogenic：較傾向早期椎間盤與相鄰終板破壞。','特徵有重疊；需整合臨床與微生物／組織證據。'],
 [source('Differentiation between Tuberculous Spondylitis and Pyogenic Spondylitis on MR Imaging','PMC4461740'),source('Utility of magnetic resonance imaging in the differential diagnosis of tubercular and pyogenic spondylodiscitis','PMC4518416')],
 'Two simple sagittal stacks each of three vertebral bodies with intervening discs. TB left: large smooth thin-outlined collection alongside ANTERIOR edge of vertebral stack extending over two levels, discs relatively maintained. Pyogenic right: central disc narrowed and highlighted, erosions of facing endplates of two adjoining vertebrae, smaller irregular paravertebral collection. Show no spinal cord or invasive needle.',
 '共用於 spondylodiscitis 的感染DDx範圍；不代表所有感染皆結核或化膿性。小型比較研究中椎間盤與韌帶下延伸的區辨力並非全數顯著，故保留「可／較傾向」而非二分確診規則。',['spondylodiscitis'])
add('thalassemia-skeletal-survey','Thalassemia｜骨髓增生的影像',[
 '造血骨髓增生可使骨髓腔擴大、皮質變薄。','顱骨板障增寬，垂直骨小樑形成 hair-on-end。','長骨可見骨質減少、粗化骨小樑與骨形改變。','Hair-on-end 是線索，並非 thalassemia 專屬。'],
 [source('Imaging features of thalassaemia','PMC6540857'),source('Review of imaging modalities and radiological findings of calvarial lesions','PMC12210201')],
 'Central enlarged curved calvarial bone cross-section: inner table lower thick line, widened diploic space middle with multiple perpendicular trabeculae, thin outer table upper boundary. Spicules are BONE within widened diploe, not scalp hair. Beside it single long bone medullary expansion sketch. Label hair-on-end and 板障增寬 with accurate pointers.',
 '僅骨髓增生骨骼表現；未納入鐵沉積及器官併發症。HINEST 完整口訣不在本圖。')
add('tmj-internal-derangement','TMJ｜關節盤移位與回位',[
 'MRI 須比較閉口與開口位置。','With reduction：閉口盤前移，開口恢復盤髁關係。','Without reduction：開口後關節盤仍在髁突前方。','影像盤移位與症狀未必一致，需臨床對照。'],
 [source('Recommendations for Imaging of the Temporomandibular Joint. AAOMR/AAOP Position Statement','PMC12539345'),source('Imaging of the temporomandibular joint: An update','PMC4147437')],
 '2x2 matrix of four simple sagittal TMJ schematics. Rows With reduction and Without reduction; columns 閉口 then 開口. Every cell anterior RIGHT posterior LEFT; tan condyle below, temporal articular eminence above-right, teal disc. Both closed cells disc anterior/right of condyle. Open WITH reduction disc thin intermediate zone sits directly BETWEEN advanced condyle below and eminence above, correctly recaptured. Open WITHOUT reduction disc still further RIGHT/anterior of condyle, NOT atop condyle. Label 前→ once per row. No stages or long process arrows.',
 '限縮前移位的開／閉口配對，不涵蓋全 Wilkes 分期、stuck disc 或術後；醫師重點看開口時盤是否位於髁突與關節隆起之間。')
add('tuberculous-osteomyelitis','結核性骨髓炎｜慢性骨病灶的鑑別',[
 '可緩慢出現骨痛、溶骨病灶或周圍軟組織異常。','早期 X 光可能無明顯變化；MRI 評估骨髓與病灶範圍。','影像可模擬腫瘤或其他感染，單靠外觀不能確診。','影像導引取樣可供微生物與組織病理檢驗。'],
 [source('Imaging of musculoskeletal tuberculosis','PMC11027299'),source('Diagnosis of Osteoarticular Tuberculosis: Perceptions, Protocols, Practices, and Priorities—A WAIOT View','PMC7563388')],
 'One isolated long bone with nonspecific lytic lesion and small adjacent soft tissue collection. Four cards with bone, MRI, comparison and specimen container icon. No biopsy needle trajectory, no fake microbiology proof, no exact characteristic diagnostic appearance.',
 '單一疾病的非專一影像提醒；不採「50%合併肺TB」或固定延遲時間。與脊椎TB圖分開，避免以脊椎特徵概括所有骨部位。')
add('ulnar-collateral-ligament-injury','肘 UCL 損傷｜遠端深層撕裂',[
 'Anterior bundle：內上髁連至尺骨 sublime tubercle。','投擲外翻應力可使 UCL 受傷。','T sign：液體／造影劑延伸至遠端附著深面，提示部分撕裂。','需區分正常附著變異；術後須對照重建方式。'],
 [source('Magnetic Resonance Imaging of the Elbow: A Structured Approach','PMC3548664')],
 'Simple coronal medial elbow detail ONLY humeral medial epicondyle above-left and ulna sublime tubercle below-right. A broad teal oblique ligament joins those two bony attachments. Blue joint fluid tracks UNDER distal ligament on ARTICULAR deep side at sublime tubercle, forming small T-shaped cleft. Preserve superficial fibers continuous. Label humerus 內上髁 and ulna sublime tubercle accurately. No radius, thumb, wrist, tendon or postoperative tunnels drawn.',
 '原 concept 末段 coronoid tip 與 sublime tubercle 的遠近端關係有疑義，未放入圖稿。T sign 需區分正常附著間隙，不能一見液體即判定撕裂。')
(OUT/'batch4-content2.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf-8')
print('content2',len(records))
