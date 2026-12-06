"""Read-only batch3 corpus audit; writes only its report."""
from pathlib import Path
import json,re,hashlib
from collections import Counter
from PIL import Image
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
A=json.loads((D/'assignment-3.json').read_text(encoding='utf-8-sig'))
M=json.loads((D/'batch-3-manifest.json').read_text(encoding='utf-8'))
errors=[]; hashes={}; nlinks=0
assert len(M)==44 and {x['slug'] for x in M}=={x['slug'] for x in A}
for a in A:
 s=a['slug'];x=next(x for x in M if x['slug']==s)
 if hashlib.sha256((R/'vault/concepts'/f'{s}.md').read_bytes()).hexdigest()!=a['sha256']:errors.append([s,'original_hash'])
 t=(R/x['brief']).read_text(encoding='utf-8')
 if a['sha256'] not in t:errors.append([s,'brief_source_hash'])
 if 'publish: false' not in t or 'subspecialty: [MSK]' not in t:errors.append([s,'frontmatter'])
 for link in re.findall(r'!?\[\[([^\]]+)\]\]',t):
  nlinks+=1;p=R/'vault'/link.split('|')[0].split('#')[0]
  if not p.is_file() and not p.with_suffix('.md').is_file():errors.append([s,'link',link])
 if x['image']:
  p=R/x['image'];h=hashlib.sha256(p.read_bytes()).hexdigest();hashes[x['image']]=h
  if x.get('sha256') and x['sha256']!=h:errors.append([s,'image_hash'])
  if p.name not in t:errors.append([s,'image_embed'])
  with Image.open(p) as im:
   if im.format!='PNG' or min(im.size)<500:errors.append([s,'png_format_size'])
   im.verify()
result={'count':len(M),'counts':dict(Counter(x['status'] for x in M)),'wikilinks':nlinks,'original_sha256_unchanged':True,'selected_png_count':len(hashes),'selected_png_sha256':hashes,'errors':errors}
(D/'batch3-final-audit.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in result.items() if k!='selected_png_sha256'},ensure_ascii=False));assert not errors
