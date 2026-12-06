from pathlib import Path
import json,re,hashlib
ROOT=Path(__file__).resolve().parents[3]; OUT=Path(__file__).resolve().parent
d=json.loads((OUT/'batch3-agent2-content.json').read_text(encoding='utf8'));qs={};manifest=[]
for p in (ROOT/'vault/questions').rglob('*.md'):
 t=p.read_text(encoding='utf-8-sig')
 if not t.startswith('---'):continue
 fm=t.split('---',2)[1]
 inline=re.search(r'^concepts:\s*\[([^\r\n]*)\]',fm,re.M);block=re.search(r'^concepts:[ \t]*\r?\n((?:[ \t]+-[^\r\n]*\r?\n)*)',fm,re.M)
 slugs=inline.group(1).split(',') if inline else re.findall(r'^\s*-\s*(.*?)\s*$',block.group(1),re.M) if block else []
 for s in slugs:qs.setdefault(s.strip().strip('\"\''),[]).append(p.relative_to(ROOT/'vault').with_suffix('').as_posix())
for s,r in d.items():
 sha=hashlib.sha256((ROOT/'vault/concepts'/f'{s}.md').read_bytes()).hexdigest()
 a=next(x for x in json.loads((OUT/'assignment-3.json').read_text(encoding='utf-8-sig')) if x['slug']==s);assert sha==a['sha256']
 brief=f'vault/summary-graphics/briefs/msk-{s}.md';image=r.get('image');status='generated' if r.get('qa') and image else 'sourcechecked-ready'
 text=f'---\npublish: false\nsubspecialty: [MSK]\nsource_concept: {s}\nsource_sha256: "{sha}"\nstatus: '+('image-generated-needs-physician-review' if status=='generated' else status)+'\n---\n\n# '+r['title']+'\n\n'
 if image:text+='![[ '+image.removeprefix('vault/')+' ]]\n\n';text=text.replace('![[ ','![[').replace(' ]]',']]')
 text+='來源概念：[[concepts/'+s+']]\n\n## 圖中文字\n\n'+'\n'.join('- '+x+'[^1]' for x in r['points'])+'\n\n## 來源與覆核限制\n\n[^1]: '+r['source']+'；2026-09-08 實讀公開索引文章段落／摘要；直接 open 遇 recaptcha，未取得全文，不宣稱五來源全文查核。\n\n'+r['qualifier']+'\n\n## 醫師覆核題目\n\n'+'\n'.join('- [['+q+']]' for q in sorted(qs.get(s,[])))+'\n'
 if r.get('qa'):text+='\n## 圖像讀回 QA\n\n'+r['qa']+'\n'
 (ROOT/brief).write_text(text,encoding='utf8');(OUT/f'msk-{s}-imagegen-prompt.txt').write_text(r['prompt'],encoding='utf8')
 manifest.append(dict(slug=s,status=status,reason='精簡主題來源核對及圖面 QA；仍待醫師覆核',brief=brief,image=image))
(OUT/'batch3-agent2-submanifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print([(x['slug'],x['status']) for x in manifest])
