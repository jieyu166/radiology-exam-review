from pathlib import Path
import hashlib,json,re,sys,subprocess
from PIL import Image
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
sys.path.insert(0,str(R/'scripts'))
from image_asset_manager import Manager
a=Manager(R).read('asset-da53ef762067bcd6');v=next(x for x in a['versions'] if x['id']==a['current'])
p=R/v['local'];assert hashlib.sha256(p.read_bytes()).hexdigest()==v['sha256']
with Image.open(p) as im:im.verify()
c=(R/'vault/concepts/aicardi-syndrome.md').read_text(encoding='utf-8')
baseline=D/'concepts-aicardi-syndrome.before.md'
if not baseline.exists():
    original=subprocess.check_output(['git','show','HEAD:vault/concepts/aicardi-syndrome.md'],cwd=R)
    baseline.write_bytes(original)
before=baseline.read_text(encoding='utf-8')
assert c.split('**Aicardi',1)[1]==before.split('**Aicardi',1)[1]
for f in [R/'vault/concepts/aicardi-syndrome.md',R/'vault/summary-graphics/briefs/aicardi-syndrome.md']:
    for link in re.findall(r'\[\[([^\]|]+)',f.read_text(encoding='utf-8')):
        t=R/'vault'/link
        assert t.is_file() or Path(str(t)+'.md').is_file() or (R/'vault/concepts'/(link+'.md')).is_file(),link
result={'image':v['local'],'sha256':v['sha256'],'image_integrity':'passed','links':'passed','concept_body_unchanged':True,'current':a['current'],'published':False}
(D/'result.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(result,ensure_ascii=False))
