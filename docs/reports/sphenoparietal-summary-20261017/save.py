from pathlib import Path
import sys, hashlib, shutil, json, re
from PIL import Image

root = Path.cwd()
report = root / 'docs/reports/sphenoparietal-summary-20261017'
source = Path(sys.argv[1])
concept = root / 'vault/concepts/sphenoparietal-sinus.md'
image_rel = 'vault/summary-graphics/images/nr-sphenoparietal-sinus-v1.png'
brief_rel = 'vault/summary-graphics/briefs/nr-sphenoparietal-sinus.md'
image = root / image_rel
brief = root / brief_rel
assert not image.exists() and not brief.exists(), 'Do not overwrite existing graphic'
original = concept.read_bytes()
shutil.copy2(concept, report / 'sphenoparietal-sinus.before.md')
shutil.copy2(source, image)
sha = hashlib.sha256(image.read_bytes()).hexdigest()
source_sha = hashlib.sha256(original).hexdigest()
aid = 'asset-' + hashlib.sha256(image_rel.encode()).hexdigest()[:16]
vid = 'local-' + sha[:12]
sys.path.insert(0, str(root / 'scripts'))
from image_asset_manager import Manager
manager = Manager(root)
assert not manager.meta_path(aid).exists()
manager.save({'id':aid,'title':'蝶頂竇 Sphenoparietal sinus：定位與回流變異','tags':['NR','醫師待覆核','venous-sinus'],'current':vid,'versions':[{'id':vid,'url':'','local':image_rel,'sha256':sha,'created':'2026-10-17'}],'notes':'\n來源概念：[[concepts/sphenoparietal-sinus]]。\n來源圖稿：[[summary-graphics/briefs/nr-sphenoparietal-sinus]]。\n未上傳；待醫師覆核。\n'})
body = f'''---
publish: false
subspecialty:
  - NR
source_concept: sphenoparietal-sinus
source_concepts:
  - sphenoparietal-sinus
source_sha256: {source_sha}
date: 2026-10-17
status: image-generated-needs-physician-review
generation_method: builtin-imagegen
---

# 蝶頂竇：蝶骨小翼定位與回流變異

![[summary-graphics/images/nr-sphenoparietal-sinus-v1.png]]

> [!warning] 待醫師覆核
> AI 生成的局部解剖示意，非病例影像、非等比例。尚未上傳或部署。

來源概念：[[concepts/sphenoparietal-sinus]]

圖片管理：[[summary-graphics/assets/{aid}]]

相關考題：[[questions/2016/2016-030|2016-030]]

## 圖像重點

- 顱底局部上視圖：蝶頂竇沿蝶骨小翼後下緣向內側匯入海綿竇；垂體作為中央定位標誌。[^1][^2]
- SMCV 的回流可經海綿竇區、sphenobasal 至翼叢，或 sphenopetrosal 至橫竇；右側為部分路徑的概念箭頭，不表示三條同時存在，也不是完整分類。[^3][^4]
- 文獻對 SMCV 與蝶頂竇的相連關係描述不同，所以主圖沒有畫固定的 SMCV → 蝶頂竇連接。[^1][^2]

## 醫師覆核重點與原筆記差異

- Posey 2023 報告所見蝶頂竇向內側入海綿竇，並包含 superficial Sylvian vein 屬支；San Millán Ruíz 2004 則未見 SMCV 與小翼竇相連。兩者研究結果並列，不以單一固定管路消除分歧。
- 原 concept 導讀使用「收 SMCV 後有三條出路」的考題記憶說法；本圖將局部小翼竇與較廣義的 SMCV 回流型分開。原文與考題答案未改寫，請醫師評估是否同步修訂措辭。
- 後顱窩的橫竇、乙狀竇及岩竇未納入最終解剖圖；右側橫竇僅為回流終點文字。
- 請覆核小翼後下緣的位置、蝶頂竇匯入海綿竇的端點及整體解剖比例。AI 讀回不是醫師核准。

## 來源與查閱範圍

2026-10-17 使用 PubMed 摘要、圖說與搜尋可讀的原始研究內容核對；PMC 全文頁遭驗證畫面、部分圖片頁載入失敗，未宣稱已讀全文或完成五來源查證。已搜尋顱底 venous sinus 圖例，但最終圖片為原創 AI 示意，不是原圖轉載。

[^1]: Posey G, et al. The Sphenoparietal Sinus Revisited: Anatomical and Histological Study With Application to Interventional Procedures and Skull Base Surgery. Cureus. 2023;15:e33419. doi:10.7759/cureus.33419. [PubMed 摘要與 Figure 1、2、5 圖說](https://pubmed.ncbi.nlm.nih.gov/36751209/).
[^2]: San Millán Ruíz D, et al. The Sphenoparietal Sinus of Breschet: Does It Exist? An Anatomic Study. AJNR. 2004;25:112–120. [PubMed 摘要及解剖圖說](https://pubmed.ncbi.nlm.nih.gov/14729539/).
[^3]: Shibao S, et al. Various patterns of the middle cerebral vein and preservation of venous drainage during the anterior transpetrosal approach. J Neurosurg. 2016;124:432–439; online 2015. doi:10.3171/2015.1.JNS141854. [PubMed](https://pubmed.ncbi.nlm.nih.gov/26314997/). 圖上採正式期刊年份 2016。
[^4]: Drainage patterns of the superficial middle cerebral vein: Effects on perioperative managements of petroclival meningioma. 2015. [PubMed 摘要](https://pubmed.ncbi.nlm.nih.gov/26322240/). 摘要明列海綿竇、皮質靜脈、翼叢及橫竇路徑；本圖僅選取與本 concept 相關的三條。

## 生成與檢查紀錄

- 使用內建 imagegen；先產生顱底總覽，讀回發現後方竇標示與微型圖有誤導後，改為局部解剖圖與獨立文字路徑。
- 完整提示詞：`docs/reports/sphenoparietal-summary-20261017/prompts.md`。
- SHA256：`{sha}`。
- 檢查圖片可解碼、概念嵌圖與圖稿／資產連結；原文章除新增 callout 外保持一致。
'''
brief.write_text(body, encoding='utf-8')
callout = ('> [!info] Summary 圖・待醫師覆核\n'
           '> ![[summary-graphics/images/nr-sphenoparietal-sinus-v1.png]]\n'
           '> [[summary-graphics/images/nr-sphenoparietal-sinus-v1.png|開啟原尺寸圖片]] · [[summary-graphics/briefs/nr-sphenoparietal-sinus|圖稿與覆核紀錄]]\n'
           '> 局部解剖示意；SMCV 連接關係的文獻分歧見圖稿。\n\n')
text = original.decode('utf-8-sig')
nl = '\r\n' if '\r\n' in text else '\n'
marker = '# sphenoparietal-sinus' + nl + nl
assert text.count(marker) == 1
block = callout.replace('\n', nl)
updated = text.replace(marker, marker + block, 1)
concept.write_bytes(updated.encode('utf-8'))
assert concept.read_bytes().decode('utf-8').replace(block, '', 1) == text
with Image.open(image) as im:
    size = im.size
    im.verify()
assert manager.read(aid)['current'] == vid
for target in re.findall(r'\[\[([^\]|]+)(?:\|[^\]]*)?\]\]', callout + body):
    p = root / 'vault' / target
    assert p.exists() or p.with_suffix('.md').exists(), target
result = {'concept':str(concept),'image':image_rel,'brief':brief_rel,'asset':aid,'sha256':sha,'dimensions':size,'original_content_preserved':True,'wikilinks_resolve':True,'published':False}
(report / 'completed.json').write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps(result,ensure_ascii=False,indent=2))
