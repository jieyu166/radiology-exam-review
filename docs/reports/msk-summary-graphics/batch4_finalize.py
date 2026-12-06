"""Production finalizer for new MSK briefs only; never rerun after physician edits."""
from pathlib import Path
import hashlib,json,re,sys
from collections import Counter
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
        t=p.read_text(encoding='utf-8-sig')
        inline=re.search(r'^concepts:[ \t]*\[([^\]]*)\]',t,re.M)
        block=re.search(r'^concepts:[ \t]*\r?\n((?:[ \t]+-[^\n]*\n)+)',t,re.M)
        values=inline[1].split(',') if inline else re.findall(r'^\s+-\s*(.+)',block[1],re.M) if block else []
        for s in values:questions.setdefault(s.strip().strip('\"\''),[]).append(p.relative_to(ROOT/'vault').with_suffix('').as_posix())
    manifest=[]
    for rec in assignments:
        slug=rec['slug'];path=ROOT/f'vault/summary-graphics/briefs/msk-{slug}.md'
        sha=hashlib.sha256((ROOT/f'vault/concepts/{slug}.md').read_bytes()).hexdigest()
        assert sha==rec['sha256'],slug
        qlinks='\n'.join('- [['+q+']]' for q in questions.get(slug,[])) or '未找到直接以 concepts 欄位連結的題目，請看原 concept 考題段。'
        head=f'---\nsource_concept: "{slug}"\nsource_sha256: "{sha}"\nsubspecialty: [MSK]\npublish: false\n'
        status='pending';reason='文案或圖面讀回中';image=None
        if slug in holds:
            status='hold';reason=holds[slug]
            if not path.exists():path.write_text(head+f'status: held-for-scope-or-source-review\n---\n\n# 暫緩圖稿：{slug}\n\n來源：[[concepts/{slug}]]\n\n## 暫緩原因\n\n{reason}\n\n原筆記保留，仍需醫師覆核。\n\n## 關聯題目\n\n{qlinks}\n',encoding='utf-8')
        elif slug in ('spinal-cord-astrocytoma','spinal-ewing-sarcoma','sacral-chordoma'):
            other='msk-chordoma' if slug=='sacral-chordoma' else slug
            original=ROOT/f'vault/summary-graphics/briefs/{other}.md'
            if original.exists():
                t=original.read_text(encoding='utf-8-sig')
                match=re.search(r'!\[\[(summary-graphics/images/[^\]|]+)',t)
                if match and (ROOT/'vault'/match[1]).exists():
                    image='vault/'+match[1];status='shared';reason='共用既有相同疾病圖，新增 MSK 覆核入口及考題連結，保留原圖檔與舊筆記。'
                    if not path.exists():path.write_text(head+f'status: image-generated-needs-physician-review\ngraphic_type: shared\n---\n\n# {slug}：共用圖稿\n\n來源：[[concepts/{slug}]]\n\n> [!warning] 待醫師覆核\n> 共用圖僅涵蓋圖中文字；完整原 concept 與考題仍須覆核。\n\n文案、來源及原圖面紀錄：[[summary-graphics/briefs/{other}]]。\n\n## Summary 圖\n\n![[{match[1]}]]\n\n本輪已檢視共用圖之病灶位置與文字；未改動先前醫師審核資料。\n\n## 關聯題目\n\n{qlinks}\n',encoding='utf-8')
        elif slug in owners:
            owner=owners[slug]['slug']
            if owner in qa:
                image=f'vault/summary-graphics/images/msk-{owner}-v{qa[owner]["version"]}.png'
                assert (ROOT/image).is_file(),image
                status='generated' if slug==owner else 'shared';reason='已完成來源段落核對與 AI 圖面讀回，內容待醫師覆核。'
                t=path.read_text(encoding='utf-8').replace('status: text-ready-needs-image','status: image-generated-needs-physician-review')
                sec='## Summary 圖\n\n![['+image.removeprefix('vault/')+']]\n\n圖面讀回：'+qa[owner]['note']+'\n'
                t=t.split('## Summary 圖')[0].rstrip()+'\n\n'+sec
                path.write_text(t,encoding='utf-8')
        else:raise ValueError('未分類 '+slug)
        manifest.append(dict(slug=slug,status=status,reason=reason,brief=path.relative_to(ROOT).as_posix() if path.exists() else None,image=image))
    (OUT/'batch-4-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    (OUT/'batch-4-qa.md').write_text('# MSK 第4批圖面讀回\n\nAI 圖面讀回不取代醫師覆核。\n\n'+'\n'.join(f'- {s} v{v["version"]}：{v["note"]}' for s,v in qa.items())+'\n',encoding='utf-8')
    print(json.dumps(Counter(r['status'] for r in manifest),ensure_ascii=False))
if __name__=='__main__':main()
