from pathlib import Path
import json,hashlib,sys
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).parent

def main():
    second=len(sys.argv)>1 and sys.argv[1]=='2'
    suffix='2' if second else ''
    specs=json.loads((OUT/f'batch2-handoff{suffix}-content.json').read_text(encoding='utf-8'))
    qa=json.loads((OUT/f'handoff{suffix}-qa.json').read_text(encoding='utf-8'))
    manifest=[]
    baseline={r['slug']:r['sha256'] for r in json.loads((OUT/'baseline.json').read_text(encoding='utf-8'))}
    for spec in specs:
        owner=spec['slug'];review=qa[owner]
        image=f'vault/summary-graphics/images/abd-{owner}-v{review["version"]}.png'
        assert (ROOT/image).is_file()
        for slug in [owner]+spec.get('shared',[]):
            assert hashlib.sha256((ROOT/f'vault/concepts/{slug}.md').read_bytes()).hexdigest()==baseline[slug]
            brief=f'vault/summary-graphics/briefs/abd-{slug}.md'
            p=ROOT/brief;txt=p.read_text(encoding='utf-8')
            txt=txt.replace('status: text-ready-needs-image','status: image-generated-needs-physician-review')
            txt=txt.split('## Summary 圖')[0].rstrip()
            txt+='\n\n## Summary 圖\n\n![['+image.removeprefix('vault/')+']]\n\n圖面讀回：'+review['note']+'\n'
            p.write_text(txt,encoding='utf-8')
            manifest.append(dict(slug=slug,status='generated' if slug==owner else 'shared',reason='來源與圖面已讀回，待醫師覆核。',brief=brief,image=image))
    held='hepatic-carcinoid-tumor' if second else 'hepatic-lymphoma-myeloma'
    reason='原發／轉移、NET／NEC 與舊分級研究族群需拆開，暫緩全概念圖。' if second else 'PHL、secondary lymphoma 與 myeloma 混合，族群與發生率分母需拆開補來源。'
    manifest.append(dict(slug=held,status='hold',reason=reason,brief=f'vault/summary-graphics/briefs/abd-{held}.md',image=None))
    assert len(manifest)==(5 if second else 10)
    (OUT/f'handoff{suffix}-to-batch2.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    (OUT/f'handoff{suffix}-qa.md').write_text('# 肝臟交接圖稿讀回\n\nAI 圖面檢查，不取代醫師覆核。\n\n'+'\n'.join(f'- {s} v{r["version"]}：{r["note"]}' for s,r in qa.items())+'\n',encoding='utf-8')
    print(f'handoff: {len(specs)} generated + 1 shared + 1 hold')
if __name__=='__main__':main()
