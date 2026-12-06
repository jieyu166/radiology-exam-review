from pathlib import Path
import hashlib,json,re,sys
from PIL import Image
ROOT=Path(__file__).resolve().parents[3]
REPORT=Path(__file__).parent
sys.path.insert(0,str(ROOT/'scripts'))
from image_asset_manager import Manager
manager=Manager(ROOT)
rows=json.loads((REPORT/'prompts.json').read_text(encoding='utf-8'))
outputs={}
for op in sorted(REPORT.glob('outputs-*.json')): outputs.update(json.loads(op.read_text(encoding='utf-8')))
if (REPORT/'outputs-edited.json').exists(): outputs.update(json.loads((REPORT/'outputs-edited.json').read_text(encoding='utf-8')))
index=['---','publish: false','---','','# 40 個缺圖 concept：醫師覆核清單','','本批使用內建 imagegen；圖稿為 AI 教學示意，非病例影像。只整理原文中可獨立圖像化的重點，未重新驗證原文全部醫學主張；引用的舊查證日期不代表本輪已讀全文。未上傳 Cloudflare 或發布網站。','','| 完成 | 概念與圖稿 |','|---|---|']
index.insert(7, '原文疑點與本輪查證：[[Summary圖原文覆核提醒-2026-09-24]]。')
completed=[]
for d in rows:
 cid=d['id']; out=outputs.get(cid)
 if not out: continue
 source=ROOT/d['source']
 assert hashlib.sha256(source.read_bytes()).hexdigest()==d['source_sha256'], 'Source changed: '+cid
 stem='batch40-20260924-'+cid+'-v1'
 relative='vault/summary-graphics/images/'+stem+'.png'; dest=ROOT/relative
 content=Path(out['file']).read_bytes(); sha=hashlib.sha256(content).hexdigest()
 if dest.exists(): assert dest.read_bytes()==content, 'Refuse overwrite'
 else:
  with dest.open('xb') as f:f.write(content)
 with Image.open(dest) as im: im.verify()
 aid='asset-'+hashlib.sha256(relative.encode()).hexdigest()[:16]; vid='local-'+sha[:12]
 brief_rel='summary-graphics/briefs/'+stem
 refs='\n'.join(d['references'])
 brief=f'''---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-24
source_concept: {cid}
source_sha256: {d['source_sha256']}
generation_method: builtin-imagegen
---

# {d['title']}

![[summary-graphics/images/{stem}.png]]

來源與考題：[[concepts/{cid}]]
圖片管理：[[summary-graphics/assets/{aid}]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

{out['qa']}

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

{refs}

## 精確生成提示詞

```text
{d['prompt']}
```

## 圖像修正提示詞

```text
{out.get('edit_prompt') or '本圖無額外編輯提示詞。'}
```
'''
 bp=ROOT/'vault'/(brief_rel+'.md')
 if bp.exists(): assert bp.read_text(encoding='utf-8')==brief, 'Brief changed'
 else: bp.write_text(brief,encoding='utf-8')
 if not manager.meta_path(aid).exists():manager.save({'id':aid,'title':d['title'],'tags':['Summary','醫師待覆核','batch40-20260924'],'current':vid,'versions':[{'id':vid,'url':'','local':relative,'sha256':sha,'created':'2026-09-24'}],'notes':'\n來源圖稿：[['+brief_rel+']]。\n'})
 asset=manager.read(aid); assert asset['current']==vid
 for link in re.findall(r'\[\[([^\]|]+)',brief.split('## 來源紀錄')[0]):
  p=ROOT/'vault'/link
  assert p.is_file() or Path(str(p)+'.md').is_file(),link
 index.append(f"| [ ] | [[{brief_rel}|{d['title']}]] → [[concepts/{cid}]] |")
 completed.append({'id':cid,'image':relative,'sha256':sha,'brief':'vault/'+brief_rel+'.md','asset':aid,'source_sha256':d['source_sha256']})
(ROOT/'vault/醫師覆核-40個新增Summary圖-2026-09-24.md').write_text('\n'.join(index)+'\n',encoding='utf-8')
(REPORT/'completed.json').write_text(json.dumps(completed,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'completed':len(completed),'target':40,'image_integrity_passed':len(completed),'source_hash_passed':len(completed),'asset_readback_passed':len(completed)},ensure_ascii=False))
