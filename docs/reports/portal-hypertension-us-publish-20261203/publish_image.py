from pathlib import Path
import sys, shutil, hashlib, json, urllib.request
root=Path.cwd()
report=root/'docs/reports/portal-hypertension-us-publish-20261203'
sys.path.insert(0,str(root/'scripts'))
from image_asset_manager import Manager
m=Manager(root)
aid='asset-f12303d5d1e0abde'
concept=root/'vault/concepts/portal-hypertension-us.md'
brief=root/'vault/summary-graphics/briefs/abd-portal-hypertension-us.md'
src=root/'vault/summary-graphics/images/abd-portal-hypertension-us-v1.png'
rel='vault/summary-graphics/images/abd-portal-hypertension-us-v2.png'
dst=root/rel
for p in [concept,brief,m.meta_path(aid)]:
    backup=report/(p.stem+'.before.md')
    if not backup.exists(): shutil.copy2(p,backup)
sha=hashlib.sha256(src.read_bytes()).hexdigest()
if dst.exists(): assert hashlib.sha256(dst.read_bytes()).hexdigest()==sha
else: shutil.copy2(src,dst)
a=m.read(aid)
v=next((v for v in a['versions'] if v['sha256']==sha and v['url']),None)
if not v:
    a=m.upload(aid,a['hash'],rel)
    v=next(v for v in a['versions'] if v['id']==a['current'])
url=v['url']
req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
data=urllib.request.urlopen(req,timeout=60).read()
assert hashlib.sha256(data).hexdigest()==sha, 'Remote bytes mismatch'
raw=concept.read_bytes()
old=b'https://img-hosting.jieyu166.workers.dev/i/vm3vs9h.png'
assert old in raw or url.encode() in raw
concept.write_bytes(raw.replace(old,url.encode()))
text=brief.read_text(encoding='utf-8').replace('images/abd-portal-hypertension-us-v1.png','images/abd-portal-hypertension-us-v2.png')
text=text.replace('AI 讀圖 QA：已讀圖：離肝箭頭朝肝外，門脈→體循環及脾／腹水為獨立圖標；四句保留可見與支持線索，未列絕對閾值。','舊版 QA 紀錄：原 AI 插畫使用離肝箭頭；2026-12-03 使用者更新圖稿，改含 Doppler 超音波與 paraumbilical veins 解剖圖，該舊版箭頭描述不適用新版。')
if '## 2026-12-03 圖片更新發布' not in text:
    text+=f'\n\n## 2026-12-03 圖片更新發布\n\n- 依使用者指示上傳已修改的本機圖，未重繪。原 v1 檔已由使用者修改，本輪另存 v2；舊公開 URL 保留供追溯。\n- 公開圖片：{url}\n- SHA256：`{sha}`；下載公開圖片比對一致。\n- 本輪授權為圖片更新及部署，未新增醫師覆核核准，保留待醫師覆核。\n- 概念文章內容不改；網站僅替換圖片 URL。\n'
brief.write_text(text,encoding='utf-8')
a=m.read(aid)
a['notes']+=f'\n2026-12-03：使用者授權新版圖片上傳與部署；已另存 v2，保持待醫師覆核。舊 v1 本機路徑已被使用者修改，其歷史 SHA 以舊公開 URL 為準。新版：{url}\n'
m.save(a,expected=a['hash'])
result={'url':url,'sha256':sha,'local':rel,'remote_hash_verified':True}
(report/'upload.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(result,ensure_ascii=False))
