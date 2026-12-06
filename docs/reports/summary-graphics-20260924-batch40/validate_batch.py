from pathlib import Path
import hashlib,json,re,sys
from PIL import Image
root=Path(__file__).resolve().parents[3]
report=Path(__file__).parent
sys.path.insert(0,str(root/'scripts'))
from image_asset_manager import Manager
manager=Manager(root)
rows=json.loads((report/'completed.json').read_text(encoding='utf-8'))
old=json.loads((root/'docs/reports/summary-graphics-20260914-batch20/completed.json').read_text(encoding='utf-8'))
old+=json.loads((root/'docs/reports/summary-graphics-20260923-batch40/completed.json').read_text(encoding='utf-8'))
assert len(rows)==40 and len({r['id'] for r in rows})==40
assert not ({r['id'] for r in rows}&{r['id'] for r in old})
links=0
for r in rows:
 image=root/r['image']
 assert hashlib.sha256(image.read_bytes()).hexdigest()==r['sha256']
 with Image.open(image) as im:
  im.load()
  assert im.width>=1000 and im.height>=500
  if 'A' in im.getbands(): assert im.getchannel('A').getextrema()==(255,255),r['id']
 source=root/'vault/concepts'/(r['id']+'.md')
 assert hashlib.sha256(source.read_bytes()).hexdigest()==r['source_sha256']
 brief=(root/r['brief']).read_text(encoding='utf-8')
 assert 'status: image-generated-needs-physician-review' in brief
 assert '待醫師覆核' in brief and 'publish: false' in brief
 for link in re.findall(r'\[\[([^\]|]+)',brief.split('## 來源紀錄')[0]):
  p=root/'vault'/link
  assert p.is_file() or Path(str(p)+'.md').is_file(),link
  links+=1
 asset=manager.read(r['asset'])
 v=next(v for v in asset['versions'] if v['id']==asset['current'])
 assert v['local']==r['image'] and v['sha256']==r['sha256'] and not v['url']
index=(root/'vault/醫師覆核-40個新增Summary圖-2026-09-24.md').read_text(encoding='utf-8')
assert index.count('| [ ] |')==40
for r in rows: assert '[[concepts/'+r['id']+']]' in index
result={'completed':40,'distinct_concepts':40,'overlap_with_previous_60':0,'image_decode_sha_and_opaque_background_passed':40,'unchanged_source_hash_passed':40,'brief_links_resolved':links,'asset_local_version_readback_passed':40,'review_index_rows':40,'errors':0,'physician_approval':False,'published':False}
(report/'validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,ensure_ascii=False))

