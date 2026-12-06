from pathlib import Path
import re,json,hashlib,collections
from build_briefs import BRIEFS
from build_more_briefs import MORE
from build_last_briefs import LAST
from build_extra_briefs import EXTRA
ours=BRIEFS|MORE|LAST|EXTRA
fix={'箭头':'箭頭','一侧':'一側','同侧':'同側','扩大的':'擴大的','标注':'標註','形态与':'形態與','明确':'明確','两栏':'兩欄'}
for slug in ours:
 p=Path('vault/summary-graphics/briefs')/(slug+'.md');t=p.read_text(encoding='utf-8')
 for a,b in fix.items():t=t.replace(a,b)
 p.write_text(t,encoding='utf-8')
inv=json.loads(Path('docs/reports/nr-summary-rewrite/inventory.json').read_text(encoding='utf-8'))['notes']; ev={}; eps={}
for p in Path('docs/reports/nr-summary-rewrite').glob('phase*/evidence/*.json'):
 for n in json.loads(p.read_text(encoding='utf-8'))['notes']:ev[n['slug']]=n;eps[n['slug']]=p.as_posix()
reasons={
'2-hydroxyglutarate-idh-mutant-glioma':'MRS／分類多主題；原Summary同時含IDH-wild-type無峰與偽陽性，先釐清適用條件。',
'autoimmune-encephalitis':'多抗體與多病因總論；單病已由anti-NMDAR候選呈現。',
'basilar-artery-occlusion':'現有Summary重點為取栓族群、試驗與處置；需另做影像限定稿。',
'brain-tumor-imaging':'多病理、自然史與零散題目混合；缺少同軸的常見DDx比較。',
'cerebral-infarction-fogging':'為時間演變現象，非單病或常見疾病DDx；本輪暫緩。',
'cerebrovascular-malformations':'多病種與分流分類混合；部分已有DAVF／CPA比較候選，總表暫緩。',
'chemical-shift-artifact':'影像物理／artifact，非本輪單病或常見DDx。',
'cranial-nerve-muscle-atrophy':'解剖與去神經時序總論；原不可逆絕對句需確認適用情境。',
'dural-based-masses-aids':'現有Summary以疾病名單為主，缺少同軸影像辨識點。',
'brain-metastasis-mri':'現有Summary偏protocol／劑量與偵測效能，不直接圖像化舊劑量建議。',
'cardioembolic-stroke':'心源多病因與血流路徑比較，偏離NR單病影像；原右心絕對排除需留意例外。',
'cavernous-sinus-schwannoma':'Summary僅兩個濃縮特徵，需補來源支援才能呈現完整單病影像卡。',
'covid-19-brain-mri':'特定入選條件的37例研究；不可畫成所有COVID患者的疾病總結。',
'craniosynostosis-suture-fusion':'縫合解剖／多型態分類；需獨立解剖視覺化，不列單病卡。',
'dural-av-fistula':'與dural-avf同一疾病，採dural-avf候選避免重複圖。',
'fabry-disease-pulvinar':'原Summary將pulvinar sign寫成pathognomonic；需先核實特異性與百分比。',
'iatrogenic-femoral-pseudoaneurysm':'屬介入穿刺處血管併發症，非NR神經影像核心；本輪暫緩。',
'idiopathic-intracranial-hypertension':'原Summary混列venous thrombosis與IIH，需先區分secondary原因。',
'incomplete-spinal-cord-syndrome':'多臨床定位症候群混合，非單病；需另做同軸臨床比較。',
'intracranial-lipoma':'主要為胚胎來源論述；來源措辭需覆核後再抽影像卡。',
'lacunar-infarction':'急性RSSI／慢性lacune與舊門檻混合，需獨立時序與定義比較。',
'opscc-hpv':'族群、預後與分期混合且時效性高；需先核對現行分期。',
'pediatric-lgg-genetics':'多分子亞型與風險分層；非單病影像卡。',
'pediatric-meningitis':'多病原與LP前影像指徵混合；避免壓縮成無條件處置建議。',
'pituitary-macroadenoma':'原Knosp簡化分級與復發／大小定義需先覆核。',
'radiation-induced-hypopituitarism':'多內分泌軸、劑量閾值與追蹤處置；資訊過密。',
'schwannomatosis':'舊NF2與schwannomatosis定義／命名需更新查證。',
'spontaneous-intracranial-hypotension':'原文明示治療反應推論待覆核；核心圖仍需獨立查證篩句。'
}
rows=[]
for n in inv:
 slug=n['slug'];status=ev.get(slug,{}).get('status','no-evidence');kind=n['type'];p=Path(n['path']);raw=p.read_bytes();t=raw.decode('utf-8');fm=t.split('---',2)[1];assert re.search(r'subspecialty:.*\bNR\b',fm)
 if slug in ours: decision='候選文案完成';reason='單病／同軸比較可濃縮；生成前仍需核對原始來源，生成後需逐字與醫師覆核。'
 elif kind=='anatomy-measurement-management':decision='本輪暫緩';reason='解剖、量測、分類或處置型概念，不納入本輪單一疾病／常見DDx圖。'
 elif slug in reasons:decision='本輪暫緩';reason=reasons[slug]
 elif status!='verified':decision='需先核實來源';reason={'manual-review':'既有evidence尚有manual-review事實，不能直接作成肯定圖。','research-needed':'既有evidence要求research-needed，先補核實。','no-evidence':'沒有同層級phase2逐項evidence；不是不適合，而是尚無足夠查證紀錄支持直接生成。'}.get(status,status)
 else:raise RuntimeError(slug)
 refs=re.findall(r'^\[\^([^\]]+)\]:',t,re.M)
 rows.append({'slug':slug,'type':kind,'evidence_status':status,'decision':decision,'reason':reason,'source_sha256':hashlib.sha256(raw).hexdigest(),'evidence_path':eps.get(slug),'brief':f'vault/summary-graphics/briefs/{slug}.md' if slug in ours else None})
current=[]
for p in Path('vault/concepts').glob('*.md'):
 t=p.read_text(encoding='utf-8'); fm=t.split('---',2)[1] if t.startswith('---') else ''
 if re.search(r'subspecialty:.*\bNR\b',fm):current.append(p.stem)
assert set(current)=={n['slug'] for n in inv}
counts=collections.Counter(r['decision'] for r in rows);types=collections.Counter(v[1] for v in ours.values())
report=['# NR Summary圖適用性清單','',f'盤點日期：2026-09-05。以目前frontmatter的NR為準，共{len(current)}篇，與既有inventory的216篇完全一致，無額外／缺失。','',f'本分工完成{len(ours)}份客製文案：{types["單一疾病"]}份單一疾病、{types["DDx"]}份DDx。'+ '；'.join(f'{k}：{v}' for k,v in counts.items())+'。','', '此為圖文可用性審查，不是新的醫學文獻驗證或圖片生成完成報告。既有verified僅作優先排序，covered不代表醫學正確。候選只保留可從現有原句／註腳支持的核心，刪去部分無法保留充分條件的統計、治療與絕對句。','', '使用者希望適合者完成，不設定張數上限。來源待核者不被宣告為永久不適合。下列狀態反映本次文案分工；主流程另外核實與生成的brain-abscess等，應以其新brief／圖像交付紀錄為準，不改動原manual-review狀態。','', '單病採位置、典型影像、臨床或陷阱；DDx採同一辨識軸的並排示意。部分概念只有3個充分支持的重點，保留少量文字，不為湊4句添加新醫學內容。','', '## 全體清單','', '| 概念 | 原類型 | 既有evidence | 本分工狀態 | 理由 |','|---|---|---|---|---|']
for r in rows:report.append(f'| [{r["slug"]}](../../../vault/concepts/{r["slug"]}.md) | {r["type"]} | {r["evidence_status"]} | {r["decision"]} | {r["reason"]} |')
Path('docs/reports/nr-summary-graphics/eligibility.md').write_text('\n'.join(report)+'\n',encoding='utf-8')
Path('docs/reports/nr-summary-graphics/eligibility.json').write_text(json.dumps({'date':'2026-09-05','counts':dict(counts),'brief_types':dict(types),'notes':rows},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
index=['---','tags: [NR, summary-graphics]','status: draft-for-imagegen','---','','# NR Summary圖文案索引','',f'本分工{len(ours)}篇：{types["單一疾病"]}篇單病、{types["DDx"]}篇DDx。這是可編輯文字底稿，圖片與醫師審核狀態請看各篇後續紀錄。','', '現有原筆記與來源註腳已保留，尚未宣稱所有來源本輪重新查證。','']
for slug,v in sorted(ours.items()):index.append(f'- [[summary-graphics/briefs/{slug}|{v[0]}]] · {v[1]} · [[concepts/{slug}|原筆記]]')
Path('vault/summary-graphics/NR文案索引.md').write_text('\n'.join(index)+'\n',encoding='utf-8')
print(json.dumps({'counts':dict(counts),'brief_types':dict(types)},ensure_ascii=False))
