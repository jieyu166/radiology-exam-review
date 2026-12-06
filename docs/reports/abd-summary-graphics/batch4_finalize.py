from pathlib import Path
import hashlib,json,re,sys
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).parent
sys.stdout.reconfigure(encoding='utf-8')

def main():
    assignments=json.loads((OUT/'assignment-4.json').read_text(encoding='utf-8'))
    specs=[r for p in sorted(OUT.glob('batch4-content*.json')) for r in json.loads(p.read_text(encoding='utf-8'))]
    owners={s:r for r in specs for s in [r['slug']]+r.get('shared',[])}
    holds=json.loads((OUT/'batch4-holds.json').read_text(encoding='utf-8'))
    qa=json.loads((OUT/'batch4-qa.json').read_text(encoding='utf-8'))
    questions={}
    for p in (ROOT/'vault/questions').rglob('*.md'):
        txt=p.read_text(encoding='utf-8-sig')
        inline=re.search(r'^concepts:[ \t]*\[([^\]]*)\]',txt,re.M)
        block=re.search(r'^concepts:[ \t]*\r?\n((?:[ \t]+-[^\n]*\n)+)',txt,re.M)
        vals=inline[1].split(',') if inline else re.findall(r'^\s+-\s*(.+)',block[1],re.M) if block else []
        for s in vals: questions.setdefault(s.strip().strip('\"\''),[]).append(p.relative_to(ROOT/'vault').with_suffix('').as_posix())
    manifest=[]
    for rec in assignments:
        slug=rec['slug']; path=ROOT/f'vault/summary-graphics/briefs/abd-{slug}.md'
        sha=hashlib.sha256((ROOT/f'vault/concepts/{slug}.md').read_bytes()).hexdigest()
        assert sha==rec['sha256'],f'原 concept 已改動：{slug}'
        qlinks='\n'.join('- [['+q+']]' for q in questions.get(slug,[])) or '未找到 concepts 欄位直接連結的題目；請從原 concept 的考題段檢視。'
        status='pending';reason='圖稿製作或圖面讀回中';image=None
        if slug in holds:
            status='hold';reason=holds[slug]
            if not path.exists():
                path.write_text(f'---\nsource_concept: "{slug}"\nsource_sha256: "{sha}"\nsubspecialty: [ABD]\npublish: false\nstatus: held-for-scope-or-source-review\n---\n\n# 暫緩圖稿：{slug}\n\n來源：[[concepts/{slug}]]\n\n## 暫緩原因\n\n{reason}\n\n原筆記保留，暫緩不代表內容已通過醫師覆核。\n\n## 關聯題目\n\n{qlinks}\n',encoding='utf-8')
        elif slug=='ureteral-duplication':
            parent=ROOT/'vault/summary-graphics/briefs/abd-duplex-collecting-system.md'
            if parent.exists():
                txt=parent.read_text(encoding='utf-8')
                match=re.search(r'!\[\[(summary-graphics/images/[^\]|]+)',txt)
                if match:
                    image='vault/'+match[1];status='shared';reason='與 duplex-collecting-system 共用完全重複及 Weigert–Meyer 對照圖；各自保留考題。'
                    if not path.exists():
                        path.write_text(f'---\nsource_concept: "{slug}"\nsource_sha256: "{sha}"\nsubspecialty: [ABD]\npublish: false\nstatus: image-generated-needs-physician-review\n---\n\n# 輸尿管重複：共用圖稿\n\n來源：[[concepts/{slug}]]\n\n> [!warning] 待醫師覆核\n> 本圖只摘要完全重複；原 concept 中其他先天變異不在本圖範圍。\n\n文案、來源與圖面讀回：[[summary-graphics/briefs/abd-duplex-collecting-system]]。\n\n## Summary 圖\n\n![[{match[1]}]]\n\n## 關聯題目\n\n{qlinks}\n',encoding='utf-8')
        elif slug in owners:
            owner=owners[slug]['slug']
            if owner in qa:
                image=f'vault/summary-graphics/images/abd-{owner}-v{qa[owner]["version"]}.png'
                assert (ROOT/image).is_file(),image
                status='generated' if slug==owner else 'shared'
                reason='來源核對與图面讀回後選用，待醫師覆核。'.replace('图','圖')
                txt=path.read_text(encoding='utf-8').replace('status: text-ready-needs-image','status: image-generated-needs-physician-review').replace('读回','讀回')
                section='## Summary 圖\n\n![['+image.removeprefix('vault/')+']]\n\n圖面讀回：'+qa[owner]['note']+'\n'
                if '## Summary 圖' in txt: txt=txt.split('## Summary 圖')[0].rstrip()+'\n\n'+section
                else: txt=txt.rstrip()+'\n\n'+section
                path.write_text(txt,encoding='utf-8')
        else: raise ValueError('未分類 '+slug)
        manifest.append(dict(slug=slug,status=status,reason=reason,brief=path.relative_to(ROOT).as_posix(),image=image))
    (OUT/'batch-4-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    (OUT/'batch-4-qa.md').write_text('# ABD 第 4 批圖面讀回\n\n此為 AI 圖面檢查，不取代醫師覆核。\n\n'+'\n'.join(f'- {s} v{v["version"]}：{v["note"]}' for s,v in qa.items())+'\n',encoding='utf-8')
    from collections import Counter
    print(json.dumps(Counter(x['status'] for x in manifest),ensure_ascii=False))
if __name__=='__main__':main()
