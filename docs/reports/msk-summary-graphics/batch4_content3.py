from batch4_content import add,source,records,OUT
import json
records.clear()
add('rib-tumor','侵襲性肋骨病灶｜常見 DDx 線索',[
 '轉移：整合原發癌病史與其他骨病灶。','Chondrosarcoma：可見軟骨基質 ring-and-arc 鈣化。','Ewing：年輕族群，骨破壞可伴明顯軟組織腫塊。','CT 看骨與基質，MRI 看範圍；影像重疊時需病理。'],
 [source('Chest wall – a structure underestimated in ultrasonography. Part III: Neoplastic lesions','PMC5769669'),source('Chest wall chondrosarcoma','PMC2760173'),source('Management of soft tissue sarcomas of the chest wall: a comprehensive overview','PMC11170428'),'Carter BW, et al. Imaging Evaluation of Malignant Chest Wall Neoplasms. RadioGraphics 2016;36(5):1285–1306. https://pubmed.ncbi.nlm.nih.gov/27494286/ （2026-09-08：PubMed 摘要讀回。）'],
 'Three equal columns of a curved rib segment. Left nonspecific destructive focus with subtle additional focus icon and clinical-history card. Middle lobulated mass centered on rib with tiny rings/arcs of mineralization. Right large soft tissue mass around disrupted rib, no mineralization required. Broad DDx schematic not diagnostic actual scan. No age threshold, DWI or ADC labels, no patient identifiers.',
 '限縮三種常見方向，不是完整鑑別（骨髓瘤／漿細胞瘤等仍看原稿）。不沿用原稿以 DWI/ADC 二分病名的說法；原引2016 RadioGraphics作者實為Carter等，原筆記誤列Nam，請醫師確認書目。')
add('spondylodiscitis','感染 vs Modic 1｜避免單徵象定論',[
 '兩者皆可有終板旁 T1 低、T2 高訊號。','感染：較支持的線索為終板破壞、椎間盤異常與椎旁／硬膜外膿瘍。','Modic 1：可見較完整的終板輪廓；DWI claw sign 支持退化。','椎間盤強化可重疊，不能單靠強化判定感染。'],
 [source('The advancement of MRI in differentiating Modic type I degenerative changes from early spinal infections','PMC10646657'),source('Spinal disorders mimicking infection','PMC8643376')],
 'Two columns each with two vertebral bodies and one intervening disc in sagittal schematic. Infection left: rough disrupted opposing endplates with small paraspinal collection. Modic1 right: irregular but continuous endplates and subchondral marrow change. DWI claw sign is text only; do not invent gadolinium enhancement diagram or claw-shaped literal object. Bottom wide shared caution.',
 '原文「感染獨家標記」「Modic不強化」過度絕對。新图採重疊與整體判讀，請醫師同步覆核原concept。'.replace('图','圖'))
(OUT/'batch4-content3.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf-8')
# Remove the provisional infection-only sharing; this concept now has a dedicated DDx.
p=OUT/'batch4-content2.json'
items=json.loads(p.read_text(encoding='utf-8'))
for r in items:
    if r['slug']=='tb-spondylitis':r['shared']=[]
p.write_text(json.dumps(items,ensure_ascii=False,indent=2),encoding='utf-8')
print('content3',len(records))
