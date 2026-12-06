"""Seed names/tags for untouched generated assets; never upload or edit notes."""
from pathlib import Path
import re
import sys
import json

root = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(root / 'scripts'))
from image_asset_manager import Manager

selected = {}
for brief in sorted((root / 'vault/summary-graphics/briefs').glob('*.md')):
    text = brief.read_text(encoding='utf-8-sig')
    title = re.search(r'^# (.+)$', text, re.M)
    for image in re.findall(r'!\[\[(summary-graphics/images/[^\]|]+)', text):
        value = selected.setdefault('vault/'+image, {'title':title.group(1) if title else brief.stem, 'briefs':[]})
        value['briefs'].append(brief.relative_to(root / 'vault').with_suffix('').as_posix())
        if brief.stem == 'capillary-telangiectasia-vs-ccm':
            value['title'] = title.group(1)
app = Manager(root)
catalog = app.scan()
changed = 0
for asset in catalog['assets']:
    if len(asset['versions']) != 1:
        continue
    local = asset['versions'][0]['local']
    item = selected.get(local)
    if not item or asset['title'] != Path(local).stem or asset['tags'] or asset['notes'].strip():
        continue
    asset['title'] = item['title'].replace('|', '／')
    asset['tags'] = ['NR', '醫師待覆核']
    asset['notes'] = '\n圖稿與來源：'+ '、'.join('[['+b+']]' for b in item['briefs'])+'。\n'
    app.save(asset, asset['hash'])
    changed += 1
print(json.dumps({'assets':len(catalog['assets']),'seeded_metadata':changed,'uploaded':0}))
