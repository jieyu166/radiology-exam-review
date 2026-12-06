from pathlib import Path
import json,re
r=Path('docs/reports/abd-summary-graphics'); v=Path('vault')
a=json.loads((r/'assignment-2.json').read_text()); done=json.loads((r/'batch-2-completed.json').read_text(encoding='utf-8')); holds=json.loads((r/'batch-2-hold-reasons.json').read_text(encoding='utf-8'))
rows=[]
for hf in r.glob('handoff*batch2*.json'):
 for item in json.loads(hf.read_text(encoding='utf-8')): done[item['slug']]=item
for c in a:
 s=c['slug']; b=v/'summary-graphics/briefs'/('abd-'+s+'.md')
 status='hold' if s in holds else 'pending'; reason=holds.get(s,'已讀原概念；來源精簡、生成及 QA 待續')
 if s in done: row=done[s]
 else: row=dict(slug=s,status=status,reason=reason,brief=b.as_posix(),image=None)
 if not b.exists():
  qs=[]
  for q in (v/'questions').rglob('*.md'):
   t=q.read_text(encoding='utf-8'); fm=t.split('---',2)[1] if t.startswith('---') else ''
   if re.search(r'(?<![a-z0-9-])'+re.escape(s)+r'(?![a-z0-9-])',fm): qs.append('[['+q.relative_to(v).with_suffix('').as_posix()+']]')
  b.write_text(f'---\nsource_concept: "{s}"\nsource_sha256: "{c["sha256"]}"\nsubspecialty: [ABD]\npublish: false\nstatus: {status}\n---\n\n# {s}\n\n來源：[[concepts/{s}]]\n\n> [!warning] 醫師覆核前草稿\n> {reason}\n\n## 相關考題\n\n'+('\n'.join('- '+q for q in qs) or '目前未找到 frontmatter 直接標記本概念的題目。')+'\n',encoding='utf-8')
 else:
  t=b.read_text(encoding='utf-8')
  if 'subspecialty:' not in t.split('---',2)[1]: b.write_text(t.replace('publish: false','subspecialty: [ABD]\npublish: false',1),encoding='utf-8')
 rows.append(row)
(r/'batch-2-manifest.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
heading='持續更新' if any(x['status']=='pending' for x in rows) else '2026-09-07 完成'
summary='\n\n## 驗證與限制\n\n逐篇 metadata、題目 wikilinks、選用圖 embed 與原 concept SHA-256 查核見 batch-2-audit.json。圖稿保留精確 prompt 及修圖紀錄；共用圖限於 brief 明示範圍。來源存取層級逐篇保留，部分為搜尋索引全文讀回，不宣稱五平台全文皆已核實。仍待醫師覆核，未上傳或發布。\n'
(r/'batch-2-qa.md').write_text('# ABD 第 2 批 QA（'+heading+'）\n\n'+ '\n'.join('- '+x['slug']+'：'+x.get('qa',x['reason']) for x in rows)+summary,encoding='utf-8')
print({s:sum(x['status']==s for x in rows) for s in ('generated','shared','hold','pending')})
