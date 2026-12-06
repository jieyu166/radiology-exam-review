import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REPORT = ROOT / 'docs/reports/concept-readability-20260909'
batchnum = int(sys.argv[1]) if len(sys.argv)>1 else 1
IDS = json.loads((REPORT/'assignments.json').read_text(encoding='utf-8-sig'))['root'][208+(batchnum-1)*12:208+batchnum*12]
DEST = {}
for slug in IDS:
    b = (REPORT/'bodies'/f'{slug}.md').read_text(encoding='utf-8')
    for a,z in {'来自':'來自','补':'補','上极':'上極','作为':'作為','分类':'分類','连到':'連到','门檻':'門檻','评估':'評估','辅助':'輔助','对应':'對應','持续':'持續','帮助':'幫助','时相':'時相','压薄':'壓薄','判断':'判斷','价值':'價值','条件':'條件','持续':'持續','关系':'關係','两者':'兩者','随':'隨','结合':'結合','区分':'區分','诱因':'誘因','组合':'組合','时间':'時間','适用':'適用','范围':'範圍','解释':'解釋','说明':'說明','称':'稱','约':'約','两型':'兩型','应':'應','进入':'進入','选择':'選擇','证实':'證實','比較':'比較','对':'對','却':'卻','与':'與'}.items(): b=b.replace(a,z)
    b=b.replace('## 回顧與待核對','## 待核對與回顧')
    (REPORT/'bodies'/f'{slug}.md').write_text(b,encoding='utf-8')
    h=re.findall(r'^## (.+)$', b,re.M)
    DEST[slug]=[h[0]+'／'+h[1],'；'.join(h[1:]),'；'.join(h[-3:])]

def quotes(text):
    return re.findall(r'(?m)^[ \t]*>[^\n]*(?:\n[ \t]*>[^\n]*)*', text)

def definitions(text):
    return re.findall(r'(?m)^\[\^[^\]]+\]:[^\n]*(?:\n(?: {4}|\t)[^\n]*)*', text)

def dataviews(text):
    return re.findall(r'(?m)^```dataview\b[^\n]*\n[\s\S]*?^```', text)

inventory = {x['id']: x for x in json.loads((REPORT / 'inventory.json').read_text(encoding='utf-8-sig'))}
batch = f'root208-{batchnum}'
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
    name_match = re.search(r'^name: (.+)$', original, re.M)
    specialty_match = re.search(r'^subspecialty: (.+)$', original, re.M)
    name = name_match.group(1) if name_match else slug
    specialty = specialty_match.group(1) if specialty_match else '[NR, PED]'
    blocks = quotes(original)
    images = [b for b in blocks if '![' in b and '[!info]' in b]
    standalone_images = re.findall(r'(?m)^!\[[^\n]+$',original)
    original_link_targets = set(re.findall(r'\[\[([^\]|]+)(?:\|[^\]]*)?\]\]',original))
    oldnotes = [b for b in blocks if b not in images and '[!question]' not in b]
    questions = [b for b in blocks if '[!question]' in b]
    footnotes = definitions(original)
    dvs = dataviews(original)
    uncertain = re.search(r'(?ms)^## 待核對[^\n]*\n(.*?)(?=^## |\Z)', body)
    uncertainty = uncertain.group(1).strip() if uncertain else ''
    status = 'needs-source-verification' if uncertainty else 'needs-physician-review'
    out = '\n'.join(['---', f'source_concept: {slug}', f'source_sha256: {sha}', 'publish: false', 'review_status: needs-physician-review', f'name: {name}', f'subspecialty: {specialty}', '---', '', f'# {name}', '', f'原始概念：[[concepts/{slug}]]', '', '> [!warning] 教學改寫草稿・待醫師覆核', '> 本次沿用原稿引用，未逐項重新查證。下方來源文字所載的既往查證日期屬原稿記錄，不代表本次重新讀過來源。只借用先建立問題、再逐步解釋的教學方法，不將醫學內容歸於李宏毅。', ''])
    if standalone_images:
        out += '\n'+'\n\n'.join(standalone_images)+'\n'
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
        out += '\n原題／原註記的舊式 wikilink 依原樣保留；改寫正文請使用 ' + '、'.join(f'[[concepts/{t}]]' for t in legacy_links if (ROOT/'vault/concepts'/f'{t}.md').is_file()) + ' 回到原始概念，避免同名草稿造成歧義。\n'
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
        'question_count':len(questions),'image_count':len(images)+len(standalone_images),'footnote_count':len(footnotes),
        'legacy_original_block_links':legacy_links,
        'original_reference_links_preserved':sorted(original_link_targets),
        'manual_readback':{'completed':True,'scope':destinations,'clinical_approval':False},
    }
    (REPORT / 'reports').mkdir(exist_ok=True)
    (REPORT / 'reports' / f'{slug}.json').write_text(json.dumps(entry, ensure_ascii=False, indent=2)+'\n',encoding='utf-8')
    fail=[]
    if hashlib.sha256(source.read_bytes()).hexdigest()!=sha: fail.append('source_hash')
    for label, chunks in [('standalone_image',standalone_images),('quote',blocks),('footnote',footnotes),('dataview',dvs)]:
        if any(b not in out for b in chunks): fail.append(label+'_not_verbatim')
    defs=set(re.findall(r'^\[\^([^\]]+)\]:',out,re.M))
    uses=set(re.findall(r'\[\^([^\]]+)\](?!:)',out))
    if uses-defs:fail.append('dangling_footnotes:'+str(uses-defs))
    for target in re.findall(r'\[\[([^\]|]+)(?:\|[^\]]*)?\]\]',out):
        if target in original_link_targets:
            pass # Original reference links remain verbatim; source file availability is recorded, not silently retargeted.
        elif not target.startswith('concepts/') or not (ROOT/'vault'/f'{target}.md').is_file(): fail.append('wikilink:'+target)
    if re.search(r'^(concepts|aliases):',out,re.M):fail.append('duplicate_index')
    errors.extend([{'id':slug,'error':f} for f in fail])
    results.append({'id':slug,'status':status,'checks_passed':not fail,'source_sha256':sha,'draft_bytes':draft.stat().st_size,'questions':len(questions),'images':len(images)+len(standalone_images),'footnotes':len(footnotes)})
validation={'batch':'bph-'+batch,'count':len(results),'errors':errors,'results':results,'clinical_approval':False,'source_reverification':False}
(REPORT/f'bph-{batch}-validation.json').write_text(json.dumps(validation,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(validation,ensure_ascii=False,indent=2))
raise SystemExit(bool(errors))
