# ABD summary graphics — batch 3 QA

本批 63 篇逐項處理：37 張新圖、2 篇限定共用、24 篇暫緩。全部仍待醫師覆核，publish: false；未改原概念或題目，未上傳 Cloudflare 或發布網站。

## 查證與範圍

- 生成前按原概念範圍挑選4–5個穩定辨識點，實際讀取 primary publisher／PMC／PubMed 回傳的文章段落、研究摘要或圖說。逐brief列出文章級網址、文案與存取層級；部分直接open遭reCAPTCHA，已用可讀搜尋索引正文／圖說並如實標示，未宣稱直接全文通讀。
- 這是精簡圖片文案查核，不等同 radiology-topic-research 五平台完整 Note v5 研究；沒有代登入或下載 PDF。
- 廣泛原概念中限縮的圖稿：mesenteric-omental-cyst 僅淋巴管畸形、ovarian-tumors-imaging 僅dermoid、pediatric-neuroblastic-tumors 以neuroblastoma為主、pediatric-presacral-masses 限三種先天性鑑別；完整原題仍留 wikilink 覆核。
- pancreatic-anatomic-variants 共用divisum，未涵蓋annular pancreas；pcos-mri 共用PCOM/PCOS角色圖，未代表MRI訊號與舊閾值均已驗證。
- 圖片由內建imagegen逐張生成，每張複製入workspace後以view_image實際讀回；選用版本見下表。

## 選用版本與逐張 QA

| 概念 | 圖稿 | 讀回結果 |
| --- | --- | --- |
| inflammatory-bowel-disease | abd-inflammatory-bowel-disease-v3.png | 四句正確；v1/v2解剖與箭頭不合格，v3改局部截面，UC黏膜紅線、Crohn全壁與狹腔及跨壁通道可讀。 |
| ivc-leiomyosarcoma | abd-ivc-leiomyosarcoma-v1.png | 四句正確；管壁來源、腔內外腫塊與壞死、側枝示意可讀。 |
| klatskin-tumor | abd-klatskin-tumor-v1.png | 已讀圖：Y 形匯流狹窄、上游擴張與管周強化的概念卡，四句清楚；未畫分期或完整膽道。 |
| krukenberg-tumor | abd-krukenberg-tumor-v1.png | 四句正確；雙側實質為主含小囊腔、亮囊壁示意清楚；保留原發灶判讀限制。 |
| malrotation-volvulus | abd-malrotation-volvulus-v2.png | 四句正確；v2移除錯誤大腸背景，只保留局部corkscrew與whirlpool，未指定旋轉方向。 |
| meckel-diverticulum | abd-meckel-diverticulum-v1.png | 主圖清楚呈對腸繫膜側盲端與連接頸；四句正確，定位及發炎示意可讀。 |
| meconium-ileus | abd-meconium-ileus-v2.png | v1完整腸道錯接未選；v2四局部卡讀回正確，microcolon與胎便充盈缺損可讀。 |
| medullary-nephrocalcinosis | abd-medullary-nephrocalcinosis-v3.png | 鈣化確實位於髓質；v2移除未核實離子機轉圖，v3將聲影由錯誤橫紋改連續陰影；四句正確。 |
| meigs-syndrome | abd-meigs-syndrome-v1.png | 三聯症與切除後消退文字正確；獨立器官示意不暗示積液單側必要性。 |
| melioidosis | abd-melioidosis-v1.png | 四句正確；肝脾多發膿瘍與多房形態可讀，保留蜂窩非專一。 |
| mesenteric-lymphoma-ultrasound | abd-mesenteric-lymphoma-ultrasound-v1.png | 已讀圖：上下淋巴結腫塊包繞中間腸繫膜脂肪與血管，血管口徑保留；四點文字清楚，屬示意而非真實超音波。 |
| mesenteric-omental-cyst | abd-mesenteric-omental-cyst-v1.png | 已讀圖：多房囊區、細隔及沿血管間隙延伸一致；保留囊壁分隔可強化，明確限淋巴管畸形。 |
| mirizzi-syndrome | abd-mirizzi-syndrome-v1.png | 已讀圖：結石位於膽囊頸／管而非 CHD 腔內，外壓凹陷與近端擴張清楚；四句正確。 |
| necrotizing-enterocolitis | abd-necrotizing-enterocolitis-v2.png | 已讀圖：氣體分別在腸壁、肝內門脈分支及腸管外；v1 漏臨床背景，v2 已補，四句清楚。 |
| neonatal-bowel-atresia-bubble-signs | abd-neonatal-bowel-atresia-bubble-signs-v1.png | 已讀圖：1／2／3 個分類圓泡與胃、十二指腸、空腸標籤正確；非真實平片，臨床限制保留。 |
| ogilvie-syndrome | abd-ogilvie-syndrome-v1.png | 已讀圖：近端結腸擴張、遠端較細，未畫機械性堵塞；四點文字及英文一致。 |
| ovarian-granulosa-cell-tumor | abd-ovarian-granulosa-cell-tumor-v1.png | 已讀圖：囊實混合、多囊與囊內出血呈局部概念圖，子宮內膜條帶及四句均可辨識。 |
| ovarian-mass-benign-vs-malignant | abd-ovarian-mass-benign-vs-malignant-v1.png | 已讀圖：薄壁單純液體、附壁乳突／不規則分隔與血脂碎屑三種模仿物一致；標可疑而非確診，US→MRI 條件清楚。 |
| ovarian-tumors-imaging | abd-ovarian-tumors-imaging-v2.png | 已讀圖：v2 將 Rokitansky 結節明確附壁，脂抑後改深灰以示訊號下降；四句正確，僅 dermoid 子題。 |
| pancreas-divisum | abd-pancreas-divisum-v1.png | 已讀圖：以流程卡表示兩條互不相連的引流路徑，CBD 指向 major papilla；乳頭圖標僅流程終點，非精確解剖剖面。四句一致。 |
| pancreatic-cystic-lesions | abd-pancreatic-cystic-lesions-v1.png | 已讀圖：serous 微囊中央疤痕、MCN 不交通、IPMN 細頸交通及 pseudocyst 胰臟炎背景四欄一致。 |
| pancreatic-ipmn | abd-pancreatic-ipmn-v1.png | 已讀圖：主胰管擴張、分支葡萄囊交通、mixed 兩者皆有，三型未畫轉變箭頭；第四句清楚。 |
| pancreatic-neuroendocrine-tumors | abd-pancreatic-neuroendocrine-tumors-v1.png | 已讀圖：邊界清楚結節、強化、中央囊變與低血管性例外四格一致，未冒充 CT/MRI。 |
| papillary-necrosis | abd-papillary-necrosis-v2.png | 已讀圖：v1 將 ball-on-tee/lobster-claw 解剖與對比劑形狀混淆，v2 改純對比劑形態符號；壞死腔與脫落充盈缺損保留，四句正確。 |
| paraduodenal-hernia | abd-paraduodenal-hernia-v2.png | 已讀圖：v1 血管圖標有誤連接，v2 改彼此不相通的紅藍地標線；囊袋狀腸叢集與四句清楚，方位由文字限定。 |
| parasitic-leiomyoma | abd-parasitic-leiomyoma-v1.png | 已讀圖：肌瘤與子宮分離，血供來自上方周圍組織；四句含影像不能排肉瘤限制。 |
| passive-hepatic-congestion | abd-passive-hepatic-congestion-v2.png | 已讀圖：v1 多加反向虛線，v2 移除後僅右心房→IVC→肝靜脈逆流；斑駁肝與四句一致，波形僅圖標。 |
| pediatric-intussusception-types | abd-pediatric-intussusception-types-v1.png | 已讀圖：左側較大套疊與右側較短細暫時性小腸套疊，蠕動及追蹤提示均完整，未加入絕對尺寸／治療閾值。 |
| pediatric-neuroblastic-tumors | abd-pediatric-neuroblastic-tumors-v2.png | 已讀圖：v2 移除血管誤連接的細分支，保留腫塊包繞兩條獨立粗管；鈣化、來源與 MRI 角色五句完整。 |
| pediatric-presacral-masses | abd-pediatric-presacral-masses-v1.png | 已讀圖：畸胎瘤混合成分、meningocele 細頸交通及 tailgut 多房液體清楚；僅局部示意，未畫錯誤薦骨切面。 |
| pelvic-congestion-syndrome | abd-pelvic-congestion-syndrome-v1.png | 已讀圖：子宮旁迂曲靜脈與獨立逆流圖標，未畫腎／髂靜脈複雜路徑；四句含管徑不足以診斷限制。 |
| peripheral-nerve-sheath-tumor-mri-signs | abd-peripheral-nerve-sheath-tumor-mri-signs-v1.png | 已讀圖：神經連續、T2 中央暗周邊亮、多小環與周圍脂肪四卡正確；不以徵象直接分良惡性。 |
| peritoneal-inclusion-cyst | abd-peritoneal-inclusion-cyst-v1.png | 已讀圖：正常卵巢被不規則分隔液體包圍，液區沿鄰近輪廓塑形，沒有厚圓包膜；四句一致。 |
| placenta-accreta-spectrum | abd-placenta-accreta-spectrum-v1.png | 已讀圖：四項以抽象局部符號呈現，避免侵犯分級或偽造胎兒子宮剖面；五句及單一徵象不足限制清楚。 |
| polycystic-ovary-syndrome | abd-polycystic-ovary-syndrome-v2.png | 已讀圖：v2 移除導向 US 的誤導箭頭與分子裝飾，清楚標示 US 未必需要；PCOM 不等同 PCOS 與青少年限制完整。 |
| portal-hypertension-collaterals | abd-portal-hypertension-collaterals-v1.png | 已讀圖：三條文字引流路徑正確且互不誤接；圖標僅器官提示，未冒充完整血管地圖。 |
| portal-hypertension-us | abd-portal-hypertension-us-v1.png | 已讀圖：離肝箭頭朝肝外，門脈→體循環及脾／腹水為獨立圖標；四句保留可見與支持線索，未列絕對閾值。 |

## 重畫與版本保留

未選用版本保留供追查，不納入選用manifest。重畫原因包括：IBD 狹窄位置／瘻管與腸腔示意、malrotation 完整腸道錯誤、meconium ileus 錯誤迴盲結構、nephrocalcinosis 多加離子機轉與錯誤聲影、NEC 遺漏臨床背景、papillary necrosis 把對比劑形狀與乳頭解剖反置、paraduodenal hernia／neuroblastoma 血管誤連、congestive hepatopathy 反向虛線、dermoid附壁結節／脂抑亮度、PCOS臨床條件到US的誤導箭頭。所有修圖prompt保留。

## 需優先醫師覆核的原內容

- [[concepts/polyposis-syndromes-gi]]：Cronkhite–Canada無惡性風險的原句與2020回顧Complications不一致，已hold。[實讀來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC7603875/)
- [[concepts/peritoneal-lymphoma]]：primary peritoneal lymphoma不宜直接等同PEL並一概限制為無腫塊腹水，已hold；2024原始病例明示孤立腹膜／網膜／腸繫膜病灶。[實讀來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC11079986/)
- [[concepts/pediatric-liver-tumors]]：年齡層、舊命名及多個診斷／治療絕對語混合，維持hold，另連結主線HB/HCC圖僅供限定子題。

## 新鮮驗證

`batch3-complete.py` 重新檢查：63個原concept SHA-256皆與assignment相符；63brief必要frontmatter、所有wikilink與選用圖片SHA皆通過；generated=37、shared=2、hold=24，errors=[]、missing=[]。題目連結解析涵蓋YAML block及inline陣列。此驗證不代替醫師診斷內容核准。
