"""Scoped MSK batch 3 briefs/prompts and explicitly reviewed image records."""
import argparse,hashlib,json,re
from pathlib import Path
root=Path(__file__).resolve().parents[3]; out=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('action',choices=['prepare','record']);p.add_argument('slug',nargs='?');p.add_argument('version',nargs='?',default='v1');p.add_argument('qa',nargs='?',default='');a=p.parse_args()
assignment=json.loads((out/'assignment-3.json').read_text(encoding='utf-8-sig')); allowed={x['slug']:x for x in assignment}
data=[]
for f in sorted(out.glob('batch3-ready*.json')):data.extend(json.loads(f.read_text(encoding='utf-8')))
manifest_path=out/'batch-3-manifest.json'; manifest=json.loads(manifest_path.read_text(encoding='utf-8')) if manifest_path.exists() else []
if a.action=='prepare':
    questions=[]
    for f in (root/'vault/questions').rglob('*.md'):
        t=f.read_text(encoding='utf-8');m=re.search(r'(?s)^---\s*\n(.*?)\n---',t)
        if m:questions.append((f,m.group(1)))
    for item in data:
        s=item['slug'];src=root/'vault/concepts'/f'{s}.md';assert s in allowed
        assert hashlib.sha256(src.read_bytes()).hexdigest()==allowed[s]['sha256']
        brief=root/'vault/summary-graphics/briefs'/f'msk-{s}.md'
        if not brief.exists():
            text=f'---\nsubspecialty: [MSK]\nsource_concept: "{s}"\nsource_sha256: "{allowed[s]["sha256"]}"\npublish: false\nstatus: source-readback-ready\n---\n\n# {item["title"]}\n\n來源：[[concepts/{s}]]\n\n> [!warning] 待醫師覆核\n> 本輪僅查核圖中文字，未覆寫原概念或代替完整五平台研究。\n\n## 圖中文字\n\n'
            text+='\n'.join('- '+f+'[^1]' for f in item['facts'])
            text+=f'\n\n[^1]: {item["source"]}\n\n## 存取層級與刪減\n\n{item["access"]}\n\n## 題目覆核\n\n'
            links=[f'[[{f.relative_to(root/"vault").with_suffix("").as_posix()}]]' for f,t in questions if re.search(r'(?<![a-z0-9-])'+re.escape(s)+r'(?![a-z0-9-])',t)]
            text+='\n'.join('- '+link for link in links) if links else '本輪未找到 frontmatter 明確連到此 concept 的題目；不猜測題號。'
            brief.write_text(text+'\n',encoding='utf-8')
        prompt='Use case: scientific-educational\n請製作橫式放射科教學summary資訊圖，白底navy標題teal重點，清楚繁體中文搭配English。只畫乾淨解剖／病理概念示意，禁止偽造真實CT、MRI或超音波掃描，不加百分比／治療或診斷門檻。每條文案獨立卡，易讀不擁擠。\n標題：'+item['title']+'\n圖中文字逐字：\n'+'\n'.join(item['facts'])+'\n構圖：'+item['layout']+'\n頁腳逐字：示意圖｜內容待醫師覆核\n'
        (out/f'msk-{s}-prompt.txt').write_text(prompt,encoding='utf-8')
    print(f'Prepared {len(data)} source-readback briefs/prompts')
else:
    assert a.slug in allowed and a.qa
    image=root/'vault/summary-graphics/images'/f'msk-{a.slug}-{a.version}.png';assert image.is_file()
    brief=root/'vault/summary-graphics/briefs'/f'msk-{a.slug}.md';text=brief.read_text(encoding='utf-8')
    text=re.sub(r'^status: .*$', 'status: image-generated-needs-physician-review',text,flags=re.M)
    text=re.sub(r'\n## 選用圖稿\n[\s\S]*$','',text)
    text+=f'\n## 選用圖稿\n\n![[{image.relative_to(root/"vault").as_posix()}]]\n\nAI 讀圖 QA：{a.qa}\n'
    brief.write_text(text,encoding='utf-8')
    manifest=[x for x in manifest if x['slug']!=a.slug]
    manifest.append({'slug':a.slug,'status':'generated','reason':a.qa,'brief':brief.relative_to(root).as_posix(),'image':image.relative_to(root).as_posix(),'sha256':hashlib.sha256(image.read_bytes()).hexdigest(),'physician_review':'pending'})
    manifest_path.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(a.slug+' recorded')

