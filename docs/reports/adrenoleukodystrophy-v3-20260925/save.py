from pathlib import Path
import hashlib,json,re,shutil,sys
from PIL import Image
ROOT=Path(__file__).resolve().parents[3]
REPORT=Path(__file__).parent
sys.path.insert(0,str(ROOT/'scripts'))
from image_asset_manager import Manager
m=Manager(ROOT)
spec=json.loads((REPORT/'edit.json').read_text(encoding='utf-8'))
brief=ROOT/'vault/summary-graphics/briefs/adrenoleukodystrophy.md'
concept=ROOT/'vault/concepts/adrenoleukodystrophy.md'
assetpath=ROOT/'vault/summary-graphics/assets/asset-1875de6e017a6465.md'
for p in [brief,concept,assetpath]:
    backup=REPORT/(p.stem+'.before.md')
    if not backup.exists():shutil.copy2(p,backup)
relative='vault/summary-graphics/images/adrenoleukodystrophy-v3.png'
dest=ROOT/relative
content=Path(spec['generated']).read_bytes()
sha=hashlib.sha256(content).hexdigest()
if dest.exists():assert dest.read_bytes()==content
else:
    with dest.open('xb') as f:f.write(content)
with Image.open(dest) as im:size=im.size; im.verify()
old=concept.read_text(encoding='utf-8')
original_body=old.split('**男童',1)[1]
new_callout='''> [!info] Summary 圖・醫師已覆核
> ![[summary-graphics/images/adrenoleukodystrophy-v3.png]]
> 圖片來源：Radiopaedia。依醫師指定更新 DDx 與覆核標示。
'''
new,n=re.subn(r'> \[!info\] Summary 圖.*?(?=\n\n)',new_callout.rstrip(),old,count=1,flags=re.S)
assert n==1 and new.split('**男童',1)[1]==original_body
concept.write_text(new,encoding='utf-8',newline='\n')
srcsha=hashlib.sha256(concept.read_bytes()).hexdigest()
b=brief.read_text(encoding='utf-8')
b=b.replace('status: image-generated-needs-physician-review','status: physician-reviewed')
b=re.sub(r'source_sha256: "[^"]+"',f'source_sha256: "{srcsha}"',b,count=1)
b=b.replace('> [!warning] 圖稿文案已讀回，仍待醫師覆核\n> 本輪只核實下列圖中文字；原筆記的研究／人工項狀態不變。存取層級詳見新增引用。','> [!success] 本張 Summary 圖：醫師已覆核\n> 2026-09-25 依醫師指示更新頁尾、圖片來源及 DDx 三行。覆核僅限本圖；概念全文未因此改列已覆核。')
b=b.replace('![Summary 圖](https://img-hosting.jieyu166.workers.dev/i/eEJux6R.png)','![[summary-graphics/images/adrenoleukodystrophy-v3.png]]')
b=b.replace('AI 讀回：文字五點一致；T2後部對稱白質與T1+C周邊強化分框呈現，均標概念示意；仍待醫師核對。','新版已讀回原五點、DDx 三行與頁尾；T2 與 T1+C 分框保留。imagegen 編輯不等於逐像素原圖保證，MRI 原始依據請回查 v2 與下列病例連結。')
b+='''

## 2026-09-25 醫師指定修訂（v3）

- 頁尾：**醫師已覆核｜圖片來源：Radiopaedia**。
- 新增 **DDx** 方框，三行依醫師原文：
  - Alexander 額葉為主
  - Krabbe 後肢/錐體束及視放射
  - MS 不對稱且年長
- 移除 T2／T1+C 標題的「概念示意」字樣；原 MRI 保留為編輯輸入，未另行搜尋替換病例。
- MRI 來源依既有紀錄及醫師提供：[Radiopaedia case](https://radiopaedia.org/cases/adrenoleukodystrophy-11?lang=us)。本次未重新查證病例授權或原始影像。
- [[concepts/adrenoleukodystrophy]]；[[questions/2021/2021-165]]；[[summary-graphics/assets/asset-1875de6e017a6465]]。
- 保留 v1、v2；v3 尚未上傳 Cloudflare 或部署。

### 精確編輯提示詞（內建 imagegen）

```text
'''+spec['prompt']+'\n```\n'
brief.write_text(b,encoding='utf-8',newline='\n')
a=m.read('asset-1875de6e017a6465');expected=a['hash'];vid='local-'+sha[:12]
assert vid not in [v['id'] for v in a['versions']]
a['versions'].append({'id':vid,'url':'','local':relative,'sha256':sha,'created':'2026-09-25'})
a['current']=vid
a['tags']=[t for t in a['tags'] if t!='醫師待覆核']+['醫師已覆核']
a['notes']+='\n2026-09-25：醫師指定 v3 頁尾為醫師已覆核，新增 DDx 三行；MRI 來源 Radiopaedia（詳 brief），保留歷史版本；本機新版尚未上傳／部署。\n'
m.save(a,expected=expected)
assert m.read(a['id'])['current']==vid
for p in [brief,concept]:
    for link in re.findall(r'\[\[([^\]|]+)',p.read_text(encoding='utf-8')):
        target=ROOT/'vault'/link
        assert target.exists() or Path(str(target)+'.md').exists(),link
result={'image':relative,'sha256':sha,'size':size,'asset':a['id'],'current':vid,'image_integrity':'passed','wikilinks':'passed','concept_body_unchanged':True,'review_status':'physician-reviewed-per-user','upload':'not-performed','deployment':'not-performed'}
(REPORT/'result.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(result,ensure_ascii=False))
