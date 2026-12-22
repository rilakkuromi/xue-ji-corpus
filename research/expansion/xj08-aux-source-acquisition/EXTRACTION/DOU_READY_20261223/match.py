import json,re,collections,unicodedata
from pathlib import Path
from difflib import SequenceMatcher
D=Path(__file__).resolve().parent
trans=str.maketrans({'黄':'黃','茋':'耆','芪':'耆','栢':'柏','查':'楂','内':'內','隂':'陰','𠻳':'嗽','㵼':'瀉','㵯':'瀉','却':'卻','脉':'脈','髙':'高','无':'無','曽':'曾','减':'減','巳':'已','强':'強','羙':'美','囘':'回','㑹':'會','渇':'渴','葢':'蓋','闗':'關','殁':'歿','症':'證','濇':'澀','澁':'澀','术':'朮','滚':'滾','殻':'殼','庵':'菴','虚':'虛','温':'溫','着':'著','歳':'歲','黒':'黑','麯':'麴','礙':'碍','𨚫':'卻','珎':'珍','㣲':'微','収':'收','眀':'明','痊':'愈','亾':'亡','胷':'胸','涼':'凉','疱':'皰','恊':'協'})
def norm(s):
 return ''.join(c for c in unicodedata.normalize('NFKC',s).translate(trans) if '\u3400'<=c<='\u9fff' or 0x20000<=ord(c)<=0x2fa1f)
sources={};inv=collections.defaultdict(list);K=7
for p in sorted(D.glob('[0-9][0-9].txt')):
 lines=p.read_text().splitlines();s='';pos=[];pages={};pg=None
 for j,l in enumerate(lines,1):
  if l.startswith('<pb:'):pg=l.split('>')[0][4:]
  if not l or l.startswith(('#','<pb:')):continue
  x=norm(l);s+=x;pos.extend([j]*len(x));pages[j]=pg
 sources[p.stem]=lines,s,pos,pages
 for i in range(len(s)-K+1):inv[s[i:i+K]].append((p.stem,i))
def candidates(s):
 hits=collections.defaultdict(list)
 for i in range(len(s)-K+1):
  aa=inv.get(s[i:i+K],[])
  if len(aa)>70:continue
  for v,j in aa:hits[v,(j-i)//32].append((i,j))
 regions=[]
 for (v,b),h in hits.items():
  a=sorted(set(h+hits.get((v,b-1),[])+hits.get((v,b+1),[])))
  if len(a)<2:continue
  cov=len({k for i,j in a for k in range(i,i+K)})
  if cov<12:continue
  regions.append((cov,v,min(j-i for i,j in a),max(j-i for i,j in a),a))
 regions.sort(reverse=True)
 best=[]
 for cov,v,lo,hi,h in regions[:20]:
  lines,t,pos,pages=sources[v]
  center=int(sorted(j-i for i,j in h)[len(h)//2])
  l=max(0,center-45);u=min(len(t),center+len(s)+70)
  m=SequenceMatcher(None,s,t[l:u],autojunk=False)
  blocks=[(a,b+l,k) for a,b,k in m.get_matching_blocks() if k]
  # locate span using anchors close to main cluster (avoid unrelated short matches across cases)
  good=[(a,b,k) for a,b,k in blocks if k>=3 and abs((b-a)-center)<65]
  if not good:continue
  st=max(0,min(b-a for a,b,k in good[:2]));en=min(len(t),max(b+k+len(s)-(a+k) for a,b,k in good[-2:]))
  # constrain exact start and end to neighboring anchor, no extrapolation of text as exact lesion
  x=min(b for a,b,k in good);y=max(b+k for a,b,k in good)
  a,b=pos[x],pos[y-1];n=sum(k for a,b,k in good);coverage=n/max(1,len(s));ratio=2*n/(len(s)+(y-x))
  if any(z[2]==v and abs(z[3]-a)<=2 for z in best):continue
  best.append((ratio,coverage,v,a,b,x,y,cov,good))
 return sorted(best,reverse=True)
rows=[]
for r in map(json.loads,open(D/'records.jsonl')):
 s=norm(r['passage']);best=candidates(s)
 q={'source_record_id':r['source_record_id'],'witness':r['witness'],'location':r['location'],'source_image_or_pdf':r['source_image_or_pdf'],'frozen_source_record':r['frozen_source_record'],'practitioner_literal':r['speaker_or_clinician_as_recorded'],'passage':r['passage'],'normalized_chars':len(s),'candidate_matches':[]}
 for ratio,cov,v,a,b,x,y,anchor,blocks in best[:3]:
  lines,t,pos,pages=sources[v];q['candidate_matches'].append({'ratio':round(ratio,4),'coverage':round(cov,4),'volume':v,'line_start':a,'line_end':b,'page_start':pages[a],'page_end':pages[b],'source_url':f'https://github.com/kanripo/KR3e0070/blob/051f31b57f1d75235813ede19ab715293d124598/KR3e0070_{int(v):03}.txt#L{a}-L{b}','source_line_window':'\n'.join(lines[a-1:b]),'anchor_chars':anchor,'source_normalized_span':t[x:y]})
 if not best:q['status']='unlocated'
 elif best[0][0]>=.75 and best[0][1]>=.75 and (len(best)==1 or best[0][0]-best[1][0]>=.10):q['status']='strong_candidate'
 else:q['status']='partial_or_ambiguous'
 rows.append(q)
(D/'source_links.jsonl').write_text(''.join(json.dumps(q,ensure_ascii=False)+'\n' for q in rows))
print(collections.Counter((r['witness'],r['status']) for r in rows))
for r in rows:
 if r['status']!='strong_candidate':
  m=r['candidate_matches'];print(r['source_record_id'],r['location'],r['status'],[(x['volume'],x['line_start'],x['ratio'],x['coverage']) for x in m],r['passage'][:45])
