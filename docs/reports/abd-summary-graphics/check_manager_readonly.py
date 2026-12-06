"""Check the existing localhost image manager without uploads or edits."""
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
    assets=[a for a in catalog['assets'] if 'ABD' in a['tags']]
    served={v['local'] for a in assets for v in a['versions']}
    assert paths.issubset(served),'Selected images missing from HTTP catalog'
    checks=[]
    for rel in ['vault/summary-graphics/images/abd-portal-vein-thrombosis-cirrhosis-v1.png','vault/summary-graphics/images/abd-pancreatic-cystic-lesions-v1.png','vault/summary-graphics/images/abd-groin-hernia-v1.png']:
        with urlopen('http://127.0.0.1:8765/api/image?'+urlencode({'path':rel}),timeout=15) as response:
            content=response.read();mime=response.headers.get_content_type()
            assert response.status==200 and mime=='image/png'
        assert hashlib.sha256(content).digest()==hashlib.sha256((ROOT/rel).read_bytes()).digest()
        checks.append({'path':rel,'status':200,'mime':mime,'matches_local_bytes':True})
    result={'selected_images':len(paths),'ABD_assets_in_catalog':len(assets),'selected_images_listed':True,'image_responses':checks,'mutations':0,'browser_ui_tested':False}
    (OUT/'manager-readonly-validation.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result))
if __name__=='__main__':main()
