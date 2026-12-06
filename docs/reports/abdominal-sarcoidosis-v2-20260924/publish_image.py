from pathlib import Path
import sys,json,hashlib,re
root=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(root/'scripts'))
from image_asset_manager import Manager
m=Manager(root);aid='asset-f823329530aedfcc';a=m.read(aid)
relative='vault/summary-graphics/images/abd-abdominal-sarcoidosis-v2.png'
sha=hashlib.sha256((root/relative).read_bytes()).hexdigest()
v=next((v for v in a['versions'] if v['sha256']==sha and v['url']),None)
if not v:
 a=m.upload(aid,a['hash'],relative)
 v=next(v for v in a['versions'] if v['id']==a['current'])
report=Path(__file__).parent
(report/'published-image.json').write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8')
p=root/'vault/concepts/abdominal-sarcoidosis.md';text=p.read_text(encoding='utf-8')
text=text.replace('![[summary-graphics/images/abd-abdominal-sarcoidosis-v2.png]]','![Summary 圖：腹部 Sarcoidosis（醫師已覆核 v2）]('+v['url']+')')
text=text.replace('> [[summary-graphics/briefs/abd-abdominal-sarcoidosis|更新紀錄與覆核]]','> [開啟原尺寸圖片]('+v['url']+')')
text=text.replace('依 2026-09-24 筆記更新；本機新版尚未發布。','依 2026-09-24 筆記更新；醫師已覆核。')
p.write_text(text,encoding='utf-8')
b=root/'vault/summary-graphics/briefs/abd-abdominal-sarcoidosis.md';t=b.read_text(encoding='utf-8')
t=re.sub(r'source_sha256: [a-f0-9]+','source_sha256: '+hashlib.sha256(p.read_bytes()).hexdigest(),t)
t=t.replace('v2 尚未上傳或部署。','v2 已上傳 Cloudflare，網站部署狀態另見發布紀錄。')
t+='\n## 公開圖片\n\n[Cloudflare v2]('+v['url']+')\n'
b.write_text(t,encoding='utf-8')
print(json.dumps({'id':v['id'],'url':v['url'],'sha256':sha}))
