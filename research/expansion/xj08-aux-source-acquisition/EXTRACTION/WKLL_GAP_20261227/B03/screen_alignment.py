from lxml import html
import re,collections,difflib,json,sys
from pathlib import Path
DIR=Path(sys.argv[1]) if len(sys.argv)>1 else Path('.')
# Inputs: public Jicheng html for 外科理例 and 立齋外科發揮; save as 外科理例.html and 發揮.html.
# Diagnostic screening only; no clinical or attribution conclusion.
def get(p):
 t=html.parse(p).xpath('//main/*'); vol=''; head=''; a=[]
 for n,e in enumerate(t,1):
  s=e.text_content().strip()
  if e.tag=='h1':vol=s
  if e.tag=='h2':head=s
  a.append(dict(i=n,vol=vol,head=head,text=s,norm=norm(s),tag=e.tag))
 return a
def norm(s):
 return re.sub(r'[^\u3400-\u9fff]','',s).translate(str.maketrans('裏裡脉症证愈瘳疮痈疽疹脓肿术药归黄芪渴饮汤剂发热疔疗针','里里脈證證愈瘥瘡癰疽疹膿腫朮藥歸黃耆渴飲湯劑發熱疔療針'))
def grams(s,k=3):return set(s[i:i+k] for i in range(len(s)-k+1))
a=get(str(DIR/'外科理例.html')); b=get(str(DIR/'發揮.html'))
idx=collections.defaultdict(set)
for q in b:
 if len(q['norm'])>=12 and q['tag'] not in ['h1','h2']:
  for g in grams(q['norm']):idx[g].add(q['i'])
rows=[]
for p in a:
 if p['tag'] in ['h1','h2'] or len(p['norm'])<12 or p['i']>1660:continue
 # patient starts including common 一人, locals, personal narrative
 if not re.match(r'(?:一[人男婦女老小弱儒僧童士富貧膏孕少]|有[人男婦女老小弱儒僧童士富貧]|予治|余治|又治|一[^，。；]{0,7}患)',p['text']):continue
 pg=grams(p['norm']);co=collections.Counter(i for g in pg for i in idx[g]); scores=[]
 for j,c in co.most_common(12):
  q=b[j-1]; t=q['norm']; r=difflib.SequenceMatcher(None,p['norm'],t,autojunk=False); match=sum(x.size for x in r.get_matching_blocks())
  # source paragraph can include extended commentary; coverage of query
  sc=match/len(p['norm'])
  scores.append((round(sc,3),round(r.ratio(),3),j,q['vol'],q['head'],q['text'][:90]))
 scores.sort(reverse=True)
 rows.append({**p,'matches':scores[:3]})
json.dump(rows,open(DIR/'align.json','w'),ensure_ascii=False)
print('patient starters',len(rows))
# only those between strongly matching nearby cases, where expected volume and paragraph sequence are consistent
for i,p in enumerate(rows):
 best=p['matches'][0] if p['matches'] else (0,0,0,'','','')
 if best[0]>=.78:continue
 prev=next(((k,rows[k]['matches'][0]) for k in range(i-1,max(-1,i-5),-1) if rows[k]['matches'] and rows[k]['matches'][0][0]>.85),None)
 nex=next(((k,rows[k]['matches'][0]) for k in range(i+1,min(len(rows),i+5)) if rows[k]['matches'] and rows[k]['matches'][0][0]>.85),None)
 if prev and nex and prev[1][3]==nex[1][3] and 0<nex[1][2]-prev[1][2]<=12 and rows[nex[0]]['i']-rows[prev[0]]['i']<=15:
  print(p['i'],p['vol'],p['head'],best[:3],prev[1][2],nex[1][2],p['text'][:140],'||',best[-1])
