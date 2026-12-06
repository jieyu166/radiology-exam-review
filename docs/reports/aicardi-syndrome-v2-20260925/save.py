from pathlib import Path
import hashlib,json,re,shutil,sys
from PIL import Image
ROOT=Path(__file__).resolve().parents[3]; REPORT=Path(__file__).parent
sys.path.insert(0,str(ROOT/'scripts'))
from image_asset_manager import Manager
m=Manager(ROOT); spec=json.loads((REPORT/'edit.json').read_text(encoding='utf-8'))
brief=ROOT/'vault/summary-graphics/briefs/aicardi-syndrome.md'
concept=ROOT/'vault/concepts/aicardi-syndrome.md'
asset=m.read('asset-da53ef762067bcd6')
for p in [brief,concept,m.meta_path(asset['id'])]:
    backup=REPORT/(p.parent.name+'-'+p.stem+'.before.md')
    if not backup.exists():shutil.copy2(p,backup)
relative='vault/summary-graphics/images/aicardi-syndrome-v2.png'
content=Path(spec['generated']).read_bytes();sha=hashlib.sha256(content).hexdigest();dest=ROOT/relative
if dest.exists():assert dest.read_bytes()==content
else:
    with dest.open('xb') as f:f.write(content)
with Image.open(dest) as im:size=im.size;im.verify()
old=concept.read_text(encoding='utf-8')
callout='> [!info] Summary 圖・醫師已覆核\n> ![[summary-graphics/images/aicardi-syndrome-v2.png]]\n> 教學摘要圖；2026-09-25 醫師確認覆核。'
new,n=re.subn(r'> \[!info\] Summary 圖.*?(?=\n\n)',callout,old,count=1,flags=re.S)
assert n==1 and old.split('**Aicardi',1)[1]==new.split('**Aicardi',1)[1]
concept.write_text(new,encoding='utf-8',newline='\n')
srcsha=hashlib.sha256(concept.read_bytes()).hexdigest()
b=brief.read_text(encoding='utf-8').replace('status: image-generated-needs-physician-review','status: physician-reviewed')
b=re.sub(r'source_sha256: "[^"]+"',f'source_sha256: "{srcsha}"',b,count=1)
b=b.replace('aicardi-syndrome-v1.png','aicardi-syndrome-v2.png')
b=b.replace('> [!warning] 醫師覆核前草稿','> [!success] 醫師已覆核')
b=b.replace('生成後需逐字核對、醫師覆核。','本圖已於 2026-09-25 由醫師確認覆核；此狀態僅限本張 Summary 圖。')
b+='\n\n## 2026-09-25 v2 覆核標註更新\n\n依醫師確認，僅將頁尾「示意圖・教學摘要・醫師覆核前草稿」改為「示意圖・教學摘要・醫師已覆核」。已視覺讀回頁尾、三主徵、不一定全部具備及囊腫非三主徵提醒，未新增醫學內容。保留 v1；v2 尚未上傳或部署。\n\n圖片管理：[[summary-graphics/assets/asset-da53ef762067bcd6]]。\n\n### 編輯提示詞（內建 imagegen）\n\n```text\n'+spec['prompt']+'\n```\n'
brief.write_text(b,encoding='utf-8',newline='\n')
vid='local-'+sha[:12];expected=asset['hash']
asset['versions'].append({'id':vid,'url':'','local':relative,'sha256':sha,'created':'2026-09-25'})
asset['current']=vid;asset['tags']=[x for x in asset['tags'] if x!='醫師待覆核']+['醫師已覆核']
asset['notes']+='\n2026-09-25：醫師確認本張 Summary 圖已覆核，v2 更新頁尾標示；保留原版本與 URL，新版本尚未上傳／部署。\n'
m.save(asset,expected=expected)
assert m.read(asset['id'])['current']==vid
for p in [brief,concept]:
    for link in re.findall(r'\[\[([^\]|]+)',p.read_text(encoding='utf-8')):
        target=ROOT/'vault'/link
        assert target.is_file() or Path(str(target)+'.md').is_file() or (ROOT/'vault/concepts'/(link+'.md')).is_file(),link
result={'image':relative,'sha256':sha,'size':size,'image_integrity':'passed','links':'passed','concept_body_unchanged':True,'current':vid,'published':False}
(REPORT/'result.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(result,ensure_ascii=False))
