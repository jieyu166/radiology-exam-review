from pathlib import Path
import hashlib,json,re,sys
from PIL import Image
ROOT=Path(__file__).resolve().parents[3]
REPORT=Path(__file__).parent
sys.path.insert(0,str(ROOT/'scripts'))
from image_asset_manager import Manager
sha=lambda b:hashlib.sha256(b).hexdigest()
source=ROOT/'vault/concepts/abdominal-sarcoidosis.md'
raw=source.read_bytes(); text=raw.decode('utf-8')
out=json.loads((REPORT/'output.json').read_text(encoding='utf-8'))
image=Path(out['file']).read_bytes()
rel='vault/summary-graphics/images/abd-abdominal-sarcoidosis-v2.png'
dest=ROOT/rel
assert not dest.exists()
with dest.open('xb') as f:f.write(image)
with Image.open(dest) as im:
 im.load(); assert im.width>=1000 and im.height>=500
 if 'A' in im.getbands():assert im.getchannel('A').getextrema()==(255,255)
manager=Manager(ROOT); aid='asset-f823329530aedfcc'; asset=manager.read(aid)
(REPORT/'asset-before.md').write_bytes(manager.meta_path(aid).read_bytes())
(REPORT/'concept-before.md').write_bytes(raw)
oldversions=list(asset['versions']); oldsha=sha((ROOT/oldversions[0]['local']).read_bytes())
vid='local-'+sha(image)[:12]
asset['versions'].append({'id':vid,'url':'','local':rel,'sha256':sha(image),'created':'2026-09-24'})
asset['current']=vid
asset['tags']=[t for t in asset['tags'] if t!='醫師待覆核']+['醫師已覆核']
asset['notes']+='\n2026-09-24：依新版 concept 更新 v2；[[summary-graphics/briefs/abd-abdominal-sarcoidosis]]。醫師已覆核（使用者明確確認），未上傳。\n'
manager.save(asset,expected=asset['hash'])
pattern=r'> \[!info\] Summary 圖・待醫師覆核\n(?:>[^\n]*\n)*'
match=re.search(pattern,text); assert match
callout='> [!info] Summary 圖・醫師已覆核（v2）\n> ![[summary-graphics/images/abd-abdominal-sarcoidosis-v2.png]]\n> [[summary-graphics/briefs/abd-abdominal-sarcoidosis|更新紀錄與覆核]]\n>\n> 依 2026-09-24 筆記更新；本機新版尚未發布。\n'
updated=text[:match.start()]+callout+text[match.end():]
assert source.read_bytes()==raw
source.write_text(updated,encoding='utf-8')
brief='''---
publish: false
status: physician-reviewed
date: 2026-09-24
generation_method: builtin-imagegen
---

# 腹部 Sarcoidosis：Summary 圖 v2

![[summary-graphics/images/abd-abdominal-sarcoidosis-v2.png]]

來源：[[concepts/abdominal-sarcoidosis]]
圖片管理：[[summary-graphics/assets/asset-f823329530aedfcc]]

## 更新重點與覆核

- [x] 一般 sarcoidosis 族群，肝脾腫大比可見結節常見。
- [x] 脾約 15%／肝約 5% 的結節比例僅代表同一 CT 系列，不混用各研究分母。
- [x] 保留已知肝受累／肝功能異常族群的排序差異。
- [x] MRI 典型低訊號、早期顯著與延遲期變淡；保留大型／融合結節及 CT 時相文獻分歧。
- [x] 淋巴結分布、與 lymphoma 重疊及胸片（chest X-ray）正常不能排除腹部 sarcoidosis。

圖像已讀回文字、比例與布局，醫師已於本對話明確確認審核；本輪文字修正依醫師指示。原 concept 醫學內容未修改，只更新 Summary 圖區塊。舊 v1 與公開 URL 保留在資產版本紀錄；v2 尚未上傳或部署。
既有 brief 已更新，舊版完整備份在 docs/reports/abdominal-sarcoidosis-v2-20260924/brief-before.md。

## 來源

以 2026-09-24 使用者更新的 concept 為主要內容來源，原文完整引用與分歧請由上方連結回查；本次不宣稱重新閱讀全部全文。
另核對原著摘要：[CT 研究 PMID 8208972](https://pubmed.ncbi.nlm.nih.gov/8208972/)；[MRI 研究 PMID 7949680](https://pubmed.ncbi.nlm.nih.gov/7949680/)。

## 醫師覆核題目

- [[questions/2018/2018-365]]

## 生成提示詞

```text
'''+out['prompt']+'\n```\n'
brief=brief.replace('publish: false\n','publish: false\nsubspecialty: [ABD]\nsource_concept: abdominal-sarcoidosis\nsource_sha256: '+sha(source.read_bytes())+'\n',1)
bp=ROOT/'vault/summary-graphics/briefs/abd-abdominal-sarcoidosis.md'
(REPORT/'brief-before.md').write_bytes(bp.read_bytes())
bp.write_text(brief,encoding='utf-8')
assert source.read_text(encoding='utf-8')==updated
assert text[:match.start()]+text[match.end():]==updated.replace(callout,'',1)
after=manager.read(aid);assert after['versions'][:-1]==oldversions and after['current']==vid
assert sha((ROOT/oldversions[0]['local']).read_bytes())==oldsha
for target in re.findall(r'\[\[([^\]|]+)',brief):
 p=ROOT/'vault'/target;assert p.exists() or Path(str(p)+'.md').exists()
result={'image_sha256':sha(image),'source_before_sha256':sha(raw),'source_after_sha256':sha(source.read_bytes()),'image_decode_passed':True,'old_image_preserved':True,'old_versions_preserved':True,'medical_text_unchanged':True,'asset_current':vid,'errors':0,'published':False}
(REPORT/'validation.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result))
