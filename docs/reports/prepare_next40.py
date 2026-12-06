from pathlib import Path
import json,re,hashlib
ids=json.loads(r'''["appendix-anatomy","enteric-nervous-system-plexuses","hepatic-lymphatic-drainage","hepatic-hilum-anatomy","male-urethra-anatomy","meninges-anatomy","lenticulostriate-arteries","guillain-mollaret-triangle","artery-of-adamkiewicz","pterygopalatine-fossa","superior-orbital-fissure","retropharyngeal-space","masticator-space","coracoid-process","rotator-cuff-interval","talus-anatomy","synovial-bursa-communication","subtle-fracture-radiographic-signs","bone-age-assessment","carpal-instability","dbt-artifact","mammography-artifact","breast-normal-anatomy","breast-cancer-molecular-subtypes","breast-cancer-genetics","breast-premalignant-lesions","vacuum-assisted-breast-biopsy","radiology-diagnostic-error-types","hrct-lung-technique","lung-disease-distribution","pulmonary-nodule-classification","chest-radiographic-signs","pe-cta-pitfalls","cardiac-ct-contrast-injection","contrast-enhanced-mra","xenon-ct-perfusion","mri-vessel-wall-imaging","cranial-nerve-muscle-atrophy","spinal-metastasis-pathways","renal-donor-vascular-evaluation"]''')
rows=[]
for cid in ids:
 p=Path('vault/concepts')/(cid+'.md'); t=p.read_text(encoding='utf-8-sig')
 rows.append({'id':cid,'source':p.as_posix(),'source_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'references':[l for l in t.splitlines() if l.startswith('[^')]})
 s=t.find('## Summary')
 if s<0:s=t.find('## ')
 end=t.find('\n## ',s+5)
 print('\n### '+cid+'\n'+t[s:end if end>s else s+2200][:2200])
out=Path('docs/reports/summary-graphics-20260924-batch40');out.mkdir(exist_ok=True)
(out/'sources.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf-8')

