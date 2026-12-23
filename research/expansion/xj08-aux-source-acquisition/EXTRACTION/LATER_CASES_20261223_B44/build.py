from pathlib import Path
from lxml import html
import json,difflib,collections,re,hashlib
exec(Path('follow-b29/map.py').read_text().split('rows=[]')[0])
P=Path('follow-b64');D=P/'delivery'
p=html.parse('myla-extra/wkexp.html').xpath('//*[@data-sec="p"]')
z=html.parse(str(P/'yangyi.html')).xpath('//*[@data-sec="p"]')
old=html.parse('xl.html').xpath('//*[@data-sec="p"]')
base='https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/download/xj08-aux-b44-20261223-v1/WUL-ya09-00584-0039.pdf'
# preserve exact source substrings including shared treatment/outcome; never fabricate individual courses
def groups(t,starts,end):
 a=[t.index(x) for x in starts]+[t.index(end)]
 assert a==sorted(a)
 return [(a[i],a[i+1],t[a[i]:a[i+1]]) for i in range(len(starts))]
starts=['余治一婦人','一婦人苦頭風','一男子喉閉','一男子便毒堅硬','一男子患發背','三男子剝自死牛','一小兒昏憒','一男子中風','一女子為邪所交','一家患傳屍勞']
later=['治一婦人','一婦人，苦頭風','一男子喉閉','一男子，便毒堅硬','一男子，患發背','三男子剝自死牛','一小兒，昏憒','一男子，中風','一女子，為邪所交','一家，患傳屍勞']
e=p[182];t=e.text_content();l=z[268];lt=l.text_content()
g=groups(t,starts,'余常用治');h=groups(lt,later,'余常用治')
coords=['41R第8–11欄','41R第11–12欄','41R末2欄','41L首2欄','41L第2–5欄','41L第5–7欄','41L第7–8欄','41L第9欄','41L第9–11欄','41L第11–13欄']
notes=['原圖明「余治」，二婦人分列、共享「並痊」；晚書〔薛〕而續名醫類案1137改署陳自明，後者不宜覆蓋早本。','同一頭風個案，數年病程。','三名患者，喉閉、纏喉風、中風分別起案，同一治驗段共享愈；不可編造個別完整病程。','便毒與痔兩男子獨立患者，共享病程尾；但不能擅自補全前案排便資料。','發背另起，非上案復發。','原圖三男子；一藥不下者而死。後書續名醫類案3246寫二男子且陳自明治；原圖、準繩皆三，不把共享蘇與一死解為四人。電子早本「俱潰」與原圖字形疑為「俱憒」，不擅改。','兩名患兒，昏憒六日與驚風發搦分開，原文共享蘇。','另一起「一男子中風」，不能與前面婦人中風合併。','歷史疾病敘述，非現代診斷；兩次處置是同一女子。','五兄弟三人已死，方士治二名存者，非薛己親診。原圖「惡物如膿狀」與電子早本「膽狀」差文；其人泛稱後續效驗不新增案例。']
counts=[2,1,3,2,1,3,2,1,1,2]
rows=[]
def near(q):
 q=norm(q);cnt=collections.Counter(k for z in grams(q) for k in index.get(z,[]));out=[]
 for k,v in cnt.most_common(16):
  if v<3:continue
  n=sum(a.size for a in difflib.SequenceMatcher(None,q,norms[k],autojunk=False).get_matching_blocks())
  ca=n/len(q);cb=n/len(norms[k])
  if n>=15 and min(ca,cb)>=.25 and max(ca,cb)>=.65:
   z=R[k];out.append(dict(id=z['id'],file=z['file'],ref=z['ref'],coverage=round(ca,3),record_coverage=round(cb,3)))
 return sorted(out,key=lambda x:min(x['coverage'],x['record_coverage']),reverse=True)[:5]
def mk(i,ep,a,b,v,lp,c,d,w,coord,role,n,note,other=None):
 return dict(id=f'WKJY-B44-{i:02d}',work='外科經驗方',source=dict(url='https://jicheng.tw/tcm/book/外科經驗方/index.html',paragraph=ep,html_line=p[ep-1].sourceline,start=a,end_exclusive=b,text=v),late=dict(url='https://jicheng.tw/tcm/book/證治準繩/瘍醫/index.html',paragraph=lp,html_line=z[lp-1].sourceline,start=c,end_exclusive=d,text=w),image=dict(asset=927767891,url=base,position=coord,scope='原图读案首、案末、关键差字；非逐字终校'),patient_positions=n,role=role,note=note,prior_matches=near(v),other_witness=other,confirmed_independent_new=None)
# one separate embedded historical case on p40; actual treating actor unspecified
a=p[180].text_content();b=z[265].text_content()
ss=a.index('昔有一女子');ee=a.index('如牛馬六畜中毒');s2=b.index('昔有一女子');e2=b.index('如牛馬、六畜中毒')
rows.append(mk(1,181,ss,ee,a[ss:ee],266,s2,e2,b[s2:e2],'40R末欄–40L首欄','historical_recount_treating_actor_unknown',1,'原圖昔有一女子；不是余治。與後一系列實治及方士治驗相分。'))
for j,((a,b,v),(c,d,w)) in enumerate(zip(g,h)):
 other=None
 if j in [0,5,9]:
  k={0:1137,5:3246,9:1390}[j];other=dict(book='續名醫類案',paragraph=k,url='https://jicheng.tw/tcm/book/續名醫類案/index.html',text=old[k-1].text_content())
 # include only case-specific text, not operational background recipe
 if j==9:
  v=v.split('其人遂以此藥')[0];b=a+len(v);w=w.split('其人遂以此藥')[0];d=c+len(w)
 rows.append(mk(j+2,183,a,b,v,269,c,d,w,coords[j],'third_party_fangshi' if j==9 else 'xue_first_person_group_scope_candidate',counts[j],notes[j],other))
(D/'CASE_GROUPS.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in rows))
summary=json.load(open(P/'stats.json'))
print('groups',len(rows),'positions',sum(x['patient_positions'] for x in rows),'links',[(x['id'],x['prior_matches']) for x in rows if x['prior_matches']])
# all three sections broad machine scope, only leave actual reviewed cases in final candidate file.
records=json.load(open(P/'hits.json'))
for r in records:
 r['top_match']=({k:r['matches'][0][k] for k in ['id','file','ref','coverage','record_coverage']} if r['matches'] else None)
 del r['matches']
 r['scan_status']='machine_locator_not_human_final'
(D/'OTHER_SECTION_SCREENING.jsonl').write_text(''.join(json.dumps({k:v for k,v in r.items() if k!='text'}|{'prefix':r['text'][:70]},ensure_ascii=False)+'\n' for r in records))
(D/'COVERAGE.json').write_text(json.dumps({'three_sections':summary,'machine_marker_spans':len(records),'wxjy_electronic_paragraphs':len(p),'wxjy_positive_paragraphs':[181,183],'image_read_case_pages':[25,40,41,42],'groups':len(rows),'patient_positions':sum(x['patient_positions'] for x in rows),'predeceased_brothers_not_counted':3,'prior_exact_high_match_groups':sum(bool(x['prior_matches']) for x in rows),'not_confirmed_independent_new':True},ensure_ascii=False,indent=2)+'\n')
