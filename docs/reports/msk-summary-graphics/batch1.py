from pathlib import Path
import json,re,hashlib,sys
R=Path.cwd(); D=R/'docs/reports/msk-summary-graphics'; B=R/'vault/summary-graphics/briefs'
assignment=json.loads((D/'assignment-1.json').read_text(encoding='utf-8-sig'))
cfg=json.loads((D/'batch-1-config.json').read_text(encoding='utf-8-sig')) if (D/'batch-1-config.json').exists() else []
holds=json.loads((D/'batch-1-holds.json').read_text(encoding='utf-8-sig')) if (D/'batch-1-holds.json').exists() else {}
ledger=D/'batch-1-completed.json'; done=json.loads(ledger.read_text(encoding='utf-8-sig')) if ledger.exists() else {}
if len(sys.argv)>1 and sys.argv[1]=='complete':
 s,v,qa=sys.argv[2:5]; image=f'vault/summary-graphics/images/msk-{s}-v{v}.png'; p=B/f'msk-{s}.md'; t=p.read_text(encoding='utf-8')
 t=re.sub(r'status: [^\n]+','status: image-generated-needs-physician-review',t); t=re.sub(r'\n## Summary 圖[\s\S]*$','',t)
 t+=f'\n## Summary 圖\n\n![[{image[6:]}]]\n\n## 圖像讀回 QA\n\n{qa}\n'
 p.write_text(t,encoding='utf-8'); done[s]={'slug':s,'status':'generated','reason':'來源與圖面已讀回；待醫師覆核','brief':p.relative_to(R).as_posix(),'image':image,'image_sha256':hashlib.sha256((R/image).read_bytes()).hexdigest(),'qa':qa}
 ledger.write_text(json.dumps(done,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
else:
 qmap={a['slug']:[] for a in assignment}
 for q in (R/'vault/questions').rglob('*.md'):
  t=q.read_text(encoding='utf-8-sig'); fm=t.split('---',2)[1] if t.startswith('---') else ''
  for s in qmap:
   if re.search(r'(?<![a-z0-9-])'+re.escape(s)+r'(?![a-z0-9-])',fm): qmap[s].append('[['+q.relative_to(R/'vault').with_suffix('').as_posix()+']]')
 cmap={c['slug']:c for c in cfg}
 for a in assignment:
  s=a['slug']; p=B/f'msk-{s}.md'
  if s in done: continue
  c=cmap.get(s); status='hold' if s in holds else ('source-checked-for-imagegen' if c else 'pending')
  t=f'---\nsource_concept: "{s}"\nsource_sha256: "{a["sha256"]}"\nsubspecialty: [MSK]\npublish: false\nstatus: {status}\n---\n\n# '+(c['title'] if c else s)+'\n\n來源：[[concepts/'+s+']]\n\n> [!warning] 醫師覆核前草稿\n> 原概念僅讀取；不代表臨床核准。本輪未宣稱五個訂閱來源全文皆讀取。\n'
  if s in holds: t+='\n## 暫緩理由\n\n'+holds[s]+'\n'
  if c:
   t+='\n## 圖中文字\n\n'+'\n'.join('- '+f+'[^'+str(i+1)+']' for i,f in enumerate(c['facts']))+'\n\n## 來源與存取層級\n\n'
   for i,f in enumerate(c['facts']):
    z=c['sources'][c.get('fact_sources',[0]*len(c['facts']))[i]]
    t+=f'[^{i+1}]: [{z[0]}]({z[1]})；存取：{z[2]}；2026-09-08。\n'
   t+='\n## 醫師覆核重點\n\n'+c.get('review','確認文字與示意的適用範圍；本圖不取代完整鑑別與診斷。')+'\n'
   prompt='Use case: scientific-educational. Create ONE finished 16:9 Traditional Chinese radiology summary infographic. White background, navy title, teal rounded panels, original clear educational schematic illustrations, NO real or imitation medical scans. Title: '+c['title']+'\nPrint these exact fact sentences with their qualifiers:\n'+'\n'.join(c['facts'])+'\nComposition: '+c['composition']+'\nFooter: 示意圖・教學摘要・醫師覆核前草稿\nNo added diagnoses, facts, thresholds, treatments, percentages, logos, sources, or unlabeled anatomical decoration. Prioritize precise simple diagrams and legible Traditional Chinese.'
   (D/f'msk-{s}-prompt.txt').write_text(prompt,encoding='utf-8')
  t+='\n## 相關考題\n\n'+ ('\n'.join('- '+q for q in qmap[s]) or '未找到 frontmatter 直接標記此概念的題目。')+'\n'; p.write_text(t,encoding='utf-8')
rows=[]
for a in assignment:
 s=a['slug']; rows.append(done.get(s,{'slug':s,'status':'hold' if s in holds else 'pending','reason':holds.get(s,'來源查核／生成／讀回進行中'),'brief':f'vault/summary-graphics/briefs/msk-{s}.md','image':None}))
(D/'batch-1-manifest.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(D/'batch-1-qa.md').write_text('# MSK 第 1 批圖像 QA\n\n醫師覆核前草稿；未發布。\n\n'+'\n'.join(f'- {r["slug"]}：{r["status"]}；{r.get("qa",r["reason"])}' for r in rows)+'\n',encoding='utf-8')
print({s:sum(r['status']==s for r in rows) for s in sorted({r['status'] for r in rows})})
