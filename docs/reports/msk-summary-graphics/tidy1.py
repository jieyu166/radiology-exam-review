from pathlib import Path
import json
D=Path('docs/reports/msk-summary-graphics'); A=json.loads((D/'assignment-1.json').read_text(encoding='utf-8-sig')); files=[Path('vault/summary-graphics/briefs')/('msk-'+a['slug']+'.md') for a in A]+[D/'batch-1-config.json',D/'batch-1-completed.json']; repl={'周围':'周圍','旧':'舊','本轮':'本輪','Sahay et al. Blount disease: a rickets mimicker (2016)':'Blount disease: a rickets mimicker (2016)'}
for p in files:
 t=p.read_text(encoding='utf-8-sig'); u=t
 for a,b in repl.items():u=u.replace(a,b)
 if u!=t:p.write_text(u,encoding='utf-8')
