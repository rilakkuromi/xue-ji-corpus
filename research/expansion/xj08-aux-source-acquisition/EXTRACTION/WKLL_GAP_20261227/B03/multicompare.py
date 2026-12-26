import sys
from pathlib import Path
DIR=Path(sys.argv[1]) if len(sys.argv)>1 else Path('.')
# Reuse normalization and HTML parsing from sibling script without running its scan.
exec((Path(__file__).with_name('screen_alignment.py')).read_text().split('a=get(')[0])
from pathlib import Path
import json
t=get(str(DIR/'外科理例.html'))
targets=[666,668,692,761,763,922,925,1231,1234,1429,1489,1490,797,798,799,800,804,808]
docs=[]
for p in DIR.glob('*.html'):
 if p.name in ['外科理例.html','發揮.html']:continue
 try:
  a=get(str(p));docs.extend(({**q,'work':p.stem} for q in a if q['tag'] not in ['h1','h2'] and len(q['norm'])>=15))
 except:pass
idx=collections.defaultdict(set)
for j,q in enumerate(docs):
 for g in grams(q['norm']):idx[g].add(j)
out=[]
for i in targets:
 p=t[i-1];pg=grams(p['norm']);co=collections.Counter(j for g in pg for j in idx[g]);scores=[]
 for j,c in co.most_common(30):
  q=docs[j]; r=difflib.SequenceMatcher(None,p['norm'],q['norm'],autojunk=False); match=sum(x.size for x in r.get_matching_blocks())
  scores.append((round(match/len(p['norm']),3),round(r.ratio(),3),q['work'],q['i'],q['vol'],q['head'],q['text'][:240]))
 scores.sort(reverse=True)
 out.append({'i':i,'text':p['text'],'matches':scores[:3]})
 print(i,p['text'][:75],scores[:2])
json.dump(out,open(DIR/'multicompare.json','w'),ensure_ascii=False)
