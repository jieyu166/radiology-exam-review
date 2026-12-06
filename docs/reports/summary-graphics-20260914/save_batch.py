from pathlib import Path
import hashlib, json, re, sys
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'scripts'))
from image_asset_manager import Manager
report = Path(__file__).parent
items = json.loads((report / 'selected.json').read_text(encoding='utf-8'))
items.append(json.loads((report / 'salivary.json').read_text(encoding='utf-8')))
manager = Manager(ROOT)
index = ['---', 'publish: false', '---', '', '# 新增 Summary 圖醫師覆核 — 2026-09-14', '', '本批為本機待覆核圖稿，尚未上傳 Cloudflare 或部署網站。每張只涵蓋來源文章中指定重點，非全文替代。', '']
results = []
for d in items:
    cid = d['id']
    source = ROOT / 'vault/concepts' / (cid + '.md')
    raw = source.read_bytes()
    source_sha = hashlib.sha256(raw).hexdigest()
    stem = 'remaining-20260914-' + cid + '-v1'
    relative = 'vault/summary-graphics/images/' + stem + '.png'
    target = ROOT / relative
    origin = Path('C:/Users/jai16/.codex/generated_images/01a070e0-2eec-7a51-84f6-597781b58072') / d['file']
    content = origin.read_bytes()
    if target.exists():
        assert target.read_bytes() == content, 'Refuse overwrite: ' + str(target)
    else:
        with target.open('xb') as f: f.write(content)
    sha = hashlib.sha256(content).hexdigest()
    aid = 'asset-' + hashlib.sha256(relative.encode()).hexdigest()[:16]
    vid = 'local-' + sha[:12]
    brief_rel = 'summary-graphics/briefs/' + stem
    qlinks = []
    for q in sorted(set(re.findall(r'20\d{2}-\d{3}', raw.decode('utf-8-sig')))):
        qp = 'questions/' + q[:4] + '/' + q
        if (ROOT / 'vault' / (qp + '.md')).exists(): qlinks.append('- [[' + qp + ']]')
    brief = f'''---
publish: false
status: image-generated-needs-physician-review
source_concept: {cid}
source_sha256: {source_sha}
generation_method: builtin-imagegen
date: 2026-09-14
---

# {d['title']}

![[summary-graphics/images/{stem}.png]]

來源概念：[[concepts/{cid}]]
圖片管理：[[summary-graphics/assets/{aid}]]

> [!warning] 待醫師覆核
> AI 教學示意，非真實病例影像；本機圖稿尚未發布。請確認文字與圖示均符合教學用途。

## 來源與查證範圍

{d['source']}

## 圖像讀回與限制

{d['qa']}

## 相關題目

{chr(10).join(qlinks) or '請由來源概念的考題區檢視。'}

## 生成提示詞

```text
{d['prompt']}
```
'''
    bp = ROOT / 'vault' / (brief_rel + '.md')
    if bp.exists(): assert bp.read_text(encoding='utf-8') == brief
    else: bp.write_text(brief, encoding='utf-8')
    if not manager.meta_path(aid).exists():
        manager.save({'id':aid,'title':d['title'],'tags':[d['specialty'],'醫師待覆核'],'current':vid,'versions':[{'id':vid,'url':'','local':relative,'sha256':sha,'created':'2026-09-14'}],'notes':'\n圖稿與來源：[['+brief_rel+']]。\n'})
    asset = manager.read(aid)
    assert asset['current'] == vid and asset['versions'][0]['sha256'] == sha
    assert hashlib.sha256(source.read_bytes()).hexdigest() == source_sha
    index += [f"- [ ] [[{brief_rel}|{d['title']}]] → [[concepts/{cid}]]"]
    results.append({'concept':cid,'source_sha256':source_sha,'image':relative,'image_sha256':sha,'brief':'vault/'+brief_rel+'.md','asset':aid,'status':'needs-physician-review'})
(ROOT / 'vault/醫師覆核-新增Summary圖-2026-09-14.md').write_text('\n'.join(index)+'\n',encoding='utf-8')
(report / 'completed.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'saved':len(results),'source_unchanged':len(results),'asset_readback_passed':len(results)},ensure_ascii=False))
