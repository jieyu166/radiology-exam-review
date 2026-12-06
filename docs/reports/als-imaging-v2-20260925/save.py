from pathlib import Path
import hashlib,json,re,shutil,sys
from PIL import Image
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
sys.path.insert(0,str(R/'scripts'))
from image_asset_manager import Manager
m=Manager(R);a=m.read('asset-d1c0f547074be336')
s=json.loads((D/'edit.json').read_text(encoding='utf-8'))
c=R/'vault/concepts/als-imaging.md';b=R/'vault/summary-graphics/briefs/als-imaging.md'
for p in [c,b,m.meta_path(a['id'])]:
    backup=D/(p.parent.name+'-'+p.name)
    if not backup.exists():shutil.copy2(p,backup)
relative='vault/summary-graphics/images/als-imaging-v2.png';dest=R/relative
raw=Path(s['generated']).read_bytes();sha=hashlib.sha256(raw).hexdigest()
if dest.exists():assert dest.read_bytes()==raw
else:
    with dest.open('xb') as f:f.write(raw)
with Image.open(dest) as im:im.verify()
old=c.read_text(encoding='utf-8')
callout='> [!info] Summary 圖・醫師已覆核\n> ![[summary-graphics/images/als-imaging-v2.png]]\n> 圖片來源：StatDx, Radiology Case Reports。'
new,n=re.subn(r'> \[!info\] Summary 圖.*?(?=\n\n)',callout,old,count=1,flags=re.S)
assert n==1 and old.split('**ALS',1)[1]==new.split('**ALS',1)[1]
c.write_text(new,encoding='utf-8',newline='\n')
bt=b.read_text(encoding='utf-8').replace('status: image-generated-needs-physician-review','status: physician-reviewed')
bt=re.sub(r'source_sha256: "[^"]+"','source_sha256: "'+hashlib.sha256(c.read_bytes()).hexdigest()+'"',bt,count=1)
bt=bt.replace('![Summary 圖](https://img-hosting.jieyu166.workers.dev/i/FMczbgq.png)','![[summary-graphics/images/als-imaging-v2.png]]')
bt=bt.replace('> [!warning] 醫師覆核前草稿','> [!success] 醫師已覆核')
bt=bt.replace('生成後需逐字核對、醫師覆核。','本張 Summary 圖已於 2026-09-25 由醫師確認覆核；不代表概念全文或其他圖片已覆核。')
bt+='\n\n## 2026-09-25 v2：醫師覆核與圖片來源\n\n依醫師確認更新頁尾為兩行：\n\n- 醫師已覆核\n- 圖片來源：StatDx, Radiology Case Reports\n\n來源依醫師指示與既有紀錄：Bright tongue 為 Radiology Case Reports（DOI 10.1016/j.radcr.2025.05.044）；motor band 與 CST 為上方 StatDx 章節連結。本次未重新下載或查證原始病例。以原有 MRI 為編輯輸入；已視覺讀回三欄文字與新頁尾，未宣稱逐像素一致。\n\n圖片管理：[[summary-graphics/assets/asset-d1c0f547074be336]]。保留 v1 與歷史 URL；v2 尚未上傳或部署。\n\n### 精確編輯提示詞（內建 imagegen）\n\n```text\n'+s['prompt']+'\n```\n'
b.write_text(bt,encoding='utf-8',newline='\n')
vid='local-'+sha[:12];expected=a['hash']
assert vid not in [v['id'] for v in a['versions']]
a['versions'].append({'id':vid,'url':'','local':relative,'sha256':sha,'created':'2026-09-25'})
a['current']=vid;a['tags']=[t for t in a['tags'] if t!='醫師待覆核']+['醫師已覆核']
a['notes']+='\n2026-09-25：醫師確認本圖已覆核，v2 更新頁尾及圖片來源 StatDx, Radiology Case Reports；新版尚未上傳／部署。\n'
m.save(a,expected=expected)
assert m.read(a['id'])['current']==vid
for p in [b,c]:
    for link in re.findall(r'\[\[([^\]|]+)',p.read_text(encoding='utf-8')):
        t=R/'vault'/link
        assert t.is_file() or Path(str(t)+'.md').is_file() or (R/'vault/concepts'/(link+'.md')).is_file(),link
result={'image':relative,'sha256':sha,'current':vid,'image_integrity':'passed','links':'passed','concept_body_unchanged':True,'published':False}
(D/'result.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(result,ensure_ascii=False))
