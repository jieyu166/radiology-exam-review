"""Record selected back-half generated artwork without changing medical concepts."""
import json
import re
import shutil
import sys
from pathlib import Path

slug, source, version, qa = sys.argv[1:]
root = Path(__file__).resolve().parents[3]
relative = f'vault/summary-graphics/images/{slug}-{version}.png'
target = root / relative
if target.exists():
    raise SystemExit(f'Refusing to overwrite {target}')
shutil.copy2(source, target)
brief = root / 'vault/summary-graphics/briefs' / f'{slug}.md'
body = brief.read_text(encoding='utf-8-sig')
body = body.replace('status: draft-for-imagegen', 'status: image-generated-needs-physician-review')
if not re.search(r'^publish:', body, re.M):
    body = body.replace('---\n', '---\npublish: false\n', 1)
body = re.sub(r'(^# .+\n)', lambda m: m[0] + f'\n![[summary-graphics/images/{slug}-{version}.png]]\n\n圖像讀回：{qa}\n', body, count=1, flags=re.M)
brief.write_text(body, encoding='utf-8')
manifest = root / 'docs/reports/nr-summary-graphics/back-half-image-manifest.json'
data = json.loads(manifest.read_text(encoding='utf-8-sig'))
if any(row['slug'] == slug for row in data):
    raise SystemExit('Duplicate manifest slug')
data.append(dict(slug=slug, source=source, selected=relative, qa=qa))
manifest.write_text(json.dumps(data, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
print(relative)
