from pathlib import Path
import re,json,hashlib
root=Path.cwd(); reports=root/"docs/reports/nr-summary-graphics"
slugs="intraventricular-tumors perimesencephalic-sah rhombencephalosynapsis spinal-avm sturge-weber-syndrome subacute-combined-degeneration superficial-siderosis temporal-bone-inflammatory tuberous-sclerosis takayasu-arteritis vertebrobasilar-dolichoectasia".split()
prior=[r for n in ["front-half-image-manifest.json","finish3-manifest.json"] for r in json.loads((reports/n).read_text(encoding="utf-8"))["images"]]
errors=[]; rows=[]; links=0
for s in [r["slug"] for r in prior]+slugs:
 p=root/"vault/summary-graphics/briefs"/(s+".md");t=p.read_text(encoding="utf-8")
 if not re.search(r"^publish: false$",t,re.M): errors.append(s+" publish")
 if "status: image-generated-needs-physician-review" not in t: errors.append(s+" status")
 embeds=re.findall(r"!\[\[([^\]]+)\]\]",t)
 if len(embeds)!=1: errors.append(s+" embed count")
 for link in re.findall(r"\[\[([^\]]+)\]\]",t):
  q=root/"vault"/link.split("|")[0].split("#")[0];links+=1
  if not(q.is_file() or q.with_suffix(".md").is_file()): errors.append(str(q))
 src=root/"vault/concepts"/(s+".md");actual=hashlib.sha256(src.read_bytes()).hexdigest()
 if actual!=re.search(r'source_sha256: "([^"]+)"',t).group(1): errors.append(s+" original changed")
 if s in slugs:
  img=root/"vault"/embeds[0]
  rows.append({"slug":s,"selected_image":img.relative_to(root).as_posix(),"sha256":hashlib.sha256(img.read_bytes()).hexdigest(),"source_sha256":actual,"visual_qa":"AI source and visual readback completed; physician pending"})
reject=[f"vault/summary-graphics/images/{s}-v{v}.png" for s,v in [("spinal-avm",1),("temporal-bone-inflammatory",1),("tuberous-sclerosis",1),("tuberous-sclerosis",2)]]
data={"date":"2026-09-06","count":11,"all_assigned_briefs_checked":32,"wikilinks_checked":links,"errors":errors,"images":rows,"rejected_images":reject}
(reports/"finish11-manifest.json").write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print(json.dumps({k:data[k] for k in ["count","all_assigned_briefs_checked","wikilinks_checked","errors"]}))
raise SystemExit(bool(errors))
