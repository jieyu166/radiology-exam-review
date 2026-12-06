from pathlib import Path
import json,re,hashlib,sys
D=Path('docs/reports/msk-summary-graphics'); R=Path.cwd(); A=json.loads((D/'assignment-1.json').read_text(encoding='utf-8-sig')); M=json.loads((D/'batch-1-manifest.json').read_text(encoding='utf-8')); C={c['slug']:c for c in json.loads((D/'batch-1-config.json').read_text(encoding='utf-8-sig'))}; errors=[]; qmap={a['slug']:set() for a in A}
for p in Path('vault/questions').rglob('*.md'):
 t=p.read_text(encoding='utf-8-sig'); fm=t.split('---',2)[1] if t.startswith('---') else ''; block=re.search(r'^concepts:\s*(.*(?:\n(?:[ \t]+[^\n]*|[ \t]*))*)',fm,re.M)
 if not block: continue
 vals=re.findall(r'[a-z0-9]+(?:-[a-z0-9]+)+',block.group(0))
 for s in vals:
  if s in qmap:qmap[s].add(p.relative_to('vault').with_suffix('').as_posix())
assert len(M)==len(A)==44
assert {a['slug'] for a in A}=={r['slug'] for r in M}
for a in A:
 s=a['slug']; row=next(r for r in M if r['slug']==s); p=Path(row['brief']); t=p.read_text(encoding='utf-8'); src=Path('vault/concepts')/(s+'.md'); actual=hashlib.sha256(src.read_bytes()).hexdigest()
 if actual!=a['sha256']:errors.append([s,'source_hash_changed'])
 for required in ['publish: false','subspecialty: [MSK]',a['sha256'],'[[concepts/'+s+']]']:
  if required not in t:errors.append([s,'missing',required])
 for q in qmap[s]:
  if '[['+q+']]' not in t:errors.append([s,'missing_question',q])
 for link in re.findall(r'\[\[([^\]]+)\]\]',t):
  x=link.split('|')[0].split('#')[0]; target=Path('vault')/x
  if not target.exists() and not target.with_suffix('.md').exists():errors.append([s,'broken_link',x])
 if row['status'] not in ['generated','shared','hold']:errors.append([s,'bad_status'])
 if row['status']=='hold':
  if not row['reason'] or row.get('image'):errors.append([s,'hold_missing_reason_or_image'])
 else:
  img=Path(row['image'])
  if not img.exists():errors.append([s,'missing_image'])
  elif hashlib.sha256(img.read_bytes()).hexdigest()!=row['image_sha256']:errors.append([s,'image_hash_changed'])
  if '![[ '+row['image'][6:]+' ]]' in t:errors.append([s,'unexpected_embed_spaces'])
  if '![['+row['image'][6:]+']]' not in t:errors.append([s,'missing_embed'])
  if not row.get('qa'):errors.append([s,'missing_qa'])
  if s not in C:errors.append([s,'missing_config'])
  else:
   for n in range(len(C[s]['facts'])):
    if '[^'+str(n+1)+']:' not in t:errors.append([s,'missing_footnote',n+1])
  if not (D/f'msk-{s}-prompt.txt').exists():errors.append([s,'missing_prompt'])
result={'concepts':len(A),'statuses':{st:sum(r['status']==st for r in M) for st in ['generated','shared','hold']},'unique_selected_images':len({r['image'] for r in M if r.get('image')}),'source_hashes_unchanged':sum(hashlib.sha256((Path('vault/concepts')/(a['slug']+'.md')).read_bytes()).hexdigest()==a['sha256'] for a in A),'question_links_expected':sum(map(len,qmap.values())),'errors':errors}
(D/'batch-1-audit.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(json.dumps(result,ensure_ascii=False,indent=2));sys.exit(bool(errors))
