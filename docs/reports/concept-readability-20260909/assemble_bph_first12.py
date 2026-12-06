import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REPORT = ROOT / 'docs/reports/concept-readability-20260909'
IDS = ['ajcc-head-neck-8th', 'ata-thyroid-guideline', 'bilateral-enlarged-kidneys-ddx', 'bladder-anomalies', 'child-abuse-imaging', 'congenital-adrenal-hyperplasia', 'congenital-hydronephrosis', 'congenital-sensorineural-hearing-loss', 'congenital-syphilis-skeletal', 'cross-fused-renal-ectopia', 'croup-steeple-sign', 'desmoplastic-small-round-cell-tumor']
DEST = {
 'ajcc-head-neck-8th': ['第一層：p16 陽性口咽癌為何獨立？／第二層：cN 與 pN 回答不同問題', '第三層：影像按原發灶、淋巴結、周圍侵犯讀／待核對', '第一層／回頭檢查自己是否混用了系統／T 分期待核對'],
 'ata-thyroid-guideline': ['型態模式是什麼意思？／第二步 FNA 表', '第一步：辨識原稿列出的 high suspicion 線索／待核對分類', '第三步：影像判斷之後，還有哪些資訊？／版本與最大徑'],
 'bilateral-enlarged-kidneys-ddx': ['第一站 DDx 表／第二站 NR 定義與分布', '第三站 US、CT、MRI／第四站 Wilms／來源訊號差異待核對', 'NR 四狀態、症候群、關聯數字／治療篩檢待核對'],
 'bladder-anomalies': ['五個位置導向小節／末段位置比較表', '膀胱頂、末端輸尿管、整體形態、UVJ、bladder ear 各節', '各疾病小節內的漏尿、阻塞、感染、腎功能、追蹤'],
 'child-abuse-imaging': ['開場臨床線索／第一站完整評估／第二站腦部', '第三站 skeletal survey／第四站模仿病變／CT-MRI 待核對', '第一站多專科與再受虐風險／骨折特異性表'],
 'congenital-adrenal-hyperplasia': ['CAH 酵素與生化路徑／第一步 US', '第一步肢長肢寬、形態／第二步生化與正常 US 限制', '第三步 TART 與腎上腺腫瘤／比例適用範圍待核對'],
 'congenital-hydronephrosis': ['第一層自然史與病因／第三層目標／UTI 待核對', '第二層 UTD 六參數／第三層孕週門檻／病因表', 'UTD 8 學會、發生率、產後評估／治療與 VCUG 待核對'],
 'congenital-sensorineural-hearing-loss': ['第一步模態／第二步 LVA／第三步耳蝸分型', '第二至第五步：LVA、骨迷路、神經、症候群、後天 DDx', '新生兒與波動聽損開場／基因與頭傷／人工耳蝸限制'],
 'congenital-syphilis-skeletal': ['第一步骨幹端三徵象與骨膜／病理性骨折', '第二步對稱與 DDx／第三步感染活動限制／同名徵象待核對', '第三步無症狀比例／把骨骼放回整體疾病'],
 'cross-fused-renal-ectopia': ['拆解 crossed/fused/ectopia／第二步馬蹄腎／第三步六型', '第一步位置與輸尿管／第二步中線關係／第四步內疝陷阱', '定義、分型、輸尿管追蹤、併發症各節合併重複'],
 'croup-steeple-sign': ['第一步病因與位置／第二步正側位／第四步年齡病程', '第二步 shoulders／第三步 DDx／不典型比例與解剖絕對句待核對', '第四步年齡、季節、比例、Westley、處置摘要'],
 'desmoplastic-small-round-cell-tumor': ['開場情境／病理名稱／第一步族群／預後誤解', '第二步 CT-MRI、播散及器官關係／第三步 DDx 表', '病理確認／第三步 DDx／常見誤解與回顧'],
}

def quotes(text):
    return re.findall(r'(?m)^>[^\n]*(?:\n>[^\n]*)*', text)

def definitions(text):
    return re.findall(r'(?m)^\[\^[^\]]+\]:[^\n]*(?:\n(?: {4}|\t)[^\n]*)*', text)

def dataviews(text):
    return re.findall(r'```dataview\b[^\n]*\n[\s\S]*?```', text)

inventory = {x['id']: x for x in json.loads((REPORT / 'inventory.json').read_text(encoding='utf-8-sig'))}
batch = 'first12'
if '--second' in sys.argv:
    batch = 'second12'
    IDS = json.loads((REPORT/'assignments.json').read_text(encoding='utf-8-sig'))['bph'][12:24]
    DEST = json.loads((REPORT/'bph-second12-destinations.json').read_text(encoding='utf-8'))
if '--third' in sys.argv:
    batch = 'third12'
    IDS = json.loads((REPORT/'assignments.json').read_text(encoding='utf-8-sig'))['bph'][24:36]
    DEST = json.loads((REPORT/'bph-third12-destinations.json').read_text(encoding='utf-8'))
if '--fourth' in sys.argv:
    batch = 'fourth12'
    IDS = json.loads((REPORT/'assignments.json').read_text(encoding='utf-8-sig'))['bph'][36:48]
    DEST = json.loads((REPORT/'bph-fourth12-destinations.json').read_text(encoding='utf-8'))
errors, results = [], []
for slug in IDS:
    source = ROOT / inventory[slug]['source']
    sha = hashlib.sha256(source.read_bytes()).hexdigest()
    assert sha == inventory[slug]['sha256'], f'Original changed: {slug}'
    original = source.read_text(encoding='utf-8-sig')
    bodypath = REPORT / 'bodies' / f'{slug}.md'
    body = bodypath.read_text(encoding='utf-8')
    for a,b in {'较大':'較大','年龄':'年齡','范围':'範圍','一项':'一項','又称':'又稱','補齐':'補齊','表现':'表現','三聯与':'三聯與','增强':'增強','改写':'改寫','简写':'簡寫','凭':'憑'}.items():
        body=body.replace(a,b)
    for a, b in {'可见':'可見','线索':'線索','後续':'後續','后续':'後續','约':'約','双側':'雙側','單独':'單獨','确认':'確認','来自':'來自','检查':'檢查','终點':'終點','简写':'簡寫','原题':'原題','找异位':'找異位','只凭':'只憑','血流与':'血流與','预後':'預後','原稿称':'原稿稱','较明显':'較明顯','較明显':'較明顯','機转':'機轉'}.items():
        body = body.replace(a,b)
    bodypath.write_text(body, encoding='utf-8')
    name = re.search(r'^name: (.+)$', original, re.M).group(1)
    specialty = re.search(r'^subspecialty: (.+)$', original, re.M).group(1)
    blocks = quotes(original)
    images = [b for b in blocks if '![' in b and '[!info]' in b]
    oldnotes = [b for b in blocks if b not in images and '[!question]' not in b]
    questions = [b for b in blocks if '[!question]' in b]
    footnotes = definitions(original)
    dvs = dataviews(original)
    uncertain = re.search(r'(?ms)^## 待核對[^\n]*\n(.*?)(?=^## |\Z)', body)
    uncertainty = uncertain.group(1).strip() if uncertain else ''
    status = 'needs-source-verification' if uncertainty else 'needs-physician-review'
    out = '\n'.join(['---', f'source_concept: {slug}', f'source_sha256: {sha}', 'publish: false', 'review_status: needs-physician-review', f'name: {name}', f'subspecialty: {specialty}', '---', '', f'# {name}', '', f'原始概念：[[concepts/{slug}]]', '', '> [!warning] 教學改寫草稿・待醫師覆核', '> 本次沿用原稿引用，未逐項重新查證。下方來源文字所載的既往查證日期屬原稿記錄，不代表本次重新讀過來源。只借用先建立問題、再逐步解釋的教學方法，不將醫學內容歸於李宏毅。', ''])
    if images:
        out += '\n' + '\n\n'.join(images) + '\n'
    out += '\n' + body.strip() + '\n'
    if oldnotes:
        out += '\n## 原有考點（原樣保留）\n\n原考點保留供比對；若與上方待核對區相關，仍待醫師與原始來源覆核。\n\n' + '\n\n'.join(oldnotes) + '\n'
    out += '\n## 原有參考來源（原樣保留）\n\n' + '\n'.join(footnotes) + '\n'
    if questions:
        out += '\n## 原有題目（原樣保留）\n\n' + '\n\n'.join(questions) + '\n'
    legacy_links = [t for t in re.findall(r'\[\[([^\]|]+)(?:\|[^\]]*)?\]\]', '\n'.join(blocks)) if not t.startswith('concepts/')]
    if legacy_links:
        out += '\n原題／原註記的舊式 wikilink 依原樣保留；改寫正文請使用 ' + '、'.join(f'[[concepts/{t}]]' for t in legacy_links) + ' 回到原始概念，避免同名草稿造成歧義。\n'
    out += '\n## 考題\n\n' + '\n\n'.join(dvs) + '\n'
    draft = ROOT / 'vault/concept-rewrites' / f'{slug}.md'
    draft.parent.mkdir(parents=True, exist_ok=True)
    draft.write_text(out, encoding='utf-8')
    destinations = DEST[slug]
    mapping = [{'source_section':'標題後導讀', 'destination':re.search(r'^## (.+)$', body,re.M).group(1), 'operation':'以原稿情境建立判讀問題，重新組織學習順序'}]
    for h in re.findall(r'^#{2,3} (.+)$', original, re.M):
        if slug == 'necrotizing-enterocolitis' and h.startswith('X 光'): dest = '第二站連續平片、三種異常氣體、Duke與包裹氣體'
        elif slug == 'necrotizing-enterocolitis' and h.startswith('超音波'): dest = '第三站US血流、腸壁氣體、PVG與積液；準確度待核對'
        elif slug == 'necrotizing-enterocolitis' and h.startswith('其他模態'): dest = '第四站CT及急性/後續灌腸時點'
        elif slug == 'necrotizing-enterocolitis' and h.startswith('鑑別診斷'): dest = '第五站DDx比較表與原CT題候選'
        elif slug == 'meckel-diverticulum' and h.startswith('補充'): dest = '第一層真性憩室／第二層敏感度／第三層憩室炎／第四層無症狀與年齡'
        elif 'Summary' in h: dest = destinations[0]
        elif '臨床' in h: dest = destinations[2]
        elif '參考' in h: dest = '原有參考來源（每條腳註定義原樣保留）'
        elif h == '考題': dest = '考題（Dataview 原樣保留）'
        elif h == '題目': dest = '原有題目（question callout 原樣保留）'
        elif '骨折特異性' in h: dest = '第三站骨折特異性表；鎖骨矛盾原主張另列待核對'
        else: dest = destinations[1]
        mapping.append({'source_section':h,'destination':dest,'operation':'獨特內容保留；重複重點合併，來源及原題塊不改寫' if '原樣' not in dest else '原样保留'.replace('样','樣')})
    entry = {
        'id':slug,'source_sha256':sha,'draft':draft.relative_to(ROOT).as_posix(),'status':status,
        'preserved_sections':mapping,
        'merged_repetitions':['開頭、Summary、影像與臨床段重複的定義／鑑別／數值，整併進逐步判讀；歷史考點及題目仍完整保留。'],
        'uncertainties':[uncertainty] if uncertainty else [],'new_sources':[],
        'coverage_notes':['逐篇閱讀完整原稿後撰寫，重新組織全篇主體，不採通用前言加原文。','人工逐節讀回定義、影像、臨床、數值與限定語；重大原稿疑義保留原主張並集中待核對，未自行當成已查證修正。','所有既有腳註、圖片 callout、note/question callout 與 Dataview 原樣保留；原稿未覆寫。','未新增醫學文獻或宣稱來源重新 verified；結構驗證不等於醫師覆核。'],
        'question_count':len(questions),'image_count':len(images),'footnote_count':len(footnotes),
        'legacy_original_block_links':legacy_links,
        'manual_readback':{'completed':True,'scope':destinations,'clinical_approval':False},
    }
    (REPORT / 'reports').mkdir(exist_ok=True)
    (REPORT / 'reports' / f'{slug}.json').write_text(json.dumps(entry, ensure_ascii=False, indent=2)+'\n',encoding='utf-8')
    fail=[]
    if hashlib.sha256(source.read_bytes()).hexdigest()!=sha: fail.append('source_hash')
    for label, chunks in [('quote',blocks),('footnote',footnotes),('dataview',dvs)]:
        if any(b not in out for b in chunks): fail.append(label+'_not_verbatim')
    defs=set(re.findall(r'^\[\^([^\]]+)\]:',out,re.M))
    uses=set(re.findall(r'\[\^([^\]]+)\](?!:)',out))
    if uses-defs:fail.append('dangling_footnotes:'+str(uses-defs))
    for target in re.findall(r'\[\[([^\]|]+)(?:\|[^\]]*)?\]\]',out):
        if target in legacy_links:
            if not (ROOT/'vault/concepts'/f'{target}.md').is_file(): fail.append('legacy_wikilink:'+target)
        elif not target.startswith('concepts/') or not (ROOT/'vault'/f'{target}.md').is_file(): fail.append('wikilink:'+target)
    if re.search(r'^(concepts|aliases):',out,re.M):fail.append('duplicate_index')
    errors.extend([{'id':slug,'error':f} for f in fail])
    results.append({'id':slug,'status':status,'checks_passed':not fail,'source_sha256':sha,'draft_bytes':draft.stat().st_size,'questions':len(questions),'images':len(images),'footnotes':len(footnotes)})
validation={'batch':'bph-'+batch,'count':len(results),'errors':errors,'results':results,'clinical_approval':False,'source_reverification':False}
(REPORT/f'bph-{batch}-validation.json').write_text(json.dumps(validation,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(validation,ensure_ascii=False,indent=2))
raise SystemExit(bool(errors))
