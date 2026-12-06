import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[3]
manifest = root / 'docs/reports/nr-summary-graphics/back-half-image-manifest.json'
data = json.loads(manifest.read_text(encoding='utf-8-sig'))
errors = []
for row in data:
    slug = row['slug']
    row.setdefault('selected', f'vault/summary-graphics/images/{slug}-v1.png')
    image = root / row['selected']
    if not image.is_file():
        errors.append(f'missing image: {slug}')
        continue
    brief = root / 'vault/summary-graphics/briefs' / f'{slug}.md'
    body = brief.read_text(encoding='utf-8-sig')
    body = re.sub(r'^status: .+$', 'status: image-generated-needs-physician-review', body, count=1, flags=re.M)
    if not re.search(r'^publish:', body, re.M):
        body = body.replace('---\n', '---\npublish: false\n', 1)
    embed = '![[summary-graphics/images/' + image.name + ']]'
    if embed not in body:
        body = re.sub(r'(^# .+\n)', lambda m: m[0]+'\n'+embed+'\n\n圖像仍待醫師覆核。\n', body, count=1, flags=re.M)
    brief.write_text(body, encoding='utf-8')
    for target in re.findall(r'\[\[([^\]|]+)', body):
        path = root/'vault'/target
        if not path.is_file() and not path.with_suffix('.md').is_file():
            errors.append(f'broken link: {slug}: {target}')
manifest.write_text(json.dumps(data, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
result = dict(count=len(data), unique=len({x['slug'] for x in data}), errors=errors,
              physician_review='required', image_generation='built-in image_gen', original_concepts_modified=False)
(root/'docs/reports/nr-summary-graphics/back-half-image-verification.json').write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
print(json.dumps(result, ensure_ascii=False))
raise SystemExit(bool(errors) or len(data)!=22)
