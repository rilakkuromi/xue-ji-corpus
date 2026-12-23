"""Reproduce B47 targeted CORE boundary audit from fixed corpus and acquired HTML.
Usage: python audit.py CORE.md wkfh.html CASE_BOUNDARY_PATCH.jsonl SHARED_GROUPS.jsonl
This narrow audit tests exact slices and markers, not clinical correctness.
"""
import re, sys, json, unicodedata, html
from pathlib import Path
core=Path(sys.argv[1]).read_text(encoding='utf-8')
raw=Path(sys.argv[2]).read_text(encoding='utf-8')
p=[json.loads(l) for l in Path(sys.argv[3]).read_text().splitlines() if l]
g=[json.loads(l) for l in Path(sys.argv[4]).read_text().splitlines() if l]
records={}
for m in re.finditer(r'^### (XJ-[^\s]+)[ \t]*\n\n```yaml\n([\s\S]*?)\n```\n\n([\s\S]*?)(?=\n### |\n## |\n# |\Z)',core,re.M):
    if m[2].startswith('case_id:'):
        assert m[1] not in records
        records[m[1]]=(m[2],m[3].strip())
assert len(records)==1532
def norm(t):
    return ''.join(c for c in t if not c.isspace() and not unicodedata.category(c).startswith(('P','S')))
def field(y,k):
    m=re.search(r'^'+k+r': "(.*)"$',y,re.M)
    return m[1] if m else ''
nq=0; missing=[]
for id,(y,b) in records.items():
    for key in ['person_quote','symptoms_quote','mechanism_quote','treatment_quote','formula_quote','outcome_quote']:
        q=norm(field(y,key))
        if len(q)>=3:
            nq+=1
            if q not in norm(b): missing.append([id,key])
tails=[id for id,(y,b) in records.items() if re.search(r'　[^\s]$',b)]
assert len(tails)==9
pars={}
for m in re.finditer(r'<div data-sec="p">(.*?)</div>',raw,re.S):
    pars[raw.count('\n',0,m.start())+1]=html.unescape(re.sub(r'<[^>]+>','',m[1])).strip()
for x in p:
    par=pars[x['electronic_html_line']]
    assert records[x['case_id']][1]==x['old_body']
    assert par[slice(*x['old_offsets'])]==x['old_body']
    assert par[slice(*x['new_offsets'])]==x['new_body']
    for sep in x['separators']: assert par[sep['position']]==sep['character']=='　'
for x in g:
    assert pars[x['source_html_line']][slice(*x['shared_terminal_offset'])]==x['shared_source_quote']
    assert all(id in records for id in x['case_ids'])
print(json.dumps(dict(case_count=len(records),qualifying_quotes=nq,unmatched_quotes=missing,wrong_boundary_tails=tails,verified_patches=len(p),verified_shared_source_quotes=len(g)),ensure_ascii=False,indent=2))
