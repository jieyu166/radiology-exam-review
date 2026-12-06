from pathlib import Path
import sys, hashlib, shutil, json, re
from PIL import Image
root=Path.cwd()
report=root/'docs/reports/holt-oram-summary-20261018'
concept=root/'vault/concepts/holt-oram-syndrome.md'
image_rel='vault/summary-graphics/images/cv-ped-holt-oram-syndrome-v1.png'
brief_rel='vault/summary-graphics/briefs/cv-ped-holt-oram-syndrome.md'
image=root/image_rel
brief=root/brief_rel
assert not image.exists() and not brief.exists()
original=concept.read_bytes()
shutil.copy2(concept, report/'holt-oram-syndrome.before.md')
shutil.copy2(Path(sys.argv[1]),image)
sha=hashlib.sha256(image.read_bytes()).hexdigest()
aid='asset-'+hashlib.sha256(image_rel.encode()).hexdigest()[:16]
vid='local-'+sha[:12]
sys.path.insert(0,str(root/'scripts'))
from image_asset_manager import Manager
m=Manager(root)
assert not m.meta_path(aid).exists()
m.save({'id':aid,'title':'Holt-Oram syndrome｜心手症候群','tags':['CV','PED','醫師待覆核'],'current':vid,'versions':[{'id':vid,'url':'','local':image_rel,'sha256':sha,'created':'2026-10-18'}],'notes':'\n來源概念：[[concepts/holt-oram-syndrome]]。\n圖稿：[[summary-graphics/briefs/cv-ped-holt-oram-syndrome]]。\n待醫師覆核；未上傳。\n'})
brief.write_text(f'''---
publish: false
subspecialty: [CV, PED]
source_concept: holt-oram-syndrome
source_concepts: [holt-oram-syndrome]
source_sha256: {hashlib.sha256(original).hexdigest()}
date: 2026-10-18
status: image-generated-needs-physician-review
generation_method: builtin-imagegen
---

# Holt-Oram syndrome｜心手症候群

![[summary-graphics/images/cv-ped-holt-oram-syndrome-v1.png]]

> [!warning] 待醫師覆核
> 原創 AI 教學示意，非病例影像；手部骨骼與心腔為簡化圖，不作影像測量或診斷依據。尚未上傳部署。

來源概念：[[concepts/holt-oram-syndrome]]

圖片管理：[[summary-graphics/assets/{aid}]]

相關考題：[[questions/2019/2019-040|2019-040]]、[[questions/2022/2022-502|2022-502]]

## Summary 圖重點

- TBX5、體染色體顯性遺傳；橈側列／拇指異常與心臟異常相連。[^1][^2]
- 手部以正常定位與橈骨／拇指發育不全示例比較；文字列出拇指缺如、三節指骨等不同表現，不代表同時發生。[^1]
- ASD、VSD 分成兩張心腔簡圖；ASD 畫在心房中膈，VSD 畫在心室中膈。傳導異常另列，不與結構缺損混為一談。[^1]
- 橈側列異常時提醒評估心臟；胎兒心超來自原概念的 STATdx 引用，本輪未重新登入該來源。
- 下肢、腎臟或顱面異常提示考慮其他診斷，不寫成絕對排除。[^1]

## 醫師覆核重點

- 橈骨位在拇指側、尺骨位在小指側；異常示例的橈側偏與拇指大小是否合宜。
- 圖中兩個手部是比較示例，不能用來判斷同一患者左右手的嚴重程度。
- Secundum ASD 應在心房中膈中段；VSD 示例位於肌肉部心室中膈。請確認標線及 RA／LA／RV／LV 對應。
- 原文 2019 年 coarctation 答案有爭議、2022 年 pulmonary atresia 為考題答案；本圖不將這些考題選項列為絕對排除條件。
- 省略來源不同的盛行率、心臟異常比例及新發突變比例，避免圖像過度擁擠。

## 來源與本輪查核範圍

以 2026-10-17 更新的 concept 為內容來源。2026-10-18 另查 GeneReviews 與原始病例系列的公開摘要／搜尋可讀內容，核對 radial ray、ASD／VSD、傳導異常、TBX5 與非典型器官受累。原 concept 所載「全文已讀」為既有紀錄，不代表本輪重新閱讀所有全文。

[^1]: Vanlerberghe C, Petit F. Holt-Oram Syndrome. GeneReviews. [NBK1111](https://www.ncbi.nlm.nih.gov/books/NBK1111/). 原 concept 記載更新日期 2025-07-31。
[^2]: Vanlerberghe C, et al. Holt-Oram syndrome: clinical and molecular description of 78 patients with TBX5 variants. Eur J Hum Genet. 2019;27:360–368. doi:10.1038/s41431-018-0303-3. [PubMed](https://pubmed.ncbi.nlm.nih.gov/30552424/).

## 產製紀錄

- 內建 imagegen；提示詞：`docs/reports/holt-oram-summary-20261018/prompts.md`。
- SHA256：`{sha}`。
- 檢查圖片可解碼、概念圖像連結、圖稿及資產 current；AI 檢查不等於醫師核准。
''',encoding='utf-8')
text=original.decode('utf-8-sig')
nl='\r\n' if '\r\n' in text else '\n'
block=('> [!info] Summary 圖・待醫師覆核\n> ![[summary-graphics/images/cv-ped-holt-oram-syndrome-v1.png]]\n> [[summary-graphics/images/cv-ped-holt-oram-syndrome-v1.png|開啟原尺寸圖片]] · [[summary-graphics/briefs/cv-ped-holt-oram-syndrome|圖稿與覆核紀錄]]\n> 心手症候群：橈側列、心臟中膈與傳導異常的教學示意。\n\n').replace('\n',nl)
marker='# holt-oram-syndrome'+nl+nl
assert text.count(marker)==1
updated=text.replace(marker,marker+block,1)
concept.write_bytes(updated.encode('utf-8'))
assert concept.read_bytes().decode('utf-8').replace(block,'',1)==text
for target in re.findall(r'\[\[([^\]|]+)(?:\|[^\]]*)?\]\]',block+brief.read_text(encoding='utf-8')):
    p=root/'vault'/target
    assert p.exists() or p.with_suffix('.md').exists(),target
with Image.open(image) as im:
    dims=im.size
    im.verify()
assert m.read(aid)['current']==vid
result={'image':image_rel,'brief':brief_rel,'asset':aid,'sha256':sha,'dimensions':dims,'concept_body_preserved':True,'links_resolve':True,'published':False}
(report/'completed.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(result,ensure_ascii=False,indent=2))
