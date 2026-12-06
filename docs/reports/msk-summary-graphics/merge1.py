from pathlib import Path
import json
p=Path('docs/reports/msk-summary-graphics'); a=json.loads((p/'batch-1-config.json').read_text(encoding='utf-8-sig')); b=json.loads((p/'batch-1-more.json').read_text(encoding='utf-8-sig')); d={c['slug']:c for c in a+b}; (p/'batch-1-config.json').write_text(json.dumps(list(d.values()),ensure_ascii=False,indent=2),encoding='utf-8')
