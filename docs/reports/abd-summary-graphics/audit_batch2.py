from pathlib import Path
import json,re,hashlib
r=Path('docs/reports/abd-summary-graphics');v=Path('vault');errors=[]
rows=json.loads((r/'batch-2-manifest.json').read_text(encoding='utf-8'))
baseline={x['slug']:x['sha256'] for x in json.loads((r/'assignment-2.json').read_text())}
for x in rows:
 s=x['slug']; p=Path(x['brief']); t=p.read_text(encoding='utf-8');fm=t.split('---',2)[1]
 if hashlib.sha256((v/'concepts'/f'{s}.md').read_bytes()).hexdigest()!=baseline[s]:errors.append(s+': source changed')
 for k in ['source_concept:', 'source_sha256:', 'publish: false','subspecialty: [ABD]','status:']:
  if k not in fm:errors.append(s+': missing '+k)
 if baseline[s] not in fm:errors.append(s+': hash mismatch')
 for link in re.findall(r'\[\[([^]]+)\]\]',t):
  dest=link.split('|')[0].split('#')[0]; target=v/dest
  if not target.exists() and not target.with_suffix('.md').exists():errors.append(s+': bad link '+dest)
 for q in (v/'questions').rglob('*.md'):
  qt=q.read_text(encoding='utf-8');qfm=qt.split('---',2)[1] if qt.startswith('---') else ''
  if re.search(r'(?<![a-z0-9-])'+re.escape(s)+r'(?![a-z0-9-])',qfm):
   link=q.relative_to(v).with_suffix('').as_posix()
   if '[['+link+']]' not in t:errors.append(s+': missing question '+link)
 if x['status'] in ('generated','shared'):
  ip=Path(x['image'])
  if not ip.exists():errors.append(s+': image missing')
  elif x.get('image_sha256') and hashlib.sha256(ip.read_bytes()).hexdigest()!=x['image_sha256']: errors.append(s+': image hash mismatch')
  if '![[summary-graphics/images/'+ip.name+']]' not in t:errors.append(s+': selected image not embedded')
  if x['status']=='generated' and not (r/f'abd-{s}-prompt.txt').exists():errors.append(s+': prompt missing')
 if x['status']=='pending':errors.append(s+': pending')
out=dict(concepts=len(rows),statuses={s:sum(x['status']==s for x in rows) for s in ['generated','shared','hold','pending']},selected_unique_images=len({x['image'] for x in rows if x.get('image')}),original_concepts_unchanged=not any('source changed' in e for e in errors),errors=errors)
(r/'batch-2-audit.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out,ensure_ascii=False,indent=2));raise SystemExit(bool(errors))
