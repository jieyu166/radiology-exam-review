"""Read-only link/source integrity audit for this delivery."""
from pathlib import Path
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[3]
VAULT = ROOT / 'vault'


def main():
    files = list((VAULT / 'summary-graphics').rglob('*.md')) + [VAULT / '醫師覆核總表-2026-09-05.md']
    names = {p.stem for p in VAULT.rglob('*.md')}
    errors = []
    links = 0
    source_hashes = 0
    inventory_hashes = 0
    inventory = json.loads((Path(__file__).parent / 'eligibility.json').read_text(encoding='utf-8'))
    for item in inventory['notes']:
        original = VAULT / 'concepts' / (item['slug'] + '.md')
        inventory_hashes += 1
        if not original.is_file() or hashlib.sha256(original.read_bytes()).hexdigest() != item['source_sha256']:
            errors.append({'inventory_source_changed_or_missing': item['slug']})
    for p in files:
        text = p.read_text(encoding='utf-8-sig')
        for raw in re.findall(r'\[\[([^\]]+)\]\]', text):
            target = raw.split('|')[0].split('#')[0].strip()
            if not target:
                continue
            links += 1
            resolved = VAULT / target
            if not resolved.is_file() and not (VAULT / (target + '.md')).is_file() and target not in names:
                errors.append({'file': str(p.relative_to(VAULT)), 'missing_link': target})
        if p.parent.name != 'briefs':
            continue
        fm = text.split('---', 2)[1] if text.startswith('---') else ''
        slug = re.search(r'^source_concept:\s*"?([^"\n\r]+)', fm, re.M)
        digest = re.search(r'^source_sha256:\s*"?([a-f0-9]{64})', fm, re.M)
        if slug and digest:
            original = VAULT / 'concepts' / (slug.group(1).strip() + '.md')
            if original.is_file():
                source_hashes += 1
                if hashlib.sha256(original.read_bytes()).hexdigest() != digest.group(1):
                    errors.append({'file': p.name, 'source_hash_changed': str(original.relative_to(VAULT))})
        used = set(re.findall(r'\[\^([^\]]+)\](?!:)', text))
        defined = set(re.findall(r'^\[\^([^\]]+)\]:', text, re.M))
        if used - defined:
            errors.append({'file': p.name, 'undefined_footnotes': sorted(used - defined)})
    result = {'date': '2026-09-06', 'markdown_files': len(files), 'wikilinks_checked': links, 'source_hashes_checked': source_hashes, 'inventory_hashes_checked': inventory_hashes, 'errors': errors, 'medical_or_visual_accuracy_tested': False}
    (Path(__file__).parent / 'deliverable-verification.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(result, ensure_ascii=False))
    if errors:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
