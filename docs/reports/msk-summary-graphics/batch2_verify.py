from pathlib import Path
import json,hashlib,re,collections
from PIL import Image
def parse_fm(t):
    result={}; key=None
    for line in t.splitlines():
        if line.startswith('  - ') and key:
            result.setdefault(key,[]).append(line.strip()[2:].strip().strip('\"\'')); continue
        if ':' not in line or line.startswith(' '):continue
        key,v=line.split(':',1);v=v.strip()
        result[key]=False if v=='false' else [x.strip().strip('\"\'') for x in v[1:-1].split(',') if x.strip()] if v.startswith('[') else [] if not v else v.strip('\"\'')
    return result
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
a=json.loads((OUT/'assignment-2.json').read_text(encoding='utf-8-sig'))
m=json.loads((OUT/'batch-2-manifest.json').read_text(encoding='utf8'))
d=json.loads((OUT/'batch-2-content.json').read_text(encoding='utf8'))
errors=[]; questions={}; links=0
for p in (ROOT/'vault/questions').rglob('*.md'):
    t=p.read_text(encoding='utf-8-sig')
    if not t.startswith('---'):continue
    fm=parse_fm(t.split('---',2)[1])
    for slug in fm.get('concepts',[]) or []:
        questions.setdefault(slug,set()).add(p.relative_to(ROOT/'vault').with_suffix('').as_posix())
assert len(a)==len(m)==44 and {x['slug'] for x in a}=={x['slug'] for x in m}
for row in m:
    slug=row['slug']; src=next(x for x in a if x['slug']==slug)
    if hashlib.sha256((ROOT/'vault/concepts'/f'{slug}.md').read_bytes()).hexdigest()!=src['sha256']:errors.append(slug+': original changed')
    if row['status'] not in ['generated','shared','hold']:errors.append(slug+': incomplete '+row['status'])
    p=ROOT/row['brief'];t=p.read_text(encoding='utf-8-sig');fm=parse_fm(t.split('---',2)[1])
    if fm.get('publish') is not False or 'MSK' not in fm.get('subspecialty',[]):errors.append(slug+': metadata')
    if fm.get('source_sha256')!=src['sha256']:errors.append(slug+': source hash metadata')
    targets=set(re.findall(r'!?\[\[([^\]|#]+)',t));links+=len(targets)
    for target in targets:
        p=ROOT/'vault'/target
        if not p.is_file() and not p.with_suffix('.md').is_file():errors.append(slug+': broken '+target)
    if not questions.get(slug,set()).issubset(targets):errors.append(slug+': missing questions '+str(questions[slug]-targets))
    if row['image']:
        p=ROOT/row['image']
        with Image.open(p) as im:
            im.verify()
        with Image.open(p) as im:
            if im.width<1000 or im.height<500:errors.append(slug+': small image')
        if row['image'].removeprefix('vault/') not in targets:errors.append(slug+': embed mismatch')
        if d[slug].get('generated_source') and hashlib.sha256(p.read_bytes()).digest()!=hashlib.sha256(Path(d[slug]['generated_source']).read_bytes()).digest():errors.append(slug+': selected mismatch')
    elif row['status']!='hold':errors.append(slug+': image absent')
r={'concepts':len(m),'statuses':dict(collections.Counter(x['status'] for x in m)),'unique_selected_images':len({x['image'] for x in m if x['image']}),'wikilinks_checked':links,'errors':errors,'error_count':len(errors),'physician_review':'pending'}
(OUT/'batch-2-validation.json').write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps(r,ensure_ascii=False,indent=2));raise SystemExit(bool(errors))
