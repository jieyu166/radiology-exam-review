"""Record an explicitly inspected image; does not modify image pixels."""
import argparse,json,hashlib,re
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('slug');p.add_argument('version');p.add_argument('qa');args=p.parse_args()
root=Path(__file__).resolve().parents[3]
relative=f'summary-graphics/images/{args.slug}-{args.version}.png'
image=root/'vault'/relative
assert image.is_file()
brief=root/'vault/summary-graphics/briefs'/f'{args.slug}.md'
text=brief.read_text(encoding='utf-8')
text=re.sub(r'^status: .*$', 'status: image-generated-needs-physician-review',text,count=1,flags=re.M)
if '## 選用圖稿' not in text:text+='\n## 選用圖稿\n\n![[%s]]\n\nAI 讀回：%s\n'%(relative,args.qa)
brief.write_text(text,encoding='utf-8')
path=root/'docs/reports/nr-summary-graphics/finish24-manifest.json'
items=json.loads(path.read_text(encoding='utf-8')) if path.exists() else []
items=[item for item in items if item['slug']!=args.slug]
items.append({'slug':args.slug,'image':'vault/'+relative,'sha256':hashlib.sha256(image.read_bytes()).hexdigest(),'qa':args.qa,'physician_review':'pending','tool':'built-in imagegen'})
path.write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(args.slug+' recorded')
