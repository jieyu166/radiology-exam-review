"""Finalize only explicitly transferred, new-this-turn briefs."""
from pathlib import Path
import hashlib,json,sys
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).parent
sys.stdout.reconfigure(encoding='utf-8')
def main():
    batch=sys.argv[1]
    specs=json.loads((OUT/f'batch{batch}-root-content.json').read_text(encoding='utf-8'))
    qa=json.loads((OUT/f'batch{batch}-root-qa.json').read_text(encoding='utf-8'))
    rows=[]
    for r in specs:
        slug=r['slug'];v=qa[slug]
        image=f'vault/summary-graphics/images/msk-{slug}-v{v["version"]}.png'
        assert (ROOT/image).is_file()
        brief=f'vault/summary-graphics/briefs/msk-{slug}.md'
        p=ROOT/brief;t=p.read_text(encoding='utf-8')
        assert hashlib.sha256((ROOT/f'vault/concepts/{slug}.md').read_bytes()).hexdigest() in t
        t=t.replace('status: text-ready-needs-image','status: image-generated-needs-physician-review')
        t=t.split('## Summary 圖')[0].rstrip()+'\n\n## Summary 圖\n\n![['+image.removeprefix('vault/')+']]\n\n圖面讀回：'+v['note']+'\n'
        p.write_text(t,encoding='utf-8')
        rows.append(dict(slug=slug,status='generated',reason='已讀回來源文案與圖面；待醫師覆核。',brief=brief,image=image,qa=v['note']))
    (OUT/f'batch{batch}-root-submanifest.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(f'{len(rows)} transfer topics ready')
if __name__=='__main__':main()
