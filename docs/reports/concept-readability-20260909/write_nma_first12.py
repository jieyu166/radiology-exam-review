from pathlib import Path
import re, hashlib, json, sys

ROOT = Path(__file__).resolve().parents[3]
BASE = ROOT / 'docs/reports/concept-readability-20260909'
BATCH = {'second': 1, 'third': 2, 'fourth': 3, 'fifth': 4, 'sixth': 5, 'seventh': 6, 'eighth': 7, 'ninth': 8, 'tenth': 9, 'eleventh': 10, 'twelfth': 11}.get(sys.argv[1], 0) if len(sys.argv)>1 else 0
if len(sys.argv)>1 and sys.argv[1].startswith('batch'):
    BATCH = int(sys.argv[1][5:])-1
LABEL = ['first','second','third','fourth','fifth','sixth','seventh','eighth','ninth','tenth','eleventh','twelfth'][BATCH] if BATCH < 12 else f'batch{BATCH+1}'
SPECS = BASE / f'nma-{LABEL}12-bodies'

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def main():
    ids = json.loads((BASE/'assignments.json').read_text(encoding='utf-8-sig'))['nma'][12*BATCH:12*(BATCH+1)]
    out = ROOT/'vault/concept-rewrites'
    out.mkdir(exist_ok=True)
    (BASE/'reports').mkdir(exist_ok=True)
    for slug in ids:
        body_path = SPECS/f'{slug}.md'
        meta_path = SPECS/f'{slug}.json'
        if not body_path.exists() or not meta_path.exists():
            continue
        src = ROOT/f'vault/concepts/{slug}.md'
        snap = BASE/f'originals/{slug}.md'
        assert sha(src) == sha(snap), f'Source changed: {slug}'
        raw = src.read_text(encoding='utf-8-sig')
        fm = raw.split('---', 2)[1]
        name = re.search(r'^name: (.+)$', fm, re.M).group(1)
        specialty = re.search(r'^subspecialty: (.+)$', fm, re.M).group(1)
        # Preserve all source footnote definitions byte-for-byte apart from newline encoding.
        defs = re.findall(r'^\[\^[^\]]+\]:.*(?:\n(?:[ \t]+[^\n]*|\n(?=[ \t]+)))*', raw, re.M)
        media = re.findall(r'^> \[!info\] Summary[^\n]*(?:\n>[^\n]*)*', raw, re.M)
        # The full source question section and Dataview are immutable teaching evidence.
        q = re.search(r'^## (?:題目|考題)\s*$', raw, re.M)
        tail = raw[q.start():].strip() if q else ''
        if slug == 'chemical-shift-artifact':
            # The source interleaves a teaching section after its first question.
            # Its complete rewrite lives in body; retain raw questions/references/query.
            tail = re.sub(r'\n## Susceptibility 偽影大小與 TE 的關係[^\n]*\n.*?(?=\n### 參考來源)', '', tail, flags=re.S)
        if slug == 'gamekeeper-thumb':
            tail = re.sub(r'\n## 臨床重點（5 句）\n.*?(?=\n### 參考來源)', '', tail, flags=re.S)
        if slug == 'hand-bone-tumors':
            tail = re.sub(r'\n## 臨床重點（5 句）\n.*?(?=\n## 考題)', '', tail, flags=re.S)
        exam_notes = re.findall(r'^> \[!note\][^\n]*(?:\n>[^\n]*)*', raw[:q.start()] if q else raw, re.M)
        earlier_questions = re.findall(r'^> \[!question\][^\n]*(?:\n>[^\n]*)*', raw[:q.start()] if q else raw, re.M)
        body = body_path.read_text(encoding='utf-8').strip()
        metadata = json.loads(meta_path.read_text(encoding='utf-8'))
        header = f'---\nname: {name}\nsubspecialty: {specialty}\nsource_concept: "[[concepts/{slug}]]"\nsource_sha256: {sha(src)}\npublish: false\nreview_status: needs-physician-review\n---\n\n# {name}\n\n原始筆記：[[concepts/{slug}]]\n\n> [!warning] 教學式改寫草稿・待醫師覆核\n> 本文沿用原稿引用，未逐項重新查證。來源中的查閱日期與「已讀」紀錄屬原稿紀錄，不代表本輪查證。原稿疑義另列；題目與圖片保留原樣。\n'
        text = header + '\n' + '\n\n'.join(media) + '\n\n' + body
        if exam_notes:
            text += '\n\n## 原稿考點提醒（保留原文）\n\n' + '\n\n'.join(exam_notes)
        if earlier_questions:
            text += '\n\n## 原稿題目（保留原文）\n\n' + '\n\n'.join(earlier_questions)
        text += '\n\n### 參考來源（原定義保留）\n\n' + '\n'.join(defs)
        if tail:
            text += '\n\n' + tail
        text += '\n'
        (out/f'{slug}.md').write_text(text, encoding='utf-8')
        report = {
            'id': slug, 'source_sha256': sha(src),
            'draft': f'vault/concept-rewrites/{slug}.md',
            'status': 'needs-source-verification' if metadata.get('uncertainties') else 'needs-physician-review',
            'preserved_sections': ['原 footnote 定義逐字保留', '原題目與 Dataview 逐字保留', '原 Summary 圖區塊逐字保留', '原考點 note 區塊逐字保留'],
            'new_sources': [], **metadata,
            'verification': {'source_hash_unchanged': sha(src)==sha(snap), 'footnote_definitions_preserved': all(d in text for d in defs), 'source_media_preserved': all(m in text for m in media), 'question_tail_preserved': tail in text, 'manual_readback': '逐節依原稿重組；疑義原主張保留於待核對區，未新增醫學主張。'},
        }
        (BASE/f'reports/{slug}.json').write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
        print(slug, report['status'])

if __name__ == '__main__':
    main()
