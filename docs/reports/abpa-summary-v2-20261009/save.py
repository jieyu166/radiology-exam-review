from pathlib import Path
import hashlib,json,re,sys,shutil
from PIL import Image
root=Path(__file__).resolve().parents[3]
report=Path(__file__).parent
sys.path.insert(0,str(root/'scripts'))
from image_asset_manager import Manager
source=root/'vault/concepts/allergic-bronchopulmonary-aspergillosis.md'
source_bytes=source.read_bytes()
source_sha=hashlib.sha256(source_bytes).hexdigest()
text=source_bytes.decode('utf-8-sig')
image_rel='vault/summary-graphics/images/remaining-chcv-allergic-bronchopulmonary-aspergillosis-v2.png'
dest=root/image_rel
assert not dest.exists(), 'v2 already exists; do not overwrite'
shutil.copyfile(Path(sys.argv[1]),dest)
sha=hashlib.sha256(dest.read_bytes()).hexdigest()
with Image.open(dest) as im:
 size=im.size
 im.verify()
brief=root/'vault/summary-graphics/briefs/remaining-chcv-allergic-bronchopulmonary-aspergillosis.md'
manager=Manager(root)
asset=manager.read('asset-d1059eb0a807a145')
old_versions=json.loads(json.dumps(asset['versions']))
for p in [brief,manager.meta_path(asset['id'])]:
 backup=report/(p.name+'.before.md')
 assert not backup.exists()
 shutil.copyfile(p,backup)
refs='\n'.join(line for line in text.splitlines() if re.match(r'^\[\^(1|2|3|4|7)\]:',line))
qids=sorted(set(re.findall(r'20\d{2}-\d{3}',text)))
qlinks=['[[questions/'+q[:4]+'/'+q+']] ' for q in qids if (root/'vault/questions'/q[:4]/(q+'.md')).is_file()]
prompt=(report/'prompt.txt').read_text(encoding='utf-8')
content=f'''---
publish: false
subspecialty: [CH]
source_concept: allergic-bronchopulmonary-aspergillosis
source_concepts: ["allergic-bronchopulmonary-aspergillosis"]
source_sha256: {source_sha}
date: 2026-10-09
status: image-generated-needs-physician-review
generation_method: builtin-imagegen
---

# ABPA：支氣管擴張與黏液栓

![[summary-graphics/images/remaining-chcv-allergic-bronchopulmonary-aspergillosis-v2.png]]

> [!warning] 待醫師覆核
> 教學插畫與亮度比較示意；不是病例影像。尚未上傳或部署。

來源概念：[[concepts/allergic-bronchopulmonary-aspergillosis]]

圖片管理：[[summary-graphics/assets/asset-d1059eb0a807a145]]

## 圖像重點與來源

- 氣喘／CF 背景；典型中央型、上葉優勢的支氣管擴張，周邊亦可累及。[^1][^2][^3]
- Finger-in-glove：分枝狀黏液填滿擴張的支氣管。[^1][^7]
- HAM：非顯影 CT 上，黏液比背部肌肉更白；本圖只有相對亮度示意。[^2][^4]
- Fleeting opacities、單一黏液栓的阻塞／閉鎖鑑別，以及臨床與過敏免疫檢驗整合。[^1][^2][^3][^7]

## 本輪讀回與內容取捨

三欄標題、CF、周邊累及例外、HAM 比較文字及底部待覆核標示可讀。已將舊圖仿 CT 改成明確的亮度比較示意。請醫師覆核上葉分支擴張的解剖位置、黏液栓形態與整體內容。圖中比例與亮度不供測量。

省略診斷數值閾值、治療、特異度百分比及完整麴菌病光譜，以控制一張圖的密度。內容依 2026-10-09 最新概念筆記摘要；以下引用與全文閱讀紀錄來自來源筆記，本輪製圖未重新登入或讀取文獻全文，亦未推定醫師已核准圖片。

## 醫師覆核題目

{' '.join(qlinks)}

## 來源紀錄

{refs}

## 精確生成提示詞

```text
{prompt}
```

## 版本紀錄

- 2026-10-09：依最新 concept 製作 v2；保留 v1。原圖稿及資產備份位於 `docs/reports/abpa-summary-v2-20261009/`。
'''
brief.write_text(content,encoding='utf-8',newline='\n')
vid='local-'+sha[:12]
asset['versions'].append(dict(id=vid,url='',local=image_rel,sha256=sha,created='2026-10-09'))
asset['current']=vid
asset['tags']=list(dict.fromkeys(asset['tags']+['2026-10-09更新']))
asset['notes']+='\n2026-10-09：依新版概念筆記生成 v2，待醫師覆核；原 v1 保留。\n'
saved=manager.save(asset,expected=asset['hash'])
assert saved['versions'][:-1]==old_versions
assert saved['current']==vid
assert source.read_bytes()==source_bytes
for link in re.findall(r'\[\[([^\]|]+)',content):
 target=root/'vault'/link
 assert target.is_file() or Path(str(target)+'.md').is_file(),link
result=dict(image=image_rel,sha256=sha,size=size,source_sha256=source_sha,asset=saved['id'],current=vid,old_version_preserved=True,source_unchanged=True,wikilinks='passed',status='needs-physician-review',publication='not-uploaded-not-deployed')
(report/'completed.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(result,ensure_ascii=False))
