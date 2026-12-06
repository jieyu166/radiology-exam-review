from pathlib import Path
import hashlib,json,re
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).parent

def main():
    baseline=[]
    for p in sorted((ROOT/'vault/concepts').glob('*.md')):
        if re.search(r'^subspecialty:.*\bMSK\b',p.read_text(encoding='utf-8-sig'),re.M):
            baseline.append({'slug':p.stem,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
    assert len(baseline)==176
    for name,data in [('baseline.json',baseline)]+[(f'assignment-{i+1}.json',baseline[i*44:(i+1)*44]) for i in range(4)]:
        p=OUT/name
        assert not p.exists(),name
        p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    previous={p.relative_to(ROOT).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in (ROOT/'vault/summary-graphics').rglob('*') if p.is_file()}
    for p in (ROOT/'vault').glob('醫師覆核-*.md'):previous[p.relative_to(ROOT).as_posix()]=hashlib.sha256(p.read_bytes()).hexdigest()
    (OUT/'preexisting-review-baseline.json').write_text(json.dumps(previous,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'MSK':len(baseline),'previous_files_protected':len(previous)}))
if __name__=='__main__':main()
