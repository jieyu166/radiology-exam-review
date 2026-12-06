from pathlib import Path
import hashlib, shutil, sys, json, re
from PIL import Image
root=Path.cwd()
report=root/'docs/reports/holt-oram-summary-20261018/v2'
report.mkdir(exist_ok=True)
concept=root/'vault/concepts/holt-oram-syndrome.md'
brief=root/'vault/summary-graphics/briefs/cv-ped-holt-oram-syndrome.md'
sys.path.insert(0,str(root/'scripts'))
from image_asset_manager import Manager
m=Manager(root)
asset=m.read('asset-18ffe9645a0b69c2')
for p in [concept,brief,m.meta_path(asset['id'])]:
    dest=report/(p.stem+'.before.md')
    assert not dest.exists()
    shutil.copy2(p,dest)
src=Path('C:/Users/jai16/AppData/Local/Temp/codex-clipboard-eb148bfe-1697-484c-afae-5226c45b760d.png')
shutil.copy2(src,report/'user-provided-hand-original.png')
old='cv-ped-holt-oram-syndrome-v1.png'
new='cv-ped-holt-oram-syndrome-v2.png'
rel='vault/summary-graphics/images/'+new
out=root/rel
assert not out.exists()
shutil.copy2(Path(sys.argv[1]),out)
sha=hashlib.sha256(out.read_bytes()).hexdigest()
before=concept.read_bytes()
assert old.encode() in before
concept.write_bytes(before.replace(old.encode(),new.encode()))
text=brief.read_text(encoding='utf-8').replace(old,new)
text=text.replace('原創 AI 教學示意，非病例影像；手部骨骼與心腔為簡化圖，不作影像測量或診斷依據。','手部改用使用者提供的 X 光影像，左側正常、右側 radial ray 異常；心腔仍為 AI 教學示意。此影像不代表已確認個案的 Holt-Oram 診斷。')
text=text.replace('- 手部以正常定位與橈骨／拇指發育不全示例比較；文字列出拇指缺如、三節指骨等不同表現，不代表同時發生。[^1]','- 手部依使用者指定更換為 X 光比較：左側正常、右側 radial ray 異常；文字列出疾病的不同表現，不表示全部出現在這張影像。[^1]')
text=text.replace('- 橈骨位在拇指側、尺骨位在小指側；異常示例的橈側偏與拇指大小是否合宜。','- 覆核貼入影像是否忠實保留原始骨骼、方向與軟組織輪廓。原始提供檔另存於本輪報告資料夾，便於逐一比對。')
text=text.replace('- 圖中兩個手部是比較示例，不能用來判斷同一患者左右手的嚴重程度。','- 左／右是圖片中的位置，不推定兩張手部影像來自同一患者；不推定影像個案已確診 Holt-Oram。')
text=re.sub(r'^source_sha256: .*$', 'source_sha256: '+hashlib.sha256(before).hexdigest(),text,flags=re.M)
text=text.replace(asset['versions'][0]['sha256'],sha)
text+='''

## v2：替換手部影像（2026-10-18）

- 使用者提供 X 光並指定「左邊正常、右邊 radial ray」；移除原手部插畫與 Radius／Ulna／Thumb 標線。
- 手部圖片標示「使用者提供」，未推定來自任何網站。來源作者／原始出處尚未提供。
- 保留心臟示意及其他文字，頁尾改為區別提供影像與心臟示意。新版待醫師覆核，尚未上傳。
- 由內建 imagegen 合成；不宣稱影像像素與原始檔完全一致。原始檔保留於 `docs/reports/holt-oram-summary-20261018/v2/user-provided-hand-original.png`。
- 完整編輯提示詞：`docs/reports/holt-oram-summary-20261018/v2/prompt.md`。
'''
brief.write_text(text,encoding='utf-8')
vid='local-'+sha[:12]
asset['current']=vid
asset['versions'].append({'id':vid,'url':'','local':rel,'sha256':sha,'created':'2026-10-18'})
asset['notes']+='\nv2：手部改為使用者提供 X 光；左正常、右 radial ray 異常；新版待醫師覆核，未上傳。\n'
m.save(asset,expected=asset['hash'])
assert m.read(asset['id'])['current']==vid
assert concept.read_bytes().replace(new.encode(),old.encode())==before
assert new in brief.read_text(encoding='utf-8')
with Image.open(out) as im:
    dims=im.size
    im.verify()
result={'image':rel,'dimensions':dims,'sha256':sha,'current':vid,'original_input_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'concept_body_preserved':True,'published':False}
(report/'completed.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(result,ensure_ascii=False,indent=2))
