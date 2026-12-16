"""Regenerate the texts and line map from the two archived, unmodified HTML files."""
from collections import Counter
from pathlib import Path
import csv, hashlib, json
from lxml import html

BASE = Path(__file__).resolve().parent
def load(filename):
    return html.fromstring((BASE / filename).read_bytes().decode('utf-8'))

g = load('git-source.html')
w = load('original.html').xpath('//main')[0]
assert len(g) == len(w) == 515
assert Counter(x.tag for x in g)=={'header':1,'h1':4,'h2':21,'p':489}
assert [x.text_content() for x in g if x.tag == 'h1'] == ['序一','序二','卷上','卷下']
assert [x.text_content() for x in g if x.tag=='h2'] == [x.text_content() for x in w if x.tag=='h2']
assert not w.xpath('.//img|.//video|.//iframe')
records = []
diffs=[]
def record(x,y,section,chapter,n,kind):
    xx,yy=x.text_content(),y.text_content()
    assert '\n' not in xx and '\n' not in yy
    rec={'txt_line':len(records)+1,'block':n,'section':section,'chapter':chapter,'kind':kind,'git_html_line':x.sourceline,'web_html_line':y.sourceline,'identical_text':int(xx==yy)}
    records.append((rec,xx,yy))
    if xx!=yy:
        from difflib import SequenceMatcher
        diff=[{'git_codepoint_column':i+1,'web_codepoint_column':k+1,'git':xx[i:j],'web':yy[k:l]} for op,i,j,k,l in SequenceMatcher(None,xx,yy,autojunk=False).get_opcodes() if op!='equal']
        diffs.append({**rec,'difference':diff})
a,b=g[0],w[0]
record(a.xpath('h1')[0],b.xpath('h1')[0],'書目','',1,'title')
for x,y in zip(a.xpath('dl/div'),b.xpath('dl/div'),strict=True):
    record(x,y,'書目','',1,'metadata')
volume=chapter=''
for n,(x,y) in enumerate(zip(g[1:],w[1:],strict=True),2):
    assert (y.get('data-sec') or y.tag)==x.tag
    val=x.text_content()
    if x.tag=='h1': volume=val; chapter=''
    if x.tag=='h2': chapter=val
    if x.tag!='p': k=x.tag
    elif volume.startswith('序'): k='preface'
    elif val.lstrip().startswith(('疏曰','辨曰','按曰')): k='explicit_commentary_marker'
    else: k='body_unclassified'
    record(x,y,volume,chapter,n,k)
for col,name in [(1,'xabs-source.txt'),(2,'xabs-web.txt')]:
    (BASE/name).write_bytes(('\n'.join(x[col] for x in records)+'\n').encode('utf-8'))
with (BASE/'line-map.tsv').open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,records[0][0].keys(),delimiter='\t',lineterminator='\n')
    writer.writeheader()
    writer.writerows(x[0] for x in records)
assert [(x['git_html_line'],x['web_html_line']) for x in diffs]==[(342,396),(417,471)]
quality={'html_blocks':len(g),'txt_lines':len(records),'section_counts':dict(Counter((x[0]['section'] for x in records))), 'chapter_counts':dict(Counter(x[0]['section'] for x in records if x[0]['kind']=='h2')), 'commentary_marker_counts':dict(Counter(x[0]['section'] for x in records if x[0]['kind']=='explicit_commentary_marker')), 'all_blocks_mapped':True,'differences':diffs}
(BASE/'verify.json').write_text(json.dumps(quality,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
