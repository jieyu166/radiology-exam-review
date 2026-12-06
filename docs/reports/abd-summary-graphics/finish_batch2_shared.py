from pathlib import Path
import json,re,hashlib
r=Path('docs/reports/abd-summary-graphics'); b=Path('vault/summary-graphics/briefs')
done=json.loads((r/'batch-2-completed.json').read_text(encoding='utf-8'))
pairs={
'endometriosis-malignant-transformation':('endometrioma','只共用 endometrioma 的 MRI 指紋、強化壁結節警訊及孕期蛻膜化陷阱；不涵蓋原概念組織型比例、腫瘤標記或完整惡變評估。'),
'hepatoblastoma-imaging':('hepatic-neoplasm-pediatric','共用幼兒、AFP 與異質性實質腫塊（鈣化／壞死／出血）重點及小兒 HCC 比較；不涵蓋 PRETEXT、治療或原概念精確比例。'),
'hernia-incarceration-risk':('groin-hernia','共用三類腹股溝疝的定位與相對嵌頓／絞扼風險；不涵蓋 lateral crescent sign 或治療決策。')}
for slug,(other,scope) in pairs.items():
 p=b/f'abd-{slug}.md'; t=p.read_text(encoding='utf-8'); origin=(b/f'abd-{other}.md').read_text(encoding='utf-8')
 fm=t.split('---',2)[1]; fm=re.sub(r'status:.*','status: image-shared-needs-physician-review',fm)
 qs=t[t.index('## 相關考題'):]
 content=origin[origin.index('## 圖中文字'):]
 content=content.split('## 相關考題')[0].split('## 關聯題目')[0]
 im=re.search(r'!\[\[(summary-graphics/images/[^]]+)\]\]',origin).group(1)
 new='---'+fm+'---\n\n# '+slug+'：共用 Summary 圖\n\n來源：[[concepts/'+slug+']]\n\n> [!warning] 醫師覆核前草稿\n> '+scope+'\n\n文案與完整製圖紀錄：[[summary-graphics/briefs/abd-'+other+']]。\n\n'+content+'\n'+qs+'\n## Summary 圖\n\n![['+im+']]\n'
 p.write_text(new,encoding='utf-8')
 ip=Path('vault')/im
 done[slug]=dict(slug=slug,status='shared',reason=scope,brief=p.as_posix(),image=ip.as_posix(),image_sha256=hashlib.sha256(ip.read_bytes()).hexdigest(),qa='已讀回共用圖與限定範圍；保留原概念及本概念題目連結')
for x in done.values():
 for k in ['qa','reason']:
  if k in x: x[k]=x[k].translate(str.maketrans({'环':'環','气':'氣','点':'點','独':'獨','缩':'縮'}))
(r/'batch-2-completed.json').write_text(json.dumps(done,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
holds=json.loads((r/'batch-2-hold-reasons.json').read_text(encoding='utf-8'))
holds.update({'endometriosis-extragenital-sites':'原概念同時涵蓋全身與 GI 分布、深部骨盆病灶、腹壁及胸腔表現；需多部位專用構圖且全身／GI 分母不可混用，本輪保留完整概念，不压縮成單圖。','hypervascular-liver-tumor-mr':'原概念為多實體、多對比劑與多時相的 MRI 鑑別演算法，含舊 Gd-BOPTA 時序與 washout 絕對化速記；單張會省略慢性肝病適用條件及例外。已有血管瘤、FNH、HCA、肝轉移個別圖，本文保留為完整文字覆核。'})
holds={k:v.replace('压縮','壓縮').replace('压缩','壓縮').replace('壓缩','壓縮') for k,v in holds.items()}
(r/'batch-2-hold-reasons.json').write_text(json.dumps(holds,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
for slug,reason in holds.items():
 p=b/f'abd-{slug}.md'; t=p.read_text(encoding='utf-8'); t=re.sub(r'status:.*','status: hold',t,count=1)
 t=re.sub(r'> 已讀原概念；來源精簡、生成及 QA 待續', '> '+reason,t)
 if reason not in t: t+='\n## 暫緩原因\n\n'+reason+'\n'
 p.write_text(t,encoding='utf-8')
print('shared',len(pairs),'hold',len(holds))
