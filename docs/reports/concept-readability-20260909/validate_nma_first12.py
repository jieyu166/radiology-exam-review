from pathlib import Path
import re, hashlib, json, sys

base = Path(__file__).resolve().parent
root = base.parents[2]
vault = root/'vault'
batch = {'second':1,'third':2,'fourth':3,'fifth':4,'sixth':5,'seventh':6,'eighth':7,'ninth':8,'tenth':9,'eleventh':10,'twelfth':11}.get(sys.argv[1],0) if len(sys.argv)>1 else 0
if len(sys.argv)>1 and sys.argv[1].startswith('batch'):
    batch = int(sys.argv[1][5:])-1
batch_label = ['first','second','third','fourth','fifth','sixth','seventh','eighth','ninth','tenth','eleventh','twelfth'][batch] if batch < 12 else f'batch{batch+1}'
ids = json.loads((base/'assignments.json').read_text(encoding='utf-8-sig'))['nma'][batch*12:(batch+1)*12]
errors = []
inherited_link_warnings = []
checks = []
for ident in ids:
    source = vault/f'concepts/{ident}.md'
    draft = vault/f'concept-rewrites/{ident}.md'
    old = source.read_text(encoding='utf-8-sig')
    new = draft.read_text(encoding='utf-8')
    digest = hashlib.sha256(source.read_bytes()).hexdigest()
    snapshot_digest = hashlib.sha256((base/f'originals/{ident}.md').read_bytes()).hexdigest()
    report = json.loads((base/f'reports/{ident}.json').read_text(encoding='utf-8'))
    if digest != snapshot_digest or digest != report['source_sha256'] or digest not in new:
        errors.append([ident, 'source hash'])
    for pattern, label in [(r'^\[\^[^\]]+\]:.*$', 'footnote definition'), (r'^> \[!question\][^\n]*(?:\n>[^\n]*)*', 'question'), (r'^> \[!note\][^\n]*(?:\n>[^\n]*)*', 'exam note'), (r'^> \[!info\] Summary[^\n]*(?:\n>[^\n]*)*', 'media')]:
        for block in re.findall(pattern, old, re.M):
            if block not in new: errors.append([ident, label])
    for block in re.findall(r'```dataview\b.*?```', old, re.S):
        if block not in new: errors.append([ident, 'dataview'])
    refs=set(re.findall(r'\[\^([^\]]+)\](?!:)',new))
    defs=set(re.findall(r'^\[\^([^\]]+)\]:',new,re.M))
    if refs-defs: errors.append([ident,'undefined footnotes',sorted(refs-defs)])
    for target in re.findall(r'(?<!!)\[\[([^\]|#]+)',new):
        if not (vault/(target+'.md')).exists() and not (vault/target).exists() and not list(vault.rglob(target+'.md')):
            # Source footnote definitions are immutable; surface missing original PDF
            # separately rather than changing its citation or pretending it resolves.
            if ident == 'hcc-bone-metastasis' and target == '1986 R Skeletal metastases from hepatoma.pdf' and f'[[{target}]]' in old:
                inherited_link_warnings.append([ident,'source PDF unavailable; original footnote preserved',target])
            else:
                errors.append([ident,'unresolved wikilink',target])
    fm = new.split('---',2)[1]
    if re.search(r'^(concepts|aliases):',fm,re.M) or 'publish: false' not in fm:
        errors.append([ident,'frontmatter'])
    checks.append({'id':ident,'source_hash_unchanged':digest==snapshot_digest,'status':report['status'],'original_characters':len(old),'draft_characters':len(new),'footnote_definitions':len(defs)})
result={'checked':len(checks),'errors':errors,'inherited_link_warnings':inherited_link_warnings,'checks':checks,'clinical_verification':'Original-source teaching rewrite; no new clinical claims or fresh external verification. Physician review pending.'}
(base/f'nma-{batch_label}12-validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'checked':len(checks),'errors':errors,'inherited_link_warnings':inherited_link_warnings},ensure_ascii=False))
raise SystemExit(bool(errors))
