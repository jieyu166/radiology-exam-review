"""Read-only acceptance audit for the MSK review package."""
from pathlib import Path
from collections import Counter
import hashlib,json,re,sys
from PIL import Image
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).parent
VAULT=ROOT/'vault'
sys.stdout.reconfigure(encoding='utf-8')

def main():
    errors=[];changes=[]
    records=json.loads((OUT/'integrated-manifest.json').read_text(encoding='utf-8'))
    baseline=json.loads((OUT/'baseline.json').read_text(encoding='utf-8'))
    sourcehash={r['slug']:r['sha256'] for r in baseline}
    if len(records)!=176 or len({r['slug'] for r in records})!=176: errors.append('MSK coverage is not 176 unique concepts')
    for r in baseline:
        p=VAULT/f'concepts/{r["slug"]}.md'
        if hashlib.sha256(p.read_bytes()).hexdigest()!=r['sha256']:changes.append(p.relative_to(ROOT).as_posix())
    previous=json.loads((OUT/'preexisting-review-baseline.json').read_text(encoding='utf-8'))
    for rel,sha in previous.items():
        if not (ROOT/rel).exists() or hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()!=sha:changes.append(rel)
    question_links={}
    for q in (VAULT/'questions').rglob('*.md'):
        qtext=q.read_text(encoding='utf-8-sig').split('---',2)
        qfm=qtext[1] if len(qtext)>2 else ''
        inline=re.search(r'^concepts:[ \t]*\[([^\]]*)\]',qfm,re.M)
        block=re.search(r'^concepts:[ \t]*\r?\n((?:[ \t]+-[^\n]*(?:\n|$))+)',qfm,re.M)
        values=inline[1].split(',') if inline else re.findall(r'^\s+-\s*(.+)',block[1],re.M) if block else []
        for s in values:
            question_links.setdefault(s.strip().strip('\"\''),set()).add(q.relative_to(VAULT).with_suffix('').as_posix())
    paths=set();images=set();question_checks=0
    for r in records:
        if r['status'] in ('generated','shared','hold') and (not r.get('brief') or not (ROOT/r['brief']).exists()):errors.append('final disposition brief missing '+r['slug'])
        if r.get('brief') and (ROOT/r['brief']).exists():paths.add(ROOT/r['brief'])
        if r['status'] in ('generated','shared'):
            if not r.get('image'):errors.append('selected image missing '+r['slug']);continue
            images.add(r['image'])
            if not r.get('brief') or not (ROOT/r['brief']).exists():errors.append('selected brief missing '+r['slug'])
            else:
                txt=(ROOT/r['brief']).read_text(encoding='utf-8-sig')
                if '![['+r['image'].removeprefix('vault/') not in txt:errors.append('selected image not embedded '+r['slug'])
    for p in (VAULT/'summary-graphics').glob('MSK*.md'):paths.add(p)
    paths.add(VAULT/'醫師覆核-MSK Summary圖-2026-09-08.md')
    links=0
    for p in sorted(paths):
        txt=p.read_text(encoding='utf-8-sig')
        fm=txt.split('---',2)[1] if txt.startswith('---') else ''
        if not re.search(r'^publish:\s*false\s*$',fm,re.M):errors.append('publish gate absent '+p.name)
        if p.parent.name=='briefs':
            slug=p.stem.removeprefix('msk-')
            found=re.search(r'^source_sha256:\s*[\"\']?([a-f0-9]{64})',fm,re.M)
            if not found or found[1]!=sourcehash.get(slug):errors.append('source hash mismatch '+slug)
            if not re.search(r'^subspecialty:\s*\[MSK\]',fm,re.M):errors.append('MSK metadata absent '+slug)
            for qlink in question_links.get(slug,set()):
                question_checks+=1
                if '[['+qlink not in txt:errors.append('associated question absent '+slug+': '+qlink)
            defined=set(re.findall(r'^\[\^([^\]]+)\]:',txt,re.M))
            used=set(re.findall(r'\[\^([^\]]+)\](?!:)',txt))
            for missing in sorted(used-defined):errors.append('undefined footnote '+slug+': '+missing)
        for link in re.findall(r'\[\[([^\]]+)\]\]',txt):
            target=re.split(r'(?<!\\)\|',link)[0].split('#')[0].strip();links+=1
            if not target:continue
            literal=VAULT/target
            if literal.exists() or literal.with_suffix('.md').exists():continue
            if '/' not in target and list(VAULT.rglob(target+'.md')):continue
            errors.append(f'broken wikilink {p.name}: {target}')
    for rel in sorted(images):
        p=ROOT/rel
        if not p.exists():errors.append('image missing '+rel);continue
        try:
            with Image.open(p) as im:
                if min(im.size)<500:errors.append('small image '+rel)
                im.verify()
        except Exception as e:errors.append('decode failed '+rel+': '+str(e))
    from importlib.util import spec_from_file_location,module_from_spec
    spec=spec_from_file_location('image_asset_manager',ROOT/'scripts/image_asset_manager.py');mod=module_from_spec(spec);spec.loader.exec_module(mod)
    app=mod.Manager(ROOT)
    assets=[app.read(p.stem) for p in app.assets.glob('*.md')]
    bylocal={v['local']:a for a in assets for v in a['versions'] if v['local']}
    checked_versions=0
    for rel in images:
        a=bylocal.get(rel)
        if not a:errors.append('unregistered image '+rel);continue
        if Path(rel).name.startswith('msk-') and 'MSK' not in a['tags']:errors.append('MSK asset tag missing '+rel)
        version=next(v for v in a['versions'] if v['local']==rel)
        if a['current']!=version['id']:errors.append('selected image is not asset current version '+rel)
        for prior in a['versions']:
            if not prior['local']:continue
            checked_versions+=1
            priorpath=ROOT/prior['local']
            if not priorpath.is_file() or prior['sha256']!=hashlib.sha256(priorpath.read_bytes()).hexdigest():errors.append('asset version image hash mismatch '+prior['local'])
    counts=Counter(r['status'] for r in records)
    result=dict(concepts=len(records),statuses=dict(counts),selected_images=len(images),asset_local_versions_checked=checked_versions,markdown_files_checked=len(paths),wikilinks_checked=links,associated_questions_checked=question_checks,source_concepts_checked=len(baseline),preexisting_review_files_checked=len(previous),changed_preexisting_paths=changes,errors=errors,complete_dispositions=all(r['status'] in ('generated','shared','hold') for r in records))
    (OUT/'validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False))
    sys.exit(bool(errors or changes or not result['complete_dispositions']))
if __name__=='__main__':main()
