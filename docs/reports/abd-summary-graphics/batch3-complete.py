"""Refresh only batch 3 holds/shared and audit selected deliverables."""
import json,re,hashlib
from pathlib import Path
from collections import Counter
root=Path(__file__).resolve().parents[3]; out=Path(__file__).resolve().parent
assignment=json.loads((out/'assignment-3.json').read_text(encoding='utf-8-sig')); allowed={x['slug']:x for x in assignment}
mp=out/'batch-3-manifest.json'; rows=json.loads(mp.read_text(encoding='utf-8')); by={x['slug']:x for x in rows}
holds=json.loads((out/'batch3-holds.json').read_text(encoding='utf-8'))
shared={'pancreatic-anatomic-variants':('pancreas-divisum','僅共享原文 pancreas divisum 引流子題，未涵蓋 annular pancreas；環狀胰比例與阻塞風險仍請回原概念覆核。'),'pcos-mri':('polycystic-ovary-syndrome','共享 PCOM 與 PCOS 診斷角色圖；不代表已查核原文 MRI stroma 訊號或舊濾泡閾值。')}
questions=[]
for f in (root/'vault/questions').rglob('*.md'):
 t=f.read_text(encoding='utf-8');m=re.search(r'(?s)^---\s*\n(.*?)\n---',t)
 if m:questions.append((f,m.group(1)))
for s in holds.keys()|shared.keys():
 status='hold' if s in holds else 'shared'; reason=holds[s] if s in holds else shared[s][1]
 if status=='shared' and shared[s][0] not in by:continue
 image=by[shared[s][0]]['image'] if status=='shared' else None
 brief=root/'vault/summary-graphics/briefs'/f'abd-{s}.md'
 t=f'---\nsubspecialty: [ABD]\nsource_concept: "{s}"\nsource_sha256: "{allowed[s]["sha256"]}"\npublish: false\nstatus: {status}-needs-physician-review\n---\n\n# {s} — summary 圖覆核\n\n來源：[[concepts/{s}]]\n\n> [!warning] 待醫師覆核\n> {reason}\n\n'
 if image:t+=f'## 共用圖稿\n\n[[summary-graphics/briefs/abd-{shared[s][0]}|文案與實讀來源]]\n\n![[{Path(image).relative_to("vault").as_posix()}]]\n\n'
 else:t+='## 後續建議\n\n先確認原筆記範圍與上述待覆核點，再決定是否另拆單一疾病／固定 DDx；本輪未產生圖片或更動原筆記。\n\n'
 links=[f'[[{f.relative_to(root/"vault").with_suffix("").as_posix()}]]' for f,t in questions if re.search(r'(?<![a-z0-9-])'+re.escape(s)+r'(?![a-z0-9-])',t)]
 t+='## 題目覆核\n\n'+('\n'.join('- '+l for l in links) if links else '未找到 frontmatter 明確相連題目，不猜測題號。')+'\n'
 if s=='pediatric-liver-tumors':t+='\n## 限定子題補充\n\n[[summary-graphics/briefs/abd-hepatic-neoplasm-pediatric|Hepatoblastoma 與 HCC 比較圖]]僅供惡性肝腫瘤子題參考，不代表本概念完整覆蓋。\n'
 brief.write_text(t,encoding='utf-8');by[s]={'slug':s,'status':status,'reason':reason,'brief':brief.relative_to(root).as_posix(),'image':image,'physician_review':'pending'}
 if image:by[s]['sha256']=hashlib.sha256((root/image).read_bytes()).hexdigest()
rows=[by[x['slug']] for x in assignment if x['slug'] in by]
mp.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
errors=[]
for x in assignment:
 if hashlib.sha256((root/'vault/concepts'/f'{x["slug"]}.md').read_bytes()).hexdigest()!=x['sha256']:errors.append('source changed '+x['slug'])
for row in rows:
 t=(root/row['brief']).read_text(encoding='utf-8')
 for field in ['subspecialty: [ABD]','publish: false',allowed[row['slug']]['sha256']]:
  if field not in t:errors.append('frontmatter '+row['slug']+' '+field)
 for target in re.findall(r'!?\[\[([^\]|]+)',t):
  target=target.split('#')[0];f=root/'vault'/target
  if not f.suffix:f=f.with_suffix('.md')
  if not f.is_file():errors.append('broken '+row['slug']+' '+target)
 if row.get('image'):
  if hashlib.sha256((root/row['image']).read_bytes()).hexdigest()!=row['sha256']:errors.append('image hash '+row['slug'])
counts=dict(Counter(x['status'] for x in rows));missing=[x['slug'] for x in assignment if x['slug'] not in by]
report={'count':len(rows),'counts':counts,'errors':errors,'missing':missing,'source_hashes_checked':len(assignment)}
(out/'batch-3-audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,ensure_ascii=False));assert not errors
