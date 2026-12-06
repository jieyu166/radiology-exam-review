from pathlib import Path
import json,sys
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
sys.path.insert(0,str(R/'scripts'))
from image_asset_manager import Manager
m=Manager(R)
rows=json.loads((D/'published-images.json').read_text(encoding='utf-8'))
commit='134887cb4b5ed6536a899bb9d14fca169f0d5d6d'
action='https://github.com/jieyu166/radiology-exam-review/actions/runs/36091700049'
ids={'adrenoleukodystrophy':'asset-1875de6e017a6465','aicardi-syndrome':'asset-da53ef762067bcd6','als-imaging':'asset-d1c0f547074be336'}
for row in rows:
    slug=row['slug'];p=R/f'vault/summary-graphics/briefs/{slug}.md';t=p.read_text(encoding='utf-8')
    t+=f'\n\n## 正式部署完成（2026-09-25）\n\n[網站概念頁](https://jieyu166.github.io/radiology-exam-review/#/concept/{slug})。提交 `{commit}`；[GitHub Actions]({action}) 建置、驗證、smoke tests 與部署皆成功。已以瀏覽器確認新版圖片及醫師已覆核標示，公開圖片 SHA256 與本機一致。先前尚未上傳／部署字樣為編輯階段歷史紀錄，本節為最新狀態。\n'
    p.write_text(t,encoding='utf-8',newline='\n')
    a=m.read(ids[slug]);a['notes']+=f'\n正式部署完成：{commit}；網站圖片與醫師已覆核標示已確認。之前未上傳／部署敘述為歷史狀態。\n';m.save(a,a['hash'])
deployment={'commit':commit,'actions':action,'conclusion':'success','checks':['audit exit 0','build exit 0','validate exit 0','static build exit 0','CI smoke tests success','three remote SHA256 match','three live concept images visually verified'],'images':rows}
(D/'deployment.json').write_text(json.dumps(deployment,ensure_ascii=False,indent=2),encoding='utf-8')
print('Deployment evidence and three briefs/assets updated.')
