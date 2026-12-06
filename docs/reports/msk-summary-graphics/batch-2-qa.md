# MSK batch 2 QA

2026-09-08：44 篇原 concept 完整判定；35 張選定 PNG、1 篇共用、8 篇暫緩。全部 publish:false，醫師覆核尚未完成。

## 驗證

batch2_verify.py：44 篇 source SHA256 與 assignment baseline 相符，159 個 wikilinks 及相關 questions 引用完整；PNG 可解碼、嵌圖與 manifest 選定版本一致；0 errors。來源讀取限公開索引文章段落／摘要，未宣稱五平台全文。

## 重用與版本

既有 NR spinal-ewing-sarcoma 偏脊椎／薦骨範圍，未直接沿用為全骨骼 ESFT。兩篇 forearm 概念共用一張。EOA、GCT、gamekeeper thumb、HCC、HME、McCune、glenoid labrum、medial epicondyle 的原稿 v1 與選定 v2 均保留；初版未進選定圖庫。

## 優先醫師覆核

- DISH：傳統 SIJ 排除條件與現代CT骨橋表現不能混用。
- Enchondromatosis：軟骨帽厚度不能套用髓內 enchondroma。
- Ewing：原稿 neural crest 分類說法待更新。
- Gamekeeper thumb：外翻力量與尺側 UCL、Stener 層次需醫師核對。
- HME：未沿用原稿較高惡變率。
- Hemophilic arthropathy：原稿絕不出現骨贅、stage III 可逆等敘述未放入圖。
- Leukemia：2021-156 選項爭點未自行推定答案。

## 逐篇判定與圖像 QA

### discoid-meniscus

generated — 單一疾病；來源核對後生成，待醫師覆核

已逐字讀回四欄：較寬較厚、外側、持續 bow-tie、撕裂與周邊不穩定。形態採不完整型概念示意；bow-tie 為概念圖，非真實 MRI 訊號圖。未含量測門檻。AI 視覺 QA 通過，仍待醫師覆核。

### dish

generated — 單一疾病；來源核對後生成，待醫師覆核

四欄文字讀回正確；前側標示與椎體前緣流動骨化相符，至少四椎體、椎間高度保留。周邊附著點及 SIJ 使用概念示意，未宣稱 SIJ 正常。AI 視覺 QA 通過，待醫師覆核。

### do-not-touch-bone-lesions

hold — 涵蓋多種骨病灶與處置條件，不能把 do-not-touch 標籤直接套用全部表現；保留分疾病筆記覆核。

涵蓋多種骨病灶與處置條件，不能把 do-not-touch 標籤直接套用全部表現；保留分疾病筆記覆核。

### elbow-ossification-centers

hold — 骨化中心時序與年齡變異的解剖教材，非單一疾病／常見 DDx；需多年齡正常圖譜。

骨化中心時序與年齡變異的解剖教材，非單一疾病／常見 DDx；需多年齡正常圖譜。

### elbow-us-anatomy

hold — 多區域超音波定位與探頭切面，需真實標準切面對照，不適合單張疾病圖。

多區域超音波定位與探頭切面，需真實標準切面對照，不適合單張疾病圖。

### enchondromatosis

generated — 單一疾病；來源核對後生成，待醫師覆核

四欄讀回正確；軟骨病灶位於骨髓內，Maffucci 藍色血管病灶在骨外軟組織，phleboliths 在血管病灶內。Ollier 示意病灶數不對稱；為概念骨形非解剖側別比較。AI 視覺 QA 通過，待醫師覆核。

### epiphyseal-bone-tumors

generated — 單一疾病；來源核對後生成，待醫師覆核

三個代表 DDx 與底部限制讀回相符；GCT 偏心延至關節下、另兩例較小且邊緣清楚。無硬性年齡門檻或排除規則。AI 視覺 QA 通過，待醫師覆核。

### erosive-osteoarthritis

generated — 單一疾病；來源核對後生成，待醫師覆核

第一版中央侵蝕表達不佳，未收錄；第二版已移除中央軟骨覆蓋與紅色關節內組織，改中央關節骨面缺損、周邊骨贅。四欄文字正確，為放大概念示意。採第二次生成版存為 selected v1；exact edit prompt 另存。AI 視覺 QA 通過，待醫師覆核。

### ewing-sarcoma-family

generated — 單一疾病；來源核對後生成，待醫師覆核

四欄文字讀回相符；骨破壞、分層骨膜反應、骨外腫塊位置清楚。MRI 欄為繪製概念圖與掃描器圖示，非病例。未加入 ESFT 分類或診斷絕對值。AI 視覺 QA 通過，待醫師覆核。

### facet-joint-osteoarthritis

generated — 單一疾病；來源核對後生成，待醫師覆核

四項文字讀回正確；狹窄、骨贅、骨性 CT 與軟組織 MRI 分工相符。關節圖為通用滑膜關節放大概念，不可當成脊椎切面定位教材。AI 視覺 QA 通過，待醫師覆核。

### femoroacetabular-impingement

generated — 已讀回来源文案與圖面；待醫師覆核。

股骨頭頸凸起與髖臼過度覆蓋分別畫於股骨側／髖臼側；4段形態與syndrome限制已讀回。

### fibrous-dysplasia

generated — 單一疾病；來源核對後生成，待醫師覆核

四欄文字相符；髓內 ground-glass、邊緣硬化與股骨內翻彎曲採概念圖。rind 箭頭指向外緣帶區，非量測點；右欄為繪製訊號對照，非病例。保留可見／多變限定。AI 視覺 QA 通過，待醫師覆核。

### foot-ankle-soft-tissue-masses

generated — 單一疾病；來源核對後生成，待醫師覆核

三代表囊腫／脂肪／足底筋膜腫塊位置、訊號文字相符；圖為定位概念，不指定精確筋膜束。 AI 視覺 QA 通過，待醫師覆核。

### forearm-fracture-dislocation-eponyms

generated — 單一疾病；來源核對後生成，待醫師覆核

逐欄確認尺／橈骨標籤、近端橈骨頭與遠端橈骨增寬相符；Monteggia 尺骨折＋橈骨頭脫位、Galeazzi 橈骨幹折＋DRUJ、Essex 橈骨頭折＋IOM＋DRUJ 正確。共用於兩篇，未見側別錯位。AI 視覺 QA 通過，待醫師覆核。

### forearm-fracture-dislocation

shared — 與 eponyms 原稿重複的 Monteggia／Galeazzi／Essex-Lopresti 核心比較；共用成品，各保留題目連結。

與 eponyms 原稿重複的 Monteggia／Galeazzi／Essex-Lopresti 核心比較；共用成品，各保留題目連結。

### fracture-terminology

hold — 跨形態、機轉、開放性等不同分類軸的名詞總論，單張易混淆分類層級。

跨形態、機轉、開放性等不同分類軸的名詞總論，單張易混淆分類層級。

### gamekeeper-thumb

generated — 單一疾病；來源核對後生成，待醫師覆核

首版誤畫類肘三骨關節已拒用；第二版改手部定位及單一近端指骨基底撕脫示意。Stener 斷端繞 aponeurosis 邊緣至淺側，未穿透完整層，深淺標示相符。 AI 視覺 QA 通過，待醫師覆核。

### giant-cell-tumor-tendon-sheath

generated — 單一疾病；來源核對後生成，待醫師覆核

腱鞘旁實質結節、T1/T2低訊號、GRE blooming及強化四欄相符，繪製截面非真實影像。 AI 視覺 QA 通過，待醫師覆核。

### giant-cell-tumor

generated — 單一疾病；來源核對後生成，待醫師覆核

第一版多畫骨內藍色關節面且箭頭向上，已拒用；第二版移除假關節面，箭頭改向真正遠端關節下。四欄文字正確、骨骼成熟無開放生長板。採第二次生成版為 selected v1。AI 視覺 QA 通過，待醫師覆核。

### glenoid-labral-lesions

generated — 已讀回来源文案與圖面；待醫師覆核。

v1 en-face混入內外側標籤，v2移除並補Perthes裂隙示意；骨膜破裂／完整與ALPSA內移、Buford前上缺如及MGHL已讀回。

### gout-imaging

generated — 單一疾病；來源核對後生成，待醫師覆核

侵蝕與overhanging edge、tophi、軟骨表面尿酸鹽沉積位置正確；DECT為色彩概念並註偽影，非診斷保證。 AI 視覺 QA 通過，待醫師覆核。

### hand-bone-tumors

generated — 單一疾病；來源核對後生成，待醫師覆核

左髓內病灶膨脹、右骨表面腫塊與完整底部皮質隔開，符合兩病灶定位比較，保留通常與例外。 AI 視覺 QA 通過，待醫師覆核。

### hand-wrist-soft-tissue-masses

generated — 已讀回来源文案與圖面；待醫師覆核。

囊性／腱鞘旁實質／皮下角質／脂肪四種局部示意與5段限定文字已讀回；未畫成MRI真實病例。

### hcc-bone-metastasis

generated — 單一疾病；來源核對後生成，待醫師覆核

修訂版移除全身骨骼與錯位放大連線；四欄溶骨、膨脹軟組織、富血管及骨掃描低估限制正確。掃描器為概念圖，無偽造 uptake。AI 視覺 QA 通過，待醫師覆核。

### hemophilic-arthropathy

generated — 單一疾病；來源核對後生成，待醫師覆核

四欄文字正確；關節血液、滑膜增生含鐵、軟骨及軟骨下破壞、股骨髁間窩圖相符。未加入可逆分期或不會骨贅。 AI 視覺 QA 通過，待醫師覆核。

### hemorrhagic-mass-vs-hematoma

generated — 單一疾病；來源核對後生成，待醫師覆核

四欄文字與圖相符；fluid-fluid level 水平分層、壁上強化結節清楚，標示須警覺而非必惡性。 AI 視覺 QA 通過，待醫師覆核。

### hereditary-multiple-exostoses

generated — 單一疾病；來源核對後生成，待醫師覆核

修訂版改局部骨段，避免第一版突起朝向鄰近關節的誤導。軟骨帽、皮質與髓腔連續標線指向正確，長短不一示意清楚。AI 視覺 QA 通過，待醫師覆核。

### hip-labral-tear

generated — 單一疾病；來源核對後生成，待醫師覆核

四欄讀回正確；盂唇附著於髖臼緣，裂隙達表面、移位片與外側 paralabral cyst 示意對應。 AI 視覺 QA 通過，仍待醫師覆核。

### hypertrophic-osteoarthropathy

generated — 單一疾病；來源核對後生成，待醫師覆核

四欄讀回正確；杵狀指、雙側長骨骨膜新骨、關節症狀與胸腔病灶提示一致。 AI 視覺 QA 通過，仍待醫師覆核。

### infectious-myositis

generated — 單一疾病；來源核對後生成，待醫師覆核

肌肉腫脹與液體敏感序列高訊號、膿瘍液體中心及周邊強化正確；未把無膿瘍當排除感染。 AI 視覺 QA 通過，仍待醫師覆核。

### intramuscular-myxoma

generated — 單一疾病；來源核對後生成，待醫師覆核

肌內邊界清楚病灶、T1低/T2高、fat cap/rim與水腫、可變強化四欄正確；序列圖為示意。 AI 視覺 QA 通過，仍待醫師覆核。

### kienbock-disease

generated — 單一疾病；來源核對後生成，待醫師覆核

月狀骨採獨立形狀示意，未錯標相鄰腕骨；早期X光正常、T1低/T2可變及塌陷退化均讀回正確。顏色非定量硬化分級。 AI 視覺 QA 通過，仍待醫師覆核。

### knee-bone-contusion-patterns

hold — 原稿外翻／內翻、過伸與內外側挫傷分布對應有疑義，須先逐題核對受力方向後再製圖。

原稿外翻／內翻、過伸與內外側挫傷分布對應有疑義，須先逐題核對受力方向後再製圖。

### kummell-disease

generated — 單一疾病；來源核對後生成，待醫師覆核

延遲塌陷、椎體內氣液裂隙、CT vacuum及非單獨確診限制均讀回；裂隙位在椎體內而非椎間盤。 AI 視覺 QA 通過，仍待醫師覆核。

### langerhans-cell-histiocytosis

generated — 單一疾病；來源核對後生成，待醫師覆核

顱骨斜削邊緣、椎體扁平、齒槽骨缺損與長骨骨膜反應均在正確組織；浮牙為支持骨破壞示意。 AI 視覺 QA 通過，仍待醫師覆核。

### lateral-ankle-ligaments

hold — 多韌帶三維走行與損傷順位的解剖筆記，需與實際切面核對；本輪暫緩。

多韌帶三維走行與損傷順位的解剖筆記，需與實際切面核對；本輪暫緩。

### leukemia-skeletal-manifestations

generated — 單一疾病；來源核對後生成，待醫師覆核

四欄文字讀回正確；透亮帶位於生長板幹骺側；骨髓置換T1暗於對照。MRI圖僅訊號示意，並非真實切面。 AI 視覺 QA 通過，仍待醫師覆核。

### lisfranc-injury

generated — 單一疾病；來源核對後生成，待醫師覆核

C1至M2基底連接、fleck片位置、M2與C2同側邊緣對位皆核對正確。採位置方塊圖而非足部寫實解剖，未放無依據間距門檻。 AI 視覺 QA 通過，仍待醫師覆核。

### maisonneuve-fracture

generated — 已讀回来源文案與圖面；待醫師覆核。

粗脛骨在內側、細腓骨在外側；骨折確在近端腓骨，遠端聯合與內側三角韌帶及全長片提醒讀回。

### marfan-syndrome

hold — 原稿混用 1996 major/minor 與 2010 revised Ghent、手術門檻亦需更新；須先釐清診斷版本與跨器官範圍。

原稿混用 1996 major/minor 與 2010 revised Ghent、手術門檻亦需更新；須先釐清診斷版本與跨器官範圍。

### mccune-albright

generated — 單一疾病；來源核對後生成，待醫師覆核

修訂第三欄為抽象內分泌圖示，去除腦下垂體及蒂，避免將典型周邊性性早熟暗示為中樞原因。FD、咖啡斑不規則邊緣、內分泌過度功能與GNAS合子後鑲嵌四點正確。AI 視覺 QA 通過，待醫師覆核。

### medial-epicondyle-avulsion

generated — 已讀回来源文案與圖面；待醫師覆核。

v1漏外側capitellum，v2補其與橈骨頭對位，滑車移至尺骨側；內上髁原位空缺與肱尺間碎片、4段文字讀回。

### medial-meniscus-attachment

hold — 深淺層 MCL、root、meniscotibial 與三聯徵混合；需分切面解剖教材，且原稿簡化活動度／受傷關係待覆核。

深淺層 MCL、root、meniscotibial 與三聯徵混合；需分切面解剖教材，且原稿簡化活動度／受傷關係待覆核。

### meniscal-tear-mri-signs

generated — 已讀回来源文案與圖面；待醫師覆核。

桶柄中央移位與兩端連續示意、矢狀面碎片在PCL前下方，方向前左後右及ACL限制已讀回。
