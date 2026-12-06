from pathlib import Path
import hashlib, json, re, sys
from PIL import Image
ROOT = Path(__file__).resolve().parents[3]
REPORT = Path(__file__).parent
sys.path.insert(0, str(ROOT / 'scripts'))
from image_asset_manager import Manager
manager = Manager(ROOT)
specs = json.loads((REPORT/'prompts-final.json').read_text(encoding='utf-8'))
sources = {x['id']: x for x in json.loads((REPORT/'sources.json').read_text(encoding='utf-8'))}
outputs = json.loads((REPORT/'outputs-final.json').read_text(encoding='utf-8'))
assert len(specs) == len(outputs) == 20
index = ['---','publish: false','status: needs-physician-review','date: 2026-09-25','---','','# 20 個新增 Summary 圖：第二批','','本批使用內建 imagegen，皆為 AI 教學示意、待醫師覆核。尚未上傳或部署。內容依既有 concept 摘要，原筆記引用並非本輪重新查證。concept 原文不變。','','請優先檢查解剖標示、方向、病灶位置；各圖稿有內容取捨與覆核提醒。','','| 覆核 | 概念筆記 | Summary 圖與紀錄 | 相關題目 |','|---|---|---|---|']
completed=[]
for d in specs:
    cid=d['id']; src=sources[cid]; out=outputs[cid]
    out['qa']=out['qa'].replace('优先','優先')
    assert hashlib.sha256((ROOT/src['source']).read_bytes()).hexdigest()==src['sha256'], cid
    stem=f'batch20b-20260925-{cid}-v1'
    image_rel=f'vault/summary-graphics/images/{stem}.png'
    dest=ROOT/image_rel; content=Path(out['file']).read_bytes()
    sha=hashlib.sha256(content).hexdigest()
    if dest.exists(): assert dest.read_bytes()==content, 'Refuse overwrite '+str(dest)
    else:
        with dest.open('xb') as f: f.write(content)
    with Image.open(dest) as im: size=im.size; im.verify()
    aid='asset-'+hashlib.sha256(image_rel.encode()).hexdigest()[:16]
    vid='local-'+sha[:12]; brief_rel=f'summary-graphics/briefs/{stem}'
    refs='\n'.join(re.findall(r'^\[\^\d+\]:.*$',src['text'],re.M))
    qids=sorted(set(re.findall(r'20\d{2}-\d{3}',src['text'])))
    qlinks=[f'[[questions/{q[:4]}/{q}|{q}]]' for q in qids if (ROOT/f'vault/questions/{q[:4]}/{q}.md').is_file()]
    questions='、'.join(qlinks) or f'請由 [[concepts/{cid}]] 底部考題查詢查看。'
    brief=f'''---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-25
source_concept: {cid}
source_sha256: {src['sha256']}
generation_method: builtin-imagegen
---

# {d['title']}

![[summary-graphics/images/{stem}.png]]

來源筆記：[[concepts/{cid}]]

圖片管理：[[summary-graphics/assets/{aid}]]

相關題目：{questions}

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；不是醫師核准版本，尚未公開。

## 圖像讀回與覆核重點

{out['qa']}

## 內容取捨

{d['notes']}

## 來源紀錄

以下保留原概念筆記的引用以供回查；本輪未重新驗證全部醫學主張，原有查證日期與全文閱讀紀錄不代表本輪重新查證。

{refs}

## 精確生成提示詞

```text
{d['prompt']}
```

## 修正提示詞

```text
{out.get('edit_prompt') or '無額外修正提示詞。'}
```
'''
    brief=brief.replace('\r\n','\n')
    bp=ROOT/'vault'/(brief_rel+'.md')
    if bp.exists():
        current=bp.read_text(encoding='utf-8')
        if current!=brief and [x for x in current.splitlines() if x.strip()]==[x for x in brief.splitlines() if x.strip()]:
            bp.write_text(brief,encoding='utf-8',newline='\n')
        elif current!=brief:
            import difflib
            print(''.join(difflib.unified_diff(current.splitlines(True),brief.splitlines(True),n=1)))
            raise AssertionError('Refuse overwrite '+str(bp))
    else: bp.write_text(brief,encoding='utf-8')
    if not manager.meta_path(aid).exists():
        manager.save({'id':aid,'title':d['title'],'tags':['Summary','醫師待覆核','batch20b-20260925'],'current':vid,'versions':[{'id':vid,'url':'','local':image_rel,'sha256':sha,'created':'2026-09-25'}],'notes':f'\n來源圖稿：[[{brief_rel}]]。\n來源概念：[[concepts/{cid}]]。\n'})
    asset=manager.read(aid); assert asset['current']==vid
    for link in re.findall(r'\[\[([^\]|]+)',brief.split('## 來源紀錄')[0]):
        target=ROOT/'vault'/link
        assert target.is_file() or Path(str(target)+'.md').is_file(), link
    index.append(f"| [ ] | [[concepts/{cid}|{d['title']}]] | [[{brief_rel}|檢視圖稿]] | {questions} |")
    completed.append({'id':cid,'image':image_rel,'sha256':sha,'size':size,'brief':'vault/'+brief_rel+'.md','asset':aid,'source_sha256':src['sha256'],'status':'needs-physician-review'})
index.extend(['','','技術檢查不等同醫師或臨床核准。',''])
ip=ROOT/'vault/醫師覆核-20個新增Summary圖-2026-09-25-第二批.md'
index=[re.sub(r'\[\[([^\]]+)\]\]', lambda m: '[['+m.group(1).replace('|','\\|')+']]', line) if line.startswith('| [ ]') else line for line in index]
ip.write_text('\n'.join(index),encoding='utf-8')
for link in re.findall(r'\[\[([^\]|]+)',ip.read_text(encoding='utf-8')):
    target=ROOT/'vault'/link.rstrip('\\')
    assert target.is_file() or Path(str(target)+'.md').is_file(),link
assert len({r['sha256'] for r in completed})==20
(REPORT/'completed.json').write_text(json.dumps(completed,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'completed':len(completed),'target':20,'image_integrity_passed':20,'source_hash_unchanged':20,'asset_readback_passed':20,'wikilinks':'passed','unique_image_hashes':20,'publication':'not-uploaded-not-deployed'},ensure_ascii=False))
