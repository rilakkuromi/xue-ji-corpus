from pathlib import Path
from lxml import html
import json,re,collections,difflib,hashlib
exec(Path('follow-b29/map.py').read_text().split('rows=[]')[0])
P=Path('follow-b64')
pat=re.compile(r'薛(?:己|氏|立齋|新甫|按|曰|云|治|以|謂)|立齋|〔薛〕')
anchor=re.compile(r'(?:^|[。；：\n　〕）])\s*(?:(?:又|曾|嘗|有|余治|予治|薛氏治|薛治)\s*)?(?:一(?:婦人|產婦|妊婦|孕婦|婦|女子|女|男子|男|儒者|人|老翁|老婦|小兒|兒|儒|僧|尼)|(?:余|予|先君)(?:治|嘗治|診|見)|[^。；：，\n]{2,12}(?:之子|之女|之妻|令郎|令愛|幼子|長子|次子|子年|子患|子七歲|母患|子五歲|妻患|女患|嫂患|孫患|夫人患|側室患))')
tag=re.compile(r'〔([^〕]{1,15})〕')
out=[];summary={}
for f in P.glob('*.html'):
 ps=html.parse(str(f)).xpath('//*[@data-sec="p"]')
 stats=summary[f.stem]=dict(paragraphs=len(ps),flagged=0,candidate_anchors=0)
 for i,e in enumerate(ps,1):
  t=e.text_content()
  if not pat.search(t):continue
  stats['flagged']+=1
  # split all patient markers in flagged paragraphs; retain close author context, not automatic attribution
  a=[m.start()+(1 if t[m.start():m.start()+1] in '。；：\n　〕）' else 0) for m in anchor.finditer(t)]
  a=sorted(set(a))
  for j,aa in enumerate(a):
   bb=a[j+1] if j+1<len(a) else len(t)
   ss=t[aa:bb].strip()
   if not ss or len(ss)<15 or len(ss)>1800 or not re.search('服|治|用|愈|瘥|死|歿|安|診|痊|投',ss):continue
   stats['candidate_anchors']+=1
   q=norm(ss);g=grams(q)
   candidates=collections.Counter(k for z in g for k in index.get(z,[]));hits=[]
   for k,v in candidates.most_common(9):
    if v<3:continue
    nn=sum(o.size for o in difflib.SequenceMatcher(None,q,norms[k],autojunk=False).get_matching_blocks())
    ca=nn/max(1,len(q));cb=nn/max(1,len(norms[k]))
    if nn>=18:hits.append((ca,cb,nn,k))
   hits.sort(key=lambda x:(max(x[0],x[1]) if min(x[0],x[1])>.35 else x[0],min(x[0],x[1]),x[2]),reverse=True)
   mm=[]
   for ca,cb,n,k in hits[:3]:
    z=R[k];mm.append(dict(id=z['id'],file=z['file'],ref=z['ref'],loc=z['loc'],text=z['text'],coverage=round(ca,3),record_coverage=round(cb,3),n=n))
   tags=tag.findall(t[:aa]);near= list(pat.finditer(t[:aa+30]))
   out.append(dict(book=f.stem,p=i,line=e.sourceline,start=aa,end=bb,text=ss,preceding_tag=tags[-1] if tags else None,nearest_name=near[-1].group() if near else None,nearest_name_distance=aa-near[-1].end() if near else None,matches=mm))
(P/'hits.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));(P/'stats.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2))
print(summary)
for x in out:
 m=x['matches'][0] if x['matches'] else {}
 if m.get('coverage',0)<.65 and (x['preceding_tag']=='薛' or (x['nearest_name_distance'] is not None and x['nearest_name_distance']<250)):
  print(x['book'],x['p'],x['start'],x['preceding_tag'],x['nearest_name'],x['nearest_name_distance'],m.get('coverage'),x['text'][:100],m.get('id'))
