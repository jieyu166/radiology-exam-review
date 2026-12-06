from pathlib import Path
import re,json,hashlib
root=Path(__file__).resolve().parents[3]
slugs="aicardi-syndrome als-imaging anti-nmda-encephalitis arterial-dissection-mri atypical-teratoid-rhabdoid-tumor angioinvasive-aspergillosis carotid-cavernous-fistula cerebral-microbleeds cerebral-proliferative-angiopathy corpus-callosum-dysgenesis dural-avf ev71-cns-complications facial-fracture-complications facial-nerve-schwannoma gbm-vs-pcnsl glutaric-aciduria-type1 hemimegalencephaly fahr-disease".split()
rows=[];errors=[]
for slug in slugs:
 p=root/"vault/summary-graphics/briefs"/(slug+".md")
 t=p.read_text(encoding="utf-8-sig")
 imgs=re.findall(r"!\[\[([^\]]+\.png)\]\]",t)
 if len(imgs)!=1: errors.append(slug+": image count "+str(len(imgs)))
 for link in re.findall(r"\[\[([^\]]+)\]\]",t):
  target=link.split("|")[0].split("#")[0]
  q=root/"vault"/target
  exists=q.is_file() or q.with_suffix(".md").is_file()
  if not exists and "/" not in target: exists=any((root/"vault").rglob(target+".md"))
  if not exists: errors.append(slug+": missing "+target)
 source=root/"vault/concepts"/(slug+".md")
 expected=re.search(r'source_sha256: "([^"]+)"',t).group(1)
 actual=hashlib.sha256(source.read_bytes()).hexdigest()
 if actual!=expected: errors.append(slug+": source changed")
 if imgs:
  image=root/"vault"/imgs[0]
  rows.append({"slug":slug,"selected_image":str(image.relative_to(root)).replace("\\","/"),"sha256":hashlib.sha256(image.read_bytes()).hexdigest(),"source_sha256":actual,"visual_qa":"AI readback completed 2026-09-06; physician review pending"})
 t=t.replace("status: source-checked-for-imagegen","status: image-generated-needs-physician-review")
 p.write_text(t,encoding="utf-8")
data={"date":"2026-09-06","count":len(rows),"errors":errors,"images":rows,"rejected_images":["vault/summary-graphics/images/fahr-disease-v1.png","vault/summary-graphics/images/fahr-disease-v2.png"],"notes":["AI visual readback does not replace physician review.","Concept sources were not modified.","Microbleeds uses schematic distribution across levels, not one MRI slice.","Corpus callosum lipoma panel is an associated lesion schematic, not a complete agenesis MRI depiction."]}
(root/"docs/reports/nr-summary-graphics/front-half-image-manifest.json").write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print(json.dumps({"count":len(rows),"errors":errors},ensure_ascii=False))
raise SystemExit(bool(errors))
