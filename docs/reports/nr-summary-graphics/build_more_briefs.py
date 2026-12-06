from build_briefs import write_briefs
MORE={
'aicardi-syndrome':('Aicardi syndrome','單一疾病','三主徵三卡＋顱內囊腫非三主徵角標',[
'典型三主徵：胼胝體發育不良、chorioretinal lacunae、infantile spasms。[^1][^2]','胼胝體：corpus callosal dysgenesis／agenesis。[^1][^2]','視網膜：視神經盤周圍punched-out lacunae。[^1][^2]','癲癇：嬰兒早發的點頭式痙攣。[^1][^2]','陷阱：顱內囊腫可合併存在，但不屬三主徵。[^1][^2]']),
'anti-nmda-encephalitis':('Anti-NMDAR encephalitis','單一疾病','臨床進展橫軸＋MRI可能正常的重要底欄',[
'族群：常見於年輕患者，尤其年輕女性。[^1][^2]','臨床：病毒樣前驅期後，可有精神症狀、癲癇／運動異常及自主神經不穩。[^1][^2]','腫瘤關聯：注意卵巢畸胎瘤。[^1]','MRI：常正常，或僅有非特異T2／FLAIR高訊號。[^1][^2]','診斷：依CSF／血清anti-NMDAR（GluN1）抗體；影像不能單獨確診。[^1][^2]']),
'arterial-dissection-mri':('Arterial dissection：MRI重點','單一疾病','血管橫斷新月形壁內血腫＋急性至亞急性時間軸',[
'經典外觀：偏心狹窄管腔＋新月形壁內血腫。[^1][^2]','訊號會變：壁內血腫隨血紅素階段演變。[^1][^2]','亞急性期：methemoglobin使T1 fat-sat呈高訊號crescent sign。[^1][^2]','陷阱：急性deoxyhemoglobin期可低至等訊號，不能要求一律T1高。[^1][^2]','管腔：血栓化後可縮窄，flow void減少或消失。[^1]']),
'atypical-teratoid-rhabdoid-tumor':('AT/RT','單一疾病','年幼兒童、腫瘤位置與CSF播散三區',[
'族群：典型見於極年幼兒童，中位年齡小於2–3歲。[^1][^2]','病理：高惡性度胚胎性腫瘤，常有SMARCB1／INI1失活。[^1][^2]','位置：幕上或幕下皆可；幕下病灶常偏中線外。[^2]','播散：可有軟腦膜／CSF播散。[^1][^2]']),
'corpus-callosum-dysgenesis':('Corpus callosum dysgenesis','單一疾病','軸位平行腦室與枕角擴大示意，搭配中線脂肪瘤小圖',[
'Colpocephaly：側腦室枕角不成比例擴大。[^1][^2]','Probst bundles：未跨中線的白質束呈縱走。[^1][^2]','Racing-car sign：側腦室平行分開。[^1][^2]','合併病灶：可有interhemispheric lipoma。[^1]']),
'dandy-walker-malformation':('Dandy–Walker malformation','單一疾病','後顱窩矢狀示意，蚓部與第四腦室為主',[
'蚓部：小腦蚓部發育不全。[^1]','第四腦室：囊狀擴大。[^1]','臨床：多於嬰兒期以顱內壓升高徵象表現。[^1]','頭圍：常見macrocephaly，非microcephaly。[^1]']),
'dural-avf':('Dural arteriovenous fistula','單一疾病','硬腦膜動脈至靜脈竇分流箭頭，皮質逆流以獨立紅箭头',[
'本質：後天性硬腦膜動靜脈分流。[^1][^2]','常見位置：transverse–sigmoid sinus。[^1][^2]','臨床線索：pulsatile tinnitus（搏動性耳鳴）。[^1][^2]','危險徵象：cortical venous reflux（皮質靜脈逆流）。[^1][^2]','意義：有皮質靜脈逆流時，出血與神經功能惡化風險升高。[^1][^2]']),
'facial-nerve-schwannoma':('Facial nerve schwannoma','單一疾病','以geniculate ganglion為中心的顳骨顏面神經簡圖',[
'好發：geniculate ganglion（膝狀神經節）。[^1][^2]','延伸：可沿labyrinthine、tympanic、mastoid段生長。[^1][^2]','形態：沿神經管狀生長，可跨多個顏面神經節段。[^2]','臨床：漸進性、常不完全的顏面麻痺，可伴聽力障礙。[^1][^2]']),
'hemimegalencephaly':('Hemimegalencephaly','單一疾病','一侧半球增大，皮質厚與同侧腦室扩大的示意',[
'本質：先天性單側半球錯構瘤樣過度生長。[^1]','大小：一側半球部分或全部增大。[^1]','皮質：增厚、腦溝異常，可有heterotopia。[^1]','腦室：可見同側腦室擴大。[^1]','臨床：難治性癲癇、發展遲緩、偏癱。[^1]']),
'hypoxic-ischemic-encephalopathy':('HIE：分布與嚴重度','單一疾病','三欄簡圖：分水嶺、深灰質、白小腦徵',[
'輕／部分缺氧：偏向watershed zones，含parasagittal皮質與皮質下白質。[^1][^2]','嚴重／全面缺氧：深灰質、perirolandic皮質、海馬與腦幹可受累。[^1][^2]','White cerebellum sign：大腦低密度，使小腦／腦幹相對高密度。[^1]','警訊：white cerebellum sign提示嚴重HIE及不良預後。[^1]']),
'large-vestibular-aqueduct':('Large vestibular aqueduct','單一疾病','顳骨示意標midpoint與operculum兩個量測位置；保留不同標準',[
'臨床：兒童感音性聽損的常見CT發現。[^1][^3]','Cincinnati：midpoint ≥1.0 mm或operculum ≥2.0 mm。[^2]','舊Valvassori：midpoint >1.5 mm；勿混用門檻。[^2]','合併異常：常伴其他內耳異常，如IP-II／Mondini。[^1][^2]','遺傳：部分與SLC26A4／Pendred syndrome相關。[^1][^3]']),
'lemierre-syndrome':('Lemierre syndrome','單一疾病','口咽→側咽/頸動脈間隙→IJV→肺的機轉箭頭',[
'起點：口咽感染，例如咽炎／扁桃腺炎。[^1]','擴散：經側咽／頸動脈間隙至internal jugular vein。[^1]','核心：IJV化膿性血栓性靜脈炎。[^1]','病菌：典型Fusobacterium necrophorum，厭氧革蘭氏陰性桿菌。[^1]','遠處：敗血性栓塞以肺最常見，可形成肺膿瘍／膿胸。[^1]']),
'moyamoya-disease':('Moyamoya disease','單一疾病','ICA末端狹窄與基底核側枝；另用腦表溝狀高訊號示意ivy',[
'本質：顱內ICA末端進行性阻塞，形成代償側枝。[^1]','Moyamoya vessels：基底核／視丘側枝呈flow void。[^1]','Ivy sign：FLAIR溝狀高訊號，與慢流pial collaterals相關。[^1]','對比後T1：也可見軟腦膜側枝高訊號。[^1]','SWI：可見微出血。[^1]']),
'mucormycosis':('Rhino-orbito-cerebral mucormycosis','單一疾病','鼻竇至眼眶顱內延伸示意；黑鼻甲僅局部標注不畫成所有鼻甲',[
'宿主：控制不佳糖尿病或免疫低下。[^1]','機轉：血管侵犯、壞死性血管炎。[^1]','延伸：可快速侵犯深部臉部、眼眶、顱內，並造成腦梗塞。[^1]','Black turbinate sign：鼻甲壞死黏膜不強化。[^1]','MRI：T2及強化表現多變，不能一律預期T2高訊號。[^1]']),
'multiple-sclerosis-imaging':('Multiple sclerosis：影像辨識','單一疾病','腦室旁Dawson fingers示意＋活動病灶強化小圖',[
'分布：斑塊多位於幕上。[^1]','Dawson fingers：腦室旁T2高訊號斑塊，沿深髓靜脈垂直排列。[^3]','活動性病灶：可有短暫強化。[^1]','臨床：optic neuritis為常見表現。[^3]']),
'neurocutaneous-melanosis':('Neurocutaneous melanosis','單一疾病','皮膚先天痣與杏仁核T1高訊號關聯示意',[
'臨床：giant congenital melanocytic nevi合併CNS黑色素細胞增生。[^1]','MRI：黑色素沉積呈T1高訊號。[^1]','部位：內側顳葉尤其杏仁核，可及腹側橋延腦、小腦、額葉下部。[^1]','併發症：水腦常見；可有癲癇或顱內壓升高。[^1]']),
'pituicytoma':('Pituicytoma','單一疾病','矢狀蝶鞍圖標後垂體/漏斗起源與正常前葉位置',[
'起源：神經垂體／漏斗部pituicytes。[^1]','位置：鞍內或鞍上，常與漏斗難以分離。[^1][^3][^5]','形態：邊界清楚的實性腫塊，可向下推擠正常腺垂體。[^1][^3][^5]','病理提示：TTF-1陽性支持後垂體起源。[^1][^5]']),
'retinoblastoma':('Retinoblastoma','單一疾病','眼球剖面視網膜腫塊與鈣化；白瞳並列圖',[
'族群：兒童最常見的眼內腫瘤。[^1]','影像：視網膜腫塊常有鈣化。[^1]','臨床：leukocoria（白瞳）最常見，也可斜視或視力下降。[^1]','遺傳：RB1相關；雙側／三側型見於遺傳型。[^1]','DDx：白瞳也見於Coats disease、PHPV、ROP、Toxocara。[^1]']),
'skull-base-osteomyelitis':('Skull base osteomyelitis','單一疾病','兩型部位並列；下方MRI訊號與腫瘤重疊提醒',[
'典型耳源型：惡性外耳炎併發，以顳骨為主。[^1][^2]','中央／非典型：可由鼻竇或牙源感染續發，侵犯clivus／sphenoid。[^1][^2]','MRI：脂肪髓被取代，T1低、T2／STIR高訊號。[^1]','DDx：與NPC、chordoma、lymphoma及轉移等重疊，可能需切片排除惡性。[^1][^2]']),
'spinal-cord-astrocytoma':('髓內腫瘤：Astrocytoma vs ependymoma','DDx','兩欄脊髓示意，突出兒童/成人與偏心浸潤/含鐵血黃素帽',[
'Astrocytoma：兒童最常見髓內腫瘤；成人ependymoma較常見。[^1][^2]','Astrocytoma：偏心性、脊髓膨大、界線不清。[^1][^2]','Astrocytoma：強化程度可變，出血相對少見。[^1]','Ependymoma：相對較常出血，可有hemosiderin cap。[^1]']),
'spinal-ewing-sarcoma':('Spinal Ewing sarcoma','單一疾病','薦尾部定位與骨破壞/軟組織腫塊示意',[
'族群：好發兒童與年輕族群的小圓細胞腫瘤。[^1][^2]','脊椎位置：薦尾部最常見，可沿神經根／椎管蔓延。[^1]','X光／CT：moth-eaten或permeative破壞，伴大軟組織腫塊。[^1][^2]','MRI：T1中等、T2／STIR中至高訊號、不均勻強化。[^1]']),
'gbm-vs-pcnsl':('GBM vs PCNSL','DDx','兩欄病灶形态与ADC示意；文字明确相對比較非絕對診斷',[
'PCNSL：相較GBM，ADC較低，對應較高細胞密度。[^1]','GBM：相較PCNSL，壞死較多。[^1]','GBM：相較PCNSL，腫瘤較大、邊緣較不規則。[^1]','使用方式：以相對影像差異輔助鑑別。[^1]']),
'facial-fracture-complications':('眼眶外傷：SOFS vs orbital apex syndrome','DDx','兩欄眼眶尖端簡圖，optic canal/CNII只於apex欄突出',[
'SOFS：骨折延伸至superior orbital fissure。[^1]','SOFS：涉及CN III、IV、V1、VI；眼肌麻痺、上瞼下垂、前額感覺異常。[^1]','Orbital apex syndrome：SOF加optic canal受累。[^1]','關鍵差異：apex syndrome另涉及CN II，可出現視力喪失。[^1]']),
'cerebral-microbleeds':('Cerebral microbleeds：分布導向DDx','DDx','CAA、高血壓、DAI三欄相同腦切面，出血小點位置不同',[
'共同序列：T2* GRE／SWI低訊號blooming；SWI更敏感。[^1][^2][^3]','CAA：偏lobar、皮質–皮質下，典型避開深部。[^1][^2][^3]','慢性高血壓：基底核、視丘、腦幹、小腦。[^1][^2][^3]','DAI：外傷背景；灰白交界、胼胝體、深白質、腦幹。[^1][^2][^3]','重疊提醒：高血壓與CAA可並存。[^1][^2][^3]'])
}
if __name__=='__main__':write_briefs(MORE)
