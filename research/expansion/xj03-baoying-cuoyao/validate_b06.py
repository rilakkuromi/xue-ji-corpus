"""Check B06 evidence structure against frozen sources. No clinical or historical validation."""
import json,re
from pathlib import Path
p=Path(__file__).resolve().parent
def load(name): return json.loads((p/name).read_text())
m=load('cadal_visual_manifest_b06.json')
x=load('volume054_wyg_scan_crosswalk_b06.json')
n=load('volume058_063_priority_cases_b06.json')
registry=load('scan_sources_batch02.json')['items']
reg={r['id']:r for r in registry}
assert len(m['pages'])==22
pages={(r['witness'],r['physical_page']):r for r in m['pages']}
assert len(pages)==22
for row in pages.values():
    assert re.fullmatch('[0-9a-f]{64}',row['render_sha256'])
    assert row['source_sha256']==reg[row['witness']]['actual_receipt']['sha256']
assert len(x['case_rows'])==14
assert len({r['candidate_id'] for r in x['case_rows']})==14
assert len(x['diagram_rows'])==13
for r in x['case_rows']:
    for span in r['physical_spans']:
        assert ('CADAL06040582',span['page']) in pages
for r in x['diagram_rows']:
    assert ('CADAL06040582',r['page']) in pages
    assert set(r['related_candidates'])<={v['candidate_id'] for v in x['case_rows']}
assert len(n['rows'])==6
for r in n['rows']:
    a,b=r['source_lines']
    source=(p/r['source_path']).read_text().splitlines()
    assert '\n'.join(source[a-1:b])==r['source_line_excerpt']
    assert r['original_text']==''.join(l.removesuffix('¶').strip() for l in source[a-1:b] if not l.startswith('<pb:'))
    assert r['expert_status']=='not_started' and r['author_attribution']=='unconfirmed'
    for page in r['physical_pages']:
        assert (r['source_witness'],page) in pages
print('PASS: 22 page bindings, 14 case crosswalks, 13 diagram labels, 6 exact source spans. Not expert validation.')
