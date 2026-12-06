"""Read-only HTTP checks; never log CSRF or perform edits/uploads."""
from pathlib import Path
from urllib.request import urlopen
from urllib.parse import urlencode
import hashlib,json
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).parent

def main():
    with urlopen('http://127.0.0.1:8765/api/catalog',timeout=15) as response:
        catalog=json.load(response)
    selected=json.loads((OUT/'integrated-manifest.json').read_text(encoding='utf-8'))
    paths={r['image'] for r in selected if r['status'] in ('generated','shared')}
    served={v['local'] for a in catalog['assets'] for v in a['versions']}
    assert paths.issubset(served),'Selected images missing from HTTP catalog'
    checks=[]
    candidates=sorted(paths)
    samples=set(candidates[::max(1,len(candidates)//5)])
    samples.update(p for p in candidates if not Path(p).name.startswith('msk-'))
    samples.update(p for p in candidates if '-v2.' in p and 'tmj-' in p)
    for rel in sorted(samples):
        with urlopen('http://127.0.0.1:8765/api/image?'+urlencode({'path':rel}),timeout=15) as response:
            content=response.read();mime=response.headers.get_content_type()
            assert response.status==200 and mime=='image/png'
        assert hashlib.sha256(content).digest()==hashlib.sha256((ROOT/rel).read_bytes()).digest()
        checks.append(dict(path=rel,status=200,mime=mime,matches_local_bytes=True))
    result=dict(selected_images=len(paths),MSK_assets_in_catalog=sum('MSK' in a['tags'] for a in catalog['assets']),selected_images_listed=True,image_responses=checks,mutations=0,browser_ui_tested=False)
    (OUT/'manager-readonly-validation.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result))
if __name__=='__main__':main()
