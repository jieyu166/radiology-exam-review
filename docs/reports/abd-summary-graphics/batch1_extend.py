from pathlib import Path
import json
p=Path(__file__).with_name('batch-1-content.json')
d=json.loads(p.read_text(encoding='utf-8'))
holds={
'abdominal-organ-vertebral-levels':'多器官椎體定位解剖表，非單一疾病或常見 DDx；不縮成疾病圖。',
'adnexal-tumor-claw-sign':'跨器官起源判定徵象與技術；需要保留多平面解剖及陷阱，不宜濃縮成單一病圖。',
'adpkd-diagnostic-criteria':'年齡、家族史與不同基因型的診斷／排除門檻交織，屬診斷標準表；保留完整筆記覆核。',
'adrenal-imaging':'多病灶、內分泌表現與技術混合，部分舊比例需覆核；本批另做 adrenal-adenoma 與 ACC，不能宣稱覆蓋全篇。',
'adrenal-incidentaloma-washout':'涉及 incidentaloma 風險分層、washout 技術及處置，單用門檻易誤將 pheochromocytoma 等判為 adenoma；不製作脫離情境的門檻圖。',
'adrenal-lesions':'多疾病綜合與重複影像技術內容，非精簡單一疾病；另有 adenoma／ACC 圖但未覆蓋本篇全部範圍。',
'appendix-anatomy':'闌尾解剖、位置及淋巴引流，非疾病或 DDx。',
'bclc-hcc':'分期、肝功能、體能與治療選擇交織；須核對現行完整版本，不適合本次單病影像圖。',
'bladder-cancer-ajcc8-staging':'AJCC 分期表需完整保留 T/N/M 層次；非本次影像疾病摘要範圍。',
'bosniak-classification':'Bosniak 版本、壁／分隔厚度、結節定義與追蹤交織，不截取少數門檻以免誤分類。',
'bowel-wall-layers':'正常腸壁解剖層次，非疾病或 DDx。',
'bowel-wall-us-gut-signature':'正常US五層與組織界面技術，非疾病或 DDx。',
'cervical-cancer-staging':'癌症分期、多器官侵犯與淋巴結判定，須完整版本覆核；不濃縮成少數影像徵象。',
'ceus-liver-nodule-patterns':'CEUS 多期判讀與 LI-RADS 適用族群交織，原稿概括所有背景需修正；不能只以 washout 做無條件良惡性圖。',
'ceus-microbubble-agents':'藥劑、成分與技術範圍，非單一疾病或 DDx。',
'chemical-shift-artifact':'MRI 物理與偽影技術，非疾病或 DDx。',
'chemical-shift-mri':'MRI 技術與跨器官應用，非疾病或 DDx。',
'cholangiocarcinoma-precursors':'BilIN／IPNB 前驅病變分類與最常見敘述須先釐清；本輪不把未核實優先次序畫入圖。',
'cirrhotic-liver-nodules':'再生、異生、早期HCC跨病理連續光譜與多模態分期，資訊量超過本次4–6點圖的安全範圍。',
'colorectal-cancer-screening':'依年代、國家與風險分層的篩檢指南，不是疾病影像摘要。',
'congenital-hydronephrosis':'產前／產後 UTD、UTI、VUR、追蹤與介入條件混合；需完整年齡風險分層，不做簡化處置圖。',
'contrast-enhanced-ultrasound':'對比劑物理、技術與適應症，非疾病／DDx。',
'contrast-induced-aki':'CA-AKI／CI-AKI 因果、腎功能門檻、給藥及預防處置複雜，須完整指南版本覆核。',
'contrast-media-safety':'孕哺、腎功能、過敏與年代指南混合；少數要點圖易造成不完整用藥建議。',
'ct-urography':'多期掃描與 split-bolus 協定，屬技術而非疾病／DDx。',
'double-contrast-barium-study':'雙重對比原理與操作技術，非單一疾病／DDx。',
'acute-mesenteric-ischemia':'原筆記將保留強化與可逆、pneumatosis與不可逆過度直接對應，且混合處置；需先醫師重整分型與腸活性判斷，暫不生成可能誤導急症決策的圖。'
}
for slug,reason in holds.items(): d[slug]={'title':slug+'｜暫緩圖像','hold':reason}
def add(slug,title,points,source,**kw): d[slug]=dict(title=title,points=points,source=source,**kw)
add('acquired-cystic-kidney-disease','ACKD｜後天性囊性腎病',
['背景：CKD／ESRD；透析年數越久越常見','腎臟正常大小或縮小，出現多發囊腫','併發症：囊腫出血或感染','腎臟惡性腫瘤風險增加'],
'NIDDK. [Acquired Cystic Kidney Disease](https://www.niddk.nih.gov/health-information/kidney-disease/acquired-cystic-kidney-disease)，2015年檢閱之官方衛教頁。',access='官方網頁定義、PKD比較與併發症段落全文',qualifier='囊腫與原有CKD相關，不能把透析說成直接病因；不呈現族群固定百分比或篩檢處方。',layout='Four simple cards, two small kidneys containing fluid cysts, a timeline icon, small hemorrhage/infection icons, an alert for solid nodule. Do not make the kidneys enlarged like ADPKD.')
add('acute-appendicitis-imaging','急性闌尾炎｜Acute appendicitis',
['從盲腸延伸的盲端管狀結構','US：腫脹、難以壓扁','CT：壁增厚與周圍脂肪發炎','結合臨床；單一徵象不足以確診'],
'Doria AS, et al. [Imaging As An Aid To The Diagnosis Of Acute Appendicitis](https://pmc.ncbi.nlm.nih.gov/articles/PMC4170352/)，文章公開索引之 US 與 CT 段落。',layout='Simple separate blind-ending tubular appendix extending from a short cecum; swollen wall and pink surrounding fat. No whole abdomen, no diameter measurements, no fake scans.')
add('acute-cholecystitis','急性膽囊炎｜結石性 vs 無結石性',
['Calculous：膽囊結石合併發炎徵象','Acalculous：無結石，常見於重症背景','共同線索：膽囊擴張、壁增厚、周圍液體','壁增厚非專一；須結合臨床'],
'[Accuracy of ultrasonography in the diagnosis of acute calculous cholecystitis: review of the literature](https://pmc.ncbi.nlm.nih.gov/articles/PMC3711721/)；[What imaging modalities should be considered in suspected acute acalculous cholecystitis?](https://pmc.ncbi.nlm.nih.gov/articles/PMC12630445/)；[Recent advances in management of acalculous cholecystitis](https://pmc.ncbi.nlm.nih.gov/articles/PMC6194724/)。',reason='與 [[concepts/acalculous-cholecystitis]] 合併兩類比較；只畫辨識線索，非診断或處置流程。',layout='Two columns with standalone gallbladders: left contains clearly visible stones, right contains NO stones and a small ICU monitor icon. Both thick walls and a little outside fluid. Shared two bottom lines; do not imply that stone absence rules out cholecystitis.')
d['acalculous-cholecystitis']={'title':'無結石性膽囊炎｜共用比較圖','shared':'acute-cholecystitis','reason':'與急性結石性膽囊炎共用圖，突顯有無結石、重症背景及共同非專一徵象。'}
add('acute-hepatitis-us','急性肝炎｜US 線索',
['肝臟可腫大','Starry sky：低回音背景中門脈壁明亮','可伴膽囊壁水腫增厚','US 徵象非專一；須結合臨床與血清檢驗'],
'Arooj S, et al. [An acute viral hepatitis epidemic: does ultrasound help the pediatrician?](https://pmc.ncbi.nlm.nih.gov/articles/PMC7944630/). BMC Research Notes 2021;14. DOI 10.1186/s13104-021-05510-1。',qualifier='該研究主要為兒童 HAV／HEV，不將其效能泛化至所有肝炎；未沿用原筆記互相矛盾的敏感度敘述。',layout='Liver icon and a separate schematic dark field with branching bright portal tract walls, never a fake ultrasound image. Gallbladder edema shown without stones. Avoid claiming starry sky is diagnostic.')
add('acute-pyelonephritis','急性腎盂腎炎｜CT 線索',
['腎臟可腫大，腎周脂肪發炎','CECT：楔形低強化區','Striated nephrogram：條紋狀強化','影像需結合感染症狀與檢驗'],
'[Role of CT in Pyelonephritis: A Comprehensive Pictorial Review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12374602/)；[CT and MRI in Urinary Tract Infections: A Spectrum of Different Imaging Findings](https://pmc.ncbi.nlm.nih.gov/articles/PMC7824127/)。',qualifier='楔形低強化與條紋 nephrogram 均非單一病因專屬；另可對照 [[concepts/renal-infarction]]。不標註特定期相或將徵象當成必有。',layout='Conceptual kidney cross sections: one pale wedge with broad cortical base and tip toward renal sinus; one with alternating radial pale bands. Explicitly schematic, no CT texture; no invented peripheral rim sign.')
add('adenomyosis-mri','子宮肌腺症｜Adenomyosis',
['Junctional zone：增厚、邊界不清','T2：低訊號區夾雜高訊號小點','出血灶：可呈 T1 高訊號','暫時性子宮收縮可模仿局部病灶'],
'Agostinho L, et al. [MRI for adenomyosis: a pictorial review](https://pmc.ncbi.nlm.nih.gov/articles/PMC5707223/). Insights into Imaging 2017;8:549–556. DOI 10.1007/s13244-017-0576-z。',qualifier='不將junctional zone厚度視為單一確診條件；保留局部收縮陷阱。',layout='Use a simple uterus cross-section with dark thick inner myometrial zone outside central endometrial cavity, scattered tiny bright gland foci. No fake MRI, no measurements, no arrows into bladder or cervix.')
p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
