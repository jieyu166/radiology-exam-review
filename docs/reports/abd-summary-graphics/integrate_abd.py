"""Build ABD-only review navigation and seed new local image metadata; no upload."""
from pathlib import Path
from collections import Counter,defaultdict
import hashlib,json,re,sys,time
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).parent
VAULT=ROOT/'vault'
sys.path.insert(0,str(ROOT/'scripts'))
from image_asset_manager import Manager
sys.stdout.reconfigure(encoding='utf-8')

def wik(path,label=None):
    rel=Path(path).relative_to('vault').with_suffix('').as_posix()
    return '[['+rel+('\\|'+label if label else '')+']]'

def main():
    baseline=json.loads((OUT/'baseline.json').read_text(encoding='utf-8'))
    items={}
    for p in sorted(OUT.glob('batch-*-manifest.json')):
        for r in json.loads(p.read_text(encoding='utf-8')):
            assert r['slug'] not in items,('duplicate',r['slug'])
            items[r['slug']]=r
    assert set(items).issubset({r['slug'] for r in baseline})
    for r in baseline:
        items.setdefault(r['slug'],dict(slug=r['slug'],status='pending',reason='製作或來源檢查中',brief=None,image=None))
    groups=defaultdict(list)
    for r in items.values():
        if r.get('image') and r['status'] in ('generated','shared'):groups[r['image']].append(r)
    app=Manager(ROOT)
    before={p.stem for p in app.assets.glob('*.md')}
    known=[app.read(aid) for aid in sorted(before)]
    added=0
    revised=0
    assetlinks={}
    for image,rs in sorted(groups.items()):
        assert Path(image).name.startswith('abd-'),image
        assert (ROOT/image).is_file(),image
        titlematch=re.search(r'^# (.+)$',(ROOT/rs[0]['brief']).read_text(encoding='utf-8-sig'),re.M)
        title=titlematch[1] if titlematch else rs[0]['slug']
        asset=next((a for a in known if any(v['local']==image for v in a['versions'])),None)
        if asset is None:
            family=re.sub(r'-v\d+\.png$','',image)
            relatives=[a for a in known if 'ABD' in a['tags'] and any(re.sub(r'-v\d+\.png$','',v['local'])==family for v in a['versions'])]
            assert len(relatives)<=1,('ambiguous local version family',image)
            if relatives:
                asset=relatives[0]
                assert not any(v['url'] for v in asset['versions']),'Do not revise a published asset with this production helper'
                sha=hashlib.sha256((ROOT/image).read_bytes()).hexdigest()
                vid='local-'+sha[:12]
                asset['versions'].append(dict(id=vid,url='',local=image,sha256=sha,created=time.strftime('%Y-%m-%dT%H:%M:%S')))
                asset['current']=vid
                asset=app.save(asset,asset['hash']);revised+=1
            else:
                asset=app.new(local=image)
        if asset['id'] not in before:
            asset['title']=title.replace('|','／')
            asset['tags']=['ABD','醫師待覆核']
            asset['notes']='\n圖稿與來源：'+'、'.join(wik(r['brief']) for r in rs)+'。\n\nAI 生成示意圖，尚未由醫師核准發布。\n'
            asset=app.save(asset,asset['hash']);added+=1
        assetlinks[image]=asset['metadata']
    counts=Counter(r['status'] for r in items.values())
    header='---\npublish: false\nsubspecialty: [ABD]\n---\n\n'
    overview=f'範圍：{len(items)} 篇 ABD concepts。選用 {len(groups)} 張不同圖稿，涵蓋 {sum(len(v) for v in groups.values())} 篇概念；暫緩 {counts["hold"]} 篇，其餘 {sum(v for k,v in counts.items() if k not in ("generated","shared","hold"))} 篇仍在製作／檢查。\n\n'
    guide=('所有圖稿均為 AI 生成教學示意，尚待醫師覆核。原 concepts 與 NR 圖稿保留。此批未上傳或發布。\n\n'
           '每張圖請核對文字、限定詞、箭頭、病灶位置及引用來源。修改文案請進入相應 brief；修改圖片請使用圖片管理的新版功能並保留舊版。\n\n'
           '來源存取層級記在各 brief；搜尋索引／摘要讀回不等於已完整讀過訂閱全文。\n\n'
           '請先看 [[summary-graphics/ABD優先覆核事項]]，整理本輪發現的原筆記疑義。\n\n')
    gallery=header+'# ABD Summary 圖庫\n\n'+overview+guide+'完整進度：[[summary-graphics/ABD覆蓋清單]]。文案索引：[[summary-graphics/ABD文案索引]]。\n\n'
    index=header+'# ABD 文案與醫師覆核索引\n\n'+overview+'| 概念 | 文案與來源 | 圖片管理資料 |\n|---|---|---|\n'
    for image,rs in sorted(groups.items()):
        title=re.search(r'^# (.+)$',(ROOT/rs[0]['brief']).read_text(encoding='utf-8-sig'),re.M)[1]
        gallery+='## '+title+'\n\n'+ '、'.join(wik(r['brief']) for r in rs)+'\n\n![['+image.removeprefix('vault/')+']]\n\n'
        gallery+='圖片資料：'+wik(assetlinks[image])+'。\n\n'
        for r in rs:index+='| [[concepts/'+r['slug']+']] | '+wik(r['brief'])+' | '+wik(assetlinks[image])+' |\n'
    coverage=header+'# ABD concept 圖稿覆蓋清單\n\n'+overview+'暫緩是範圍或來源決策，不代表原概念已正確。`製作中` 項目尚未交付圖面。\n\n| Concept | 狀態 | 原因與範圍 | 覆核筆記 |\n|---|---|---|---|\n'
    names={'generated':'待醫師覆核','shared':'共用圖／待醫師覆核','hold':'暫緩','pending':'製作中','candidate':'製作中','text-ready':'文案就緒','sourcechecked-ready':'文案就緒'}
    for slug,r in sorted(items.items()):
        brief=wik(r['brief']) if r.get('brief') and (ROOT/r['brief']).exists() else '—'
        coverage+='| [[concepts/'+slug+']] | '+names.get(r['status'],r['status'])+' | '+r['reason'].replace('|','／').replace('\n',' ')+' | '+brief+' |\n'
    (VAULT/'summary-graphics/ABD Summary 圖庫.md').write_text(gallery,encoding='utf-8')
    (VAULT/'summary-graphics/ABD文案索引.md').write_text(index,encoding='utf-8')
    (VAULT/'summary-graphics/ABD覆蓋清單.md').write_text(coverage,encoding='utf-8')
    review=VAULT/'醫師覆核-ABD Summary圖-2026-09-07.md'
    if not review.exists():
        review.write_text(header+'# ABD Summary 圖：醫師覆核入口\n\n'+guide+'- [[summary-graphics/ABD Summary 圖庫]]：逐張看圖。\n- [[summary-graphics/ABD文案索引]]：開啟可編輯文字、逐點來源與相關題目。\n- [[summary-graphics/ABD覆蓋清單]]：檢視全部 252 篇 concept 的產製／暫緩狀態。\n\n## 醫師覆核紀錄\n\n請在此留下待修內容，或直接修改各 brief／圖片管理中的醫師備註。核准後再經發布流程上傳；本頁不自動核准任何圖。\n',encoding='utf-8')
    (OUT/'integrated-manifest.json').write_text(json.dumps(list(items.values()),ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(dict(concepts=len(items),status=dict(counts),selected_images=len(groups),new_local_assets=added,revised_local_assets=revised,uploaded=0),ensure_ascii=False))
if __name__=='__main__':main()
