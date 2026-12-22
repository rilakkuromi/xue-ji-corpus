from pathlib import Path
import json,re,hashlib,zipfile,collections
from lxml import html
D=Path('jiyin-b01'); O=D/'delivery';O.mkdir(exist_ok=True)
src='https://jicheng.tw/tcm/book/濟陰綱目/index.html'
p=D/'v0.html'
lines=p.read_text().splitlines()
rows=sorted([json.loads(l) for f in ['review2.jsonl','extra.jsonl'] for l in (D/f).read_text().splitlines()],key=lambda x:x['idx'])
assert len({r['idx'] for r in rows})==158
notes={
 ('卷之一',32):'首案吳茭山，次案明署薛新甫；末段大全理論。不可整段歸薛。',
 ('卷之一',34):'前段通論；中段薛新甫診案；括注為後世評語。',
 ('卷之一',36):'前段治法，末段一婦人完整診案；括注不併作原診案。',
 ('卷之一',43):'括注慎之屬編者評語，不作原案敘事。',
 ('卷之二',143):'方健甫之內，前後數年及復發屬同一患者。',
 ('卷之二',144):'此本王天成之內，校註婦人良方卷一157王大成之內；保留姓名異文。',
 ('卷之七',32):'三位患者；第二案校註婦人良方卷八412較此本多柴胡；第三案原書陰內痛癢，此本陰內癢痛。',
 ('卷之七',35):'兩位患者，第二案末復發同一患者。',
 ('卷之七',36):'三位患者，中間一婦所患同前仍為新患者。',
 ('卷之七',37):'正文薛氏通論；括注一婦為未署名編者經驗，不據此歸薛。',
 ('卷之九',127):'前段通論，後一妊婦為具體診案；後因怒仍同一人。',
 ('卷之六',7):'褚尚書生養通論，排除患者案及薛氏歸屬。',
 ('卷之十四',573):'SSID-12987009 PDF第184頁回圖：原版餘不信，不是余不信。前一婦謹疾而愈；其餘不信者泛稱，不能合併為同一患者復發。保留電子原字，另記回圖修正。'
}
refs={('卷之七',32):[('fl','卷八',i) for i in [411,412,413]],('卷之七',35):[('fl','卷八',i) for i in [431,432]],('卷之七',36):[('fl','卷八',i) for i in [419,420,421]],('卷之九',134):[('fl','卷十三',77)],('卷之九',414):[('fl','卷十五',181)],('卷之九',534):[('fl','卷十三',12)],('卷之九',535):[('fl','卷十三',13)],('卷之九',550):[('fl','卷十三',48)],('卷之十',33):[('fl','卷十七',68),('nv','卷下',26)],('卷之十四',85):[('fl','卷二十三',17)],('卷之十四',573):[('nv','卷上',123),('fy','卷八',21)]}
def readbook(k):
 n=collections.Counter();v='卷首'; out={}
 for e in html.fromstring(Path(k+'.html').read_bytes()).xpath('//main')[0]:
  d=e.get('data-sec')
  if d=='h1': v=e.text_content()
  elif d=='p':
   n[v]+=1;out[v,n[v]]={'volume':v,'paragraph':n[v],'html_line':e.sourceline,'source_text':e.text_content()}
 return out
books={k:readbook(k) for k in ['fl','nv','fy']}
def span(t,start,end=None,role='patient_narrative'):
 a=t.index(start);b=t.index(end,a) if end else len(t)
 return {'start':a,'end':b,'text':t[a:b],'role':role}
early={
 ('卷之八',296):('066',491,498,'一妊婦','27b–28a',485,'XJ08-ZZZS-WYG066-B87-W0461-A001'),
 ('卷之十一',432):('069',103,105,'一婦六月','6a',93,'XJ08-ZZZS-WYG069-B87-W0001-A007'),
 ('卷之十四',23):('070',874,876,'一婦産後','49a',868,'XJ08-ZZZS-WYG070-B87-W0844-A002')}
z=zipfile.ZipFile(D/'zzzs.zip');bridges=[]
for r in rows:
 k=(r['v'],r['i']);t=r['t']
 assert html.fragment_fromstring(lines[r['line']-1],create_parent=True).text_content()==t,(k,r['line'])
 r['source_url']=src;r['source_html_line']=lines[r['line']-1];r['record_type']='full_source_paragraph_candidate_not_final_case';r['attribution_status']='explicit_name_or_context_requires_case_boundary_adjudication' if r.get('named') else 'parallel_or_adjacent_context_not_independent_attribution'
 if k in notes:r['review_note']=notes[k]
 if k in refs:
  r['manual_parallel_sources']=[]
  for book,v,i in refs[k]:
   q=books[book].get((v,i))
   if q:
    title={'fl':'校註婦人良方','nv':'女科撮要','fy':'立齋外科發揮'}[book]
    r['manual_parallel_sources'].append(dict(q,book=title,source_url='https://jicheng.tw/tcm/book/'+title+'/index.html'))
 if k==('卷之一',32):r['reviewed_spans']=[span(t,'吳茭山治一婦','薛新甫治一婦人','other_physician'),span(t,'薛新甫治一婦人','《大全》云','explicit_xue')]
 elif k==('卷之一',34):r['reviewed_spans']=[span(t,'薛新甫治一婦人','（諸症','explicit_xue')]
 elif k==('卷之一',36):r['reviewed_spans']=[span(t,'一婦人因夫')]
 elif k in [('卷之七',32),('卷之七',35),('卷之七',36)]:
  starts=[m.start() for m in re.finditer('一婦人',t)]
  end=t.index('若陰中有蟲',starts[-1]) if k==('卷之七',32) else len(t)
  r['reviewed_spans']=[{'start':a,'end':b,'text':t[a:b],'role':'patient_narrative_context_xue'} for a,b in zip(starts,starts[1:]+[end])]
 elif k==('卷之七',37):r['reviewed_spans']=[span(t,'有一婦患此','）','anonymous_editor_note')]
 elif k==('卷之九',127):r['reviewed_spans']=[span(t,'一妊婦四肢不能伸')]
 elif k==('卷之十四',573):r['reviewed_spans']=[span(t,'惟一婦','余不信','individual_patient'),span(t,'余不信',role='unspecified_other_patients')];r['scan_overlay']={'pdf_page':184,'reading':'餘不信','electronic_reading':'余不信','source':'SSID-12987009'}
 elif k==('卷之六',7):r['record_type']='excluded_general_theory';r['reviewed_spans']=[]
 if k in early:
  vol,a,b,start,leaf,anchor,id=early[k]
  name=next(n for n in z.namelist() if n.endswith('_'+vol+'.txt'))
  l=z.read(name).decode().splitlines();raw='\n'.join(l[a-1:b]);offset=raw.index(start);case=raw[offset:]
  readable=re.sub(r'<pb:[^>]+>','',case).replace('¶','').replace('\n','')
  bridge={'mainline_anchor_id':id,'source_url':f'https://github.com/kanripo/KR3e0078/blob/1c2e07fc6926d414b27425a2edc3865776cfc3a4/KR3e0078_{vol}.txt#L{a}-L{b}','source_license':'CC BY-SA 4.0 (Kanripo)','source_sha256':hashlib.sha256(z.read(name)).hexdigest(),'lines':[a,b],'leaf':leaf,'attribution_anchor_line':anchor,'attribution_anchor_text':l[anchor-1],'source_raw_lines':raw,'start_char_offset':offset,'end_char_offset':len(raw),'source_case_verbatim':case,'case_reading_removed_page_markup':readable,'parallel_jiyin_volume':r['v'],'parallel_jiyin_paragraph':r['i'],'parallel_jiyin_full_paragraph':t,'attribution':'薛氏條下，個案未重新署名；待主線歸屬','status':'B87既有定位補完整正文，非新增去重案'}
  if k==('卷之十四',23):bridge['jiyin_scan_pdf_page']=102
  bridges.append(bridge);r['mainline_bridge_id']=id
 for s in r.get('reviewed_spans',[]):assert t[s['start']:s['end']]==s['text']
def dump(path,rs):path.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rs))
for a in range(0,len(rows),20):dump(O/f'paragraphs_{a+1:03}-{min(a+20,len(rows)):03}.jsonl',rows[a:a+20])
dump(O/'MAINLINE_B87_FULLTEXT.jsonl',bridges)
print(len(rows),sum(len(r['t']) for r in rows),len(bridges),collections.Counter(r['v'] for r in rows))
for r in rows:
 if 'manual_parallel_sources' in r:print(r['v'],r['i'],[(x['book'],x['volume'],x['paragraph']) for x in r['manual_parallel_sources']])
