from pathlib import Path
import sys,json,hashlib,shutil,subprocess,re
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
sys.path.insert(0,str(R/'scripts'))
from image_asset_manager import Manager
m=Manager(R)
rows=[('adrenoleukodystrophy',3,'asset-1875de6e017a6465'),('aicardi-syndrome',2,'asset-da53ef762067bcd6'),('als-imaging',2,'asset-d1c0f547074be336')]
results=[]
for slug,num,aid in rows:
    rel=f'vault/summary-graphics/images/{slug}-v{num}.png';sha=hashlib.sha256((R/rel).read_bytes()).hexdigest()
    a=m.read(aid);v=next((v for v in a['versions'] if v['sha256']==sha and v['url']),None)
    if not v:
        a=m.upload(aid,a['hash'],rel);v=next(v for v in a['versions'] if v['id']==a['current'])
    (D/(slug+'-uploaded.json')).write_text(json.dumps(v,indent=2),encoding='utf-8')
    remote=D/(slug+'-remote.png')
    subprocess.run(['curl.exe','--fail','-sS','-L','-A','Mozilla/5.0',v['url'],'-o',str(remote)],check=True)
    assert hashlib.sha256(remote.read_bytes()).hexdigest()==sha,slug
    p=R/f'vault/concepts/{slug}.md';backup=D/(slug+'-before-publish.md')
    if not backup.exists():shutil.copy2(p,backup)
    text=p.read_text(encoding='utf-8');embed=f'![[summary-graphics/images/{slug}-v{num}.png]]'
    if embed in text:text=text.replace(embed,f'![Summary 圖：{slug}・醫師已覆核]({v["url"]})\n> [開啟原尺寸圖片]({v["url"]})')
    assert v['url'] in text and 'Summary 圖・醫師已覆核' in text
    p.write_text(text,encoding='utf-8',newline='\n')
    stage=R/'tmp/reviewed-three-deploy';shutil.copy2(p,stage/p.relative_to(R))
    b=R/f'vault/summary-graphics/briefs/{slug}.md';bt=b.read_text(encoding='utf-8')
    bt=re.sub(r'source_sha256: "[^"]+"','source_sha256: "'+hashlib.sha256(p.read_bytes()).hexdigest()+'"',bt,count=1)
    marker=f'## v{num} Cloudflare 上傳（2026-09-25）'
    if marker not in bt:bt+=f'\n\n{marker}\n\n[公開新版]({v["url"]})。已下載公開圖片，與本機 SHA256 一致：`{sha}`。部署結果見本次發布紀錄。\n'
    b.write_text(bt,encoding='utf-8',newline='\n')
    a=m.read(aid);a['notes']+=f'\n2026-09-25：v{num} 已上傳 Cloudflare，公開 SHA256 比對一致；本次三圖部署紀錄位於 docs/reports/reviewed-three-20260925。\n';m.save(a,a['hash'])
    results.append({'slug':slug,'version':num,'url':v['url'],'sha256':sha,'remote_hash_match':True})
    print(slug,v['url'],'remote_hash_match',flush=True)
(D/'published-images.json').write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf-8')
stage=R/'tmp/reviewed-three-deploy'
commands=[['scripts/audit_vault_native_cutover.py','--vault','vault','--report','tmp/audit.json'],['scripts/build_vault_site.py','--vault','vault','--output','dist','--report','dist/build-report.json'],['scripts/validate_vault_site.py','--vault','vault','--output','dist','--report','tmp/validate.json'],['scripts/build_static_site.py','--output','dist']]
for args in commands:
    p=subprocess.run([sys.executable,'-B','-X','utf8',*args],cwd=stage,capture_output=True,text=True,encoding='utf-8')
    (D/(Path(args[0]).stem+'.log')).write_text(p.stdout+p.stderr,encoding='utf-8')
    print(args[0],p.returncode,flush=True)
    if p.returncode:print(p.stdout[-1500:],p.stderr[-1500:]);sys.exit(p.returncode)
