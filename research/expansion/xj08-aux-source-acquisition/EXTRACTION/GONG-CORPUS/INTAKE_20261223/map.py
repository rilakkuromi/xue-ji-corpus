import json,re,hashlib,glob,difflib,collections
from pathlib import Path
D=Path('follow-b29')
core=(D/'core.md').read_text()
sha=lambda s:hashlib.sha256(s.encode()).hexdigest()
def norm(s):return re.sub(r'[^\u3400-\u9fff]','',s).translate(str.maketrans('裏症凉皂曽猶鋭痊脉茋术栢黄虚鬰逺薑爲産葯','裡證涼皁曾犹銳愈脈芪朮柏黃虛鬱遠姜為產藥'))
def grams(s):return {s[i:i+5] for i in range(len(s)-4)}
R=[];man={}
# core raw original body after fenced YAML, stopping at next markdown heading
for m in re.finditer(r'^### (XJ-[^\n]*?-C-[^\n]+)\n\n```yaml\n(.*?)\n```\n\n(.*?)(?=^#{1,6} |\Z)',core,re.M|re.S):
 id,meta,t=m.groups(); t=t.strip()
 f=lambda k: (re.search(r'^'+k+r': "([^"]*)"',meta,re.M).group(1) if re.search(r'^'+k+r': "([^"]*)"',meta,re.M) else None)
 R.append(dict(id=id,collection='CORE',file='outputs/薛己核心医案_结构化样本.md',ref='ccfee0a63c9c2c1d3a58701ce21010f9f2cb8ba3',loc=f('source_location'),source_ref=f('source_ref'),person=f('person_quote'),attribution=f('original_case_author'),text=t))
assert len(R)==1532,len(R)
books={'NKZY':'nk','NKCZ':'nv','WKSY':'sy','LZWKFH':'fy','KCLY':'kc','ZTLY':'zt','LYJY':'ly','BYCY':'bycy'}
for x in R:x['key']=books.get(x['id'].split('-')[1],'?')
for typ,ref in [('main','a3d682a79bab272482e6c7911f32aaa41496ac79'),('xj04','f12f3d1f225336c576fce03026c8b88e6089d687'),('xj05','f9ac61301a1fcc388b41a05571cf7c3d32a4dee6')]:
 manifest=json.loads((D/(typ+'-manifest.json')).read_text())
 for f in manifest:
  if not f['verified']:continue
  p=D/typ/f['local']
  records=json.loads(p.read_text())['records'] if p.suffix=='.json' else list(map(json.loads,p.read_text().splitlines()))
  for x in records:
   id=x.get('candidate_id'); t=x.get('original_text') or x.get('working_text') or x.get('text')
   if not id or not isinstance(t,str) or not t:continue
   key='fl' if typ=='xj04' else 'my' if typ=='xj05' else 'my' if x.get('work_title')=='明醫雜著' else 'by' if x.get('work_title')=='保嬰撮要' else 'xf' if 'wkxf' in f['local'] else '?'
   R.append(dict(id=id,collection=typ,key=key,file=f['path'],ref=ref,blob_sha=f['sha'],loc=x.get('evidence_span') or x.get('source_spans') or x.get('evidence_spans'),attribution=x.get('attribution_status') or x.get('role') or x.get('attribution'),person=x.get('person_quote'),text=t))
print('corpus',collections.Counter(x['key'] for x in R))
index=collections.defaultdict(list);norms=[];gsm=[]
for i,x in enumerate(R):
 s=norm(x['text']);g=grams(s);norms.append(s);gsm.append(g)
 for z in g:index[z].append(i)
rows=[]
for batch,fs in [('B01',sorted(glob.glob('follow-b27/delivery/REVIEWED_*.jsonl'))),('B02',sorted(glob.glob('follow-b28/delivery/RESIDUAL_*.jsonl')+glob.glob('follow-b28/delivery/EXPANDED_*.jsonl')))]:
 for file in fs:
  for x in map(json.loads,open(file)):
   a=x['late'];early=x['earlier'];links=[]
   for e in early:
    s=norm(e['text']);g=grams(s);cnt=collections.Counter(j for z in g for j in index.get(z,[]) if R[j]['key']==e['key'])
    m=[]
    for j,c in cnt.most_common(25):
     v=norms[j]
     if c<8:continue
     o=difflib.SequenceMatcher(None,s,v,autojunk=False);n=sum(k.size for k in o.get_matching_blocks());ca=n/len(s);cb=n/len(v)
     if n>=23 and min(ca,cb)>=.28 and max(ca,cb)>=.74:
      m.append((ca,cb,n,j))
    # source unit vs patient subspan: preserve groups and candidate alternatives; not force one-to-one
    m.sort(key=lambda z:(min(z[0],z[1]),max(z[0],z[1]),z[2]),reverse=True)
    hits=[]
    for ca,cb,n,j in m[:5]:
     f=R[j];hits.append(dict(f,early_coverage=round(ca,3),record_coverage=round(cb,3),matched_chars=n,record_text_sha256=sha(f['text'])))
    links.append({'early_book':e['book'],'early_key':e['key'],'early_line':e['line'],'early_text':e['text'],'matches':hits})
   rows.append({'id':x['id'],'batch':batch,'source_file':Path(file).name,'late':{k:a[k] for k in ('book','volume','heading','line','text')},'assessment':x['assessment'],'links':links,'image':x.get('image')})
(D/'matches.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in rows))
print('rows',len(rows),'have match',sum(any(l['matches'] for l in x['links']) for x in rows))
for x in rows:
 print(x['id'],x['late']['book'],x['late']['line'],[(q['early_key'],q['early_line'],[(m['id'],m['early_coverage'],m['record_coverage']) for m in q['matches'][:3]]) for q in x['links']])
