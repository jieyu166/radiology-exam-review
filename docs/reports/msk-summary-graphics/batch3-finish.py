"""Finalize only MSK batch3 disposition and read-only validation."""
import json,re,hashlib
from pathlib import Path
from collections import Counter
R=Path(__file__).resolve().parents[3]; D=Path(__file__).parent
A=json.loads((D/'assignment-3.json').read_text(encoding='utf-8-sig'))
H={
'metabolic-bone-disease-imaging':'跨骨量、礦化、內分泌與腎性病變，包含多組非典型選項；須拆成 rickets、hyperparathyroidism 等獨立子題後才能保留必要判讀條件，整篇不壓成單張。',
'msk-mri-fat-suppression-magic-angle':'物理與序列技術綜合題，非單一疾病；原稿同反相位訊號抵消與脂肪抑制說法前後不一致，須先完成物理文案覆核再畫。',
'musculoskeletal-ultrasound-intervention':'多入路注射、抽吸與針尖監測的介入技術；需要指定關節、入路與實際超音波標準圖，不能以簡化疾病卡取代。',
'osteochondroses':'包含多部位、多年齡與不同病因的 eponym 清單，不能統一成所有皆 AVN 的一張病理圖；宜分 Panner、Freiberg、Kohler 等單病種。',
'pediatric-ankle-ossification-mri':'正常骨化中心與紅黃骨髓訊號隨年齡、部位而變，需真實年齡對照 MRI 才能呈現 preossification 與 starry-sky 變異，簡化圖易被當病理診斷規則。',
'pediatric-bone-graft-posttreatment':'術後材料、重建方式與追蹤時間主導透亮帶解讀；單張不能把所有邊緣透亮都當復發，需指定材料與序列追蹤圖。',
'pediatric-cervical-spine-trauma-imaging':'跨年齡創傷與正常變異，含 Swischuk 量測、SCIWORA 與 synchondrosis；須可靠解剖定位及臨床清除流程，單張對照易造成錯誤排除。',
'pediatric-hindfoot-alignment':'後足三維對位與 AP/側位量測綜合，須依負重、骨化成熟度、前後足分段呈現；文字 varus/valgus 不足支持整篇解剖圖。',
'pediatric-soft-tissue-tumors':'跨良惡性、血管病變與多種肉瘤之年齡譜；原稿年輕族群與 Kaposi 互斥用語需重新覆核，不能用年齡卡片排除惡性。',
'pediatric-sports-injury-imaging':'全身發育骨骼與多模態檢查原則，非單一疾病；已另製上肢常見過度使用圖供限定範圍參考，不宣称整篇覆蓋。',
'pelvic-fracture-hemorrhage-management':'血流動力狀態、復甦反應、腹部合併傷及在地資源決定 CT/packing/栓塞先後；原稿固定先 CT 的流程需醫師重新覆核，暫不產可能誤導急救的摘要圖。'
}
Q=[]
for p in (R/'vault/questions').rglob('*.md'):
 t=p.read_text(encoding='utf-8'); m=re.search(r'(?s)^---\s*\n(.*?)\n---',t)
 if m:Q.append((p,m.group(1)))
def links(s):
 return '\n'.join('- [['+p.relative_to(R/'vault').with_suffix('').as_posix()+']]' for p,t in Q if re.search(r'(?<![a-z0-9-])'+re.escape(s)+r'(?![a-z0-9-])',t)) or '未找到 frontmatter 明確連到此概念的題目；不猜測題號。'
M=json.loads((D/'batch-3-manifest.json').read_text(encoding='utf-8')); M={i['slug']:i for i in M}
for x in A:
 s=x['slug']; assert hashlib.sha256((R/'vault/concepts'/f'{s}.md').read_bytes()).hexdigest()==x['sha256']
 if s in H:
  p=R/'vault/summary-graphics/briefs'/f'msk-{s}.md'
  text=f'---\nsubspecialty: [MSK]\nsource_concept: "{s}"\nsource_sha256: "{x["sha256"]}"\npublish: false\nstatus: hold\n---\n\n# {s}｜圖稿延後\n\n來源：[[concepts/{s}]]\n\n> [!warning] 待醫師覆核\n> {H[s]}\n\n## 本輪範圍與來源存取\n\n已讀原概念之 Summary、影像判讀與參考來源。此項為範圍與風險判斷，未新增醫療結論、未聲稱完成原概念所有來源的全文查證。[^scope]\n\n[^scope]: 本機 [[concepts/{s}]]（2026-09-08 實讀；原始 SHA-256 如 frontmatter）。\n\n## 醫師覆核重點\n\n{H[s]}\n\n## 題目覆核\n\n{links(s)}\n'
  if s=='pediatric-sports-injury-imaging':text+='\n限定補充：[[summary-graphics/briefs/msk-pediatric-athlete-upper-extremity-injury]]\n'
  p.write_text(text,encoding='utf-8');M[s]={'slug':s,'status':'hold','reason':H[s],'brief':p.relative_to(R).as_posix(),'image':None}
s='peripheral-nerve-sheath-tumor-mri-signs';x=next(i for i in A if i['slug']==s)
old=R/'vault/summary-graphics/briefs'/f'abd-{s}.md'; p=R/'vault/summary-graphics/briefs'/f'msk-{s}.md'
t=old.read_text(encoding='utf-8').replace('subspecialty: [ABD]','subspecialty: [MSK]').replace('status: image-generated-needs-physician-review','status: shared-needs-physician-review')
t+='\n## MSK 本輪再讀回\n\n2026-09-08 已再次實際檢視既有圖，神經連續、T2 target 與 fascicular 形態可辨，直接引用原 PNG 未修改。再讀 PMC4693395 搜尋索引正文之 target、fascicular、split-fat；split-fat 更精確是病灶兩端保留脂肪，圖中環繞脂肪僅示意，並非需完整一圈，亦非神經來源或良性的專屬徵象。\n\n## 醫師覆核重點\n\n確認 split-fat 兩端／肌間脂肪的真正影像定義；不能由本圖判定良惡性。\n'
t=re.sub(r'(?s)## 題目覆核\n.*?\n## 選用圖稿','## 題目覆核\n\n'+links(s)+'\n\n## 選用圖稿',t)
p.write_text(t,encoding='utf-8');im=R/'vault/summary-graphics/images'/f'abd-{s}-v1.png';M[s]={'slug':s,'status':'shared','reason':'同一 concept，直接重用既有 ABD 圖並再讀回；split-fat 圖為示意，精確定義見 brief。','brief':p.relative_to(R).as_posix(),'image':im.relative_to(R).as_posix(),'sha256':hashlib.sha256(im.read_bytes()).hexdigest()}
for f in ['batch3-agent2-submanifest.json','batch3-root-submanifest.json']:
 for x in json.loads((D/f).read_text(encoding='utf-8-sig')):M[x['slug']]=x
M=[M[x['slug']] for x in A if x['slug'] in M]
for x in M:
 p=R/x['brief'];t=p.read_text(encoding='utf-8')
 # Normalize accidental isolated simplified characters only in own new batch briefs.
 t=t.replace('讀图','讀圖').replace('静息','靜息').replace('此图仅','此圖僅').replace('分离','分離').replace('宣称','宣稱').replace('压迫','壓迫')
 if '## 醫師覆核重點' not in t:t+='\n## 醫師覆核重點\n\n- 對照原概念、來源存取層級與刪減說明，確認精簡內容是否足以支援連結考題。\n- 圖形只作概念示意；單一徵象、位置或訊號不能取代完整影像與臨床判讀。\n- AI 圖文 QA 尚未等同醫師核准。\n'
 p.write_text(t,encoding='utf-8')
 x['reason']=x['reason'].replace('讀图','讀圖').replace('静息','靜息').replace('宣称','宣稱')
(D/'batch-3-manifest.json').write_text(json.dumps(M,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
errors=[];nlinks=0
for x in M:
 t=(R/x['brief']).read_text(encoding='utf-8')
 for key in ['subspecialty: [MSK]','publish: false','source_sha256:','source_concept:']:
  if key not in t:errors.append([x['slug'],'missing',key])
 for link in re.findall(r'!?\[\[([^\]]+)\]\]',t):
  nlinks+=1;target=link.split('|')[0].split('#')[0];p=R/'vault'/target
  if not p.is_file() and not p.with_suffix('.md').is_file():errors.append([x['slug'],'link',target])
 if x['image'] and not (R/x['image']).is_file():errors.append([x['slug'],'image'])
if len(M)!=len(A):errors.append(['manifest_count',len(M),len(A)])
v={'count':len(M),'counts':dict(Counter(x['status'] for x in M)),'wikilinks':nlinks,'original_sha256_unchanged':True,'errors':errors}
(D/'batch3-validation.json').write_text(json.dumps(v,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(v,ensure_ascii=False))
assert not errors
