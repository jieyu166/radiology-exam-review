"""Read-only source checks and refresh the local physician review index."""
from pathlib import Path
import json,re,hashlib,collections,sys
base=Path(__file__).resolve().parent;root=base.parents[2];vault=root/'vault'
rows=json.loads((base/'inventory.json').read_text(encoding='utf-8'))
errors=[];warnings=[];done=[]
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def norm(s):return s.replace('\r\n','\n').strip()
for row in rows:
    ident=row['id'];source=root/row['source'];draft=root/row['draft']
    if digest(source)!=row['sha256']:errors.append([ident,'original changed'])
    if digest(base/'originals'/source.name)!=row['sha256']:errors.append([ident,'backup mismatch'])
    if ident=='_concepts-MOC':row['status']='not-clinical-concept';continue
    if not draft.exists():continue
    report=base/'reports'/f'{ident}.json'
    if not report.exists():warnings.append([ident,'draft writing or missing report']);continue
    old=source.read_text(encoding='utf-8-sig');new=draft.read_text(encoding='utf-8-sig')
    data=json.loads(report.read_text(encoding='utf-8'))
    row['status']=data['status'];done.append(row)
    if 'publish: false' not in new or f'[[concepts/{ident}]]' not in new:errors.append([ident,'missing draft protection or source link'])
    if row['sha256'] not in new:errors.append([ident,'draft source hash missing'])
    definitions=re.findall(r'^\[\^[^\]]+\]:.*$',old,re.M)
    for definition in definitions:
        if definition not in new:errors.append([ident,'original footnote altered',definition[:45]])
    for block in re.findall(r'^> \[!question\][^\n]*(?:\n>[^\n]*)*',old,re.M):
        if norm(block) not in new:errors.append([ident,'original question changed'])
    for block in re.findall(r'```dataview\b.*?```',old,re.S):
        if block not in new:errors.append([ident,'dataview changed'])
    for line in old.splitlines():
        if re.search(r'!\[|<img\b',line) and line not in new:errors.append([ident,'original image line missing'])
    refs=set(re.findall(r'\[\^([^\]]+)\](?!:)',new));defs=set(re.findall(r'^\[\^([^\]]+)\]:',new,re.M))
    oldmissing=set(re.findall(r'\[\^([^\]]+)\](?!:)',old))-set(re.findall(r'^\[\^([^\]]+)\]:',old,re.M))
    for miss in refs-defs:
        (warnings if miss in oldmissing else errors).append([ident,'undefined footnote',miss])
    original_targets=set(re.findall(r'(?<!!)\[\[([^\]|#]+)',old))
    for target in re.findall(r'(?<!!)\[\[([^\]|#]+)',new):
        if not (vault/(target+'.md')).exists() and not (vault/target).exists() and not list(vault.rglob(target+'.md')) and not list(vault.rglob(target)):
            inherited=target in original_targets
            (warnings if inherited else errors).append([ident,'inherited unresolved wikilink' if inherited else 'unresolved wikilink',target])
counts=collections.Counter(r['status'] for r in rows)
result={'sourcesChecked':len(rows),'clinicalConcepts':len(rows)-1,'draftsWithReports':len(done),'counts':dict(counts),'errors':errors,'warnings':warnings}
(base/'validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
(base/'inventory.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf-8')
lines=['---','publish: false','status: in-progress','---','','# Concept 教學式改寫：醫師覆核','','全庫 '+str(len(rows)-1)+' 篇 concept（另有 1 份 MOC 導航）。目前有 '+str(len(done))+' 篇草稿及逐篇對照紀錄；其餘仍待改寫，並非全庫完成。','','原稿、題目與图片保留；教學方法取自指定 skill，醫學事實取自原稿及明列查證來源。原引用不等於本輪全部重新驗證。','','## 草稿與原文對照','']
for r in done:lines.append('- [ ] [['+r['draft'].removeprefix('vault/').removesuffix('.md')+']] — [[concepts/'+r['id']+']] — '+r['status'])
lines+=['','## 尚待改寫','']
for r in rows:
    if r['status']=='pending':lines.append('- [ ] [[concepts/'+r['id']+']]')
lines+=['','## 驗證範圍','','檔案結構檢查涵蓋原稿／備份 hash、原引用與題目／Dataview／圖片保留、footnote 與 wikilink。醫學保真仍需逐篇人工讀回及醫師覆核；沒有驗證 Obsidian UI。']
(vault/'醫師覆核-concept教學式改寫-2026-09-09.md').write_text('\n'.join(lines).replace('图片','圖片')+'\n',encoding='utf-8')
print(json.dumps(result,ensure_ascii=False));sys.exit(bool(errors))
