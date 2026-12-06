from pathlib import Path
import sys, shutil, hashlib, json
from PIL import Image
root=Path.cwd()
report=root/'docs/reports/sphenoparietal-summary-20261017/v2'
report.mkdir(exist_ok=True)
concept=root/'vault/concepts/sphenoparietal-sinus.md'
brief=root/'vault/summary-graphics/briefs/nr-sphenoparietal-sinus.md'
sys.path.insert(0,str(root/'scripts'))
from image_asset_manager import Manager
m=Manager(root)
asset=m.read('asset-2549cdf0308c2a0b')
for p in [concept,brief,m.meta_path(asset['id'])]:
    dest=report/(p.stem+'.before.md')
    assert not dest.exists()
    shutil.copy2(p,dest)
old='nr-sphenoparietal-sinus-v1.png'
new='nr-sphenoparietal-sinus-v2.png'
rel='vault/summary-graphics/images/'+new
image=root/rel
assert not image.exists()
shutil.copy2(Path(sys.argv[1]),image)
sha=hashlib.sha256(image.read_bytes()).hexdigest()
before=concept.read_bytes()
assert old.encode() in before
updated=before.replace(old.encode(),new.encode()).replace('局部解剖示意；'.encode(),'顱底解剖示意；'.encode())
concept.write_bytes(updated)
text=brief.read_text(encoding='utf-8').replace(old,new)
text=text.replace('AI 生成的局部解剖示意','AI 生成的顱底解剖示意').replace('顱底局部上視圖：','顱底上視圖：')
text=text.replace('- 後顱窩的橫竇、乙狀竇及岩竇未納入最終解剖圖；右側橫竇僅為回流終點文字。','- v2 補回後顱窩：斜坡中央為 basilar venous plexus，其兩側 inferior petrosal sinus 通向 jugular bulb；後方為 transverse sinus，向外側接 sigmoid sinus，再向前內側彎至 jugular bulb。[^5][^6]')
text=text.replace('ea3769612d1c13ca303b11d41c44179e4ab3ed1cfebb99722c0d0a6a44549cb0',sha)
text += '''

## v2：依醫師指正修訂（2026-10-17）

- 補 basilar venous plexus：位於海綿竇後方的斜坡中央，以網狀靜脈呈現；與兩側岩下竇相通。
- 岩下竇沿 petroclival fissure，由海綿竇區至 jugular bulb 的前內側；並非顱底最外圍的乙狀竇。
- 修正橫竇／乙狀竇：後方橫向段為 transverse sinus，外側 S 形段為 sigmoid sinus，流向 jugular bulb。
- 修正枕骨大孔標線與岩上竇連接；保留 SMCV 文獻分歧及「待醫師覆核」。本次收到修圖意見，未推定新版已核准。
- v1 保留。原 concept 除圖片檔名與 callout 的局部／顱底措辭外未改動。
- 提示詞：`docs/reports/sphenoparietal-summary-20261017/v2/prompts.md`。
- 查證範圍：本次閱讀原始研究的搜尋可讀段落；PMC 全文入口出現驗證頁，未宣稱全文已讀。

[^5]: Venous structures at the craniocervical junction: anatomical variations evaluated by multidetector row CT. [PMC3473745](https://pmc.ncbi.nlm.nih.gov/articles/PMC3473745/). 描述 basilar plexus 位於 clivus、連接雙側 IPS，IPS 沿 petroclival fissure 引流至 jugular bulb。
[^6]: The Jugular Foramen: Imaging Strategy and Detailed Anatomy at 3T. [PMC7051696](https://pmc.ncbi.nlm.nih.gov/articles/PMC7051696/). 描述 IPS 連接海綿竇與 basilar plexus 至 jugular bulb。
'''
import re
text=re.sub(r'^source_sha256: .*$', 'source_sha256: '+hashlib.sha256(before).hexdigest(),text,flags=re.M)
brief.write_text(text,encoding='utf-8')
vid='local-'+sha[:12]
asset['versions'].append({'id':vid,'url':'','local':rel,'sha256':sha,'created':'2026-10-17'})
asset['current']=vid
asset['notes']+='\nv2 依醫師指正補 basilar venous plexus 並修正後顱窩竇標示；新版待醫師覆核，未上傳。\n'
m.save(asset,expected=asset['hash'])
assert m.read(asset['id'])['current']==vid
assert updated.replace(new.encode(),old.encode()).replace('顱底解剖示意；'.encode(),'局部解剖示意；'.encode())==before
with Image.open(image) as im:
    dimensions=im.size
    im.verify()
assert new in brief.read_text(encoding='utf-8') and (root/'vault/summary-graphics/images'/old).exists()
result={'image':rel,'sha256':sha,'dimensions':dimensions,'current':vid,'old_version_preserved':True,'concept_body_preserved':True,'published':False}
(report/'completed.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(result,ensure_ascii=False,indent=2))
