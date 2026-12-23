import json,hashlib,collections
from pathlib import Path
exec(open('follow-b29/map.py').read().split('index=collections')[0])
byid={x['id']:x for x in R}
out=D/'delivery';out.mkdir(exist_ok=True)
rows=list(map(json.loads,(D/'matches.jsonl').read_text().splitlines()))
manual={
 'GONG-SCREEN-088':('nk',305,['XJ-NKZY-C-V2-P030-1','XJ-NKZY-C-V2-P030-2'],'同病不同患者：第一人愈，第二人另用藥而死，分別保留。'),
 'GONG-SCREEN-109':('nk',356,['XJ-NKZY-C-V2-P073-1','XJ-NKZY-C-V2-P073-2','XJ-NKZY-C-V2-P073-3'],'三人共用治法轉歸 XJ-NKZY-U-V2-P073-1；第二人早文尿血，晚本此處便血，不同證候。'),
 'GONG-SCREEN-119':('nk',356,['XJ-NKZY-C-V2-P073-1','XJ-NKZY-C-V2-P073-2','XJ-NKZY-C-V2-P073-3'],'三人共用治法轉歸 XJ-NKZY-U-V2-P073-1；本晚本第二人作尿血，與早文同。'),
 'GONG-SCREEN-152':('xf',501,['XJ08-WKXF-JC-L0447-2'],'同段兩位婦人，第一人未斂且愈，第二人未潰、三劑消；共段不合併。'),
 'GONG-SCREEN-165':('fl',6201,['XJ04-WYG48-L0361'],'早文氣血俱實，晚文察虛實；前三句为本案，其餘一般論治不另作個案。')
}
notes={
'GONG-NAMED-018':'羅給事為第二人；崔司空為早文鄰案，不應當作同一人。',
'GONG-NAMED-005':'早文 NK80 僅第一位婦人對應；第二名男子是鄰案；婦科卷27另見文本。',
'GONG-SCREEN-113':'早文 NK80 僅第一位婦人對應；第二人屬鄰案。',
'GONG-SCREEN-148':'早文第一人荊婦鵠兒對應；第二段接生者轉述不是本晚段的同一患者。',
'GONG-SCREEN-106':'晚段先十四歲童子，後男子；兩筆早案不可合併。',
'GONG-SCREEN-133':'晚段含兩人，NK320為首段，NK309與MY563對應另一段；保留患者邊界。',
'GONG-NAMED-025':'馬生為具體案；早 NK104 泛論不另作患者。',
'GONG-NAMED-013':'後半第二患者未配到，勿因第一案命中而吞併。',
'GONG-NAMED-028':'羅工部為第二人；第一位婦人不據此歸薛。',
'GONG-NAMED-047':'晚段未稱姓名，早 WKXF 為王汝道室；僅提出源文對應。',
'GONG-SCREEN-153':'晚段止於初效，早文另保留二十餘服乳生、勞後復竭；不得改寫為完整治癒。',
'GONG-SCREEN-145':'晚文是一般醫論；早 FY663 室女十七歲（CORE XJ-LZWKFH-C-V5-P030-1）在其上文，僅作鄰文參照，不是晚文個案。'
}
notcounter={
 'GONG-NAMED-018':{'XJ-NKZY-C-V1-P089-1'},
 'GONG-NAMED-005':{'XJ-NKZY-C-V1-P013-2'},
 'GONG-SCREEN-113':{'XJ-NKZY-C-V1-P013-2'},
 'GONG-SCREEN-148':{'XJ-NKCZ-C-V2-P023-2'}
}
group={'id':'XJ08-MYZ-V05-G-L0612','collection':'mainline_group','file':'research/expansion/xj08-extant-case-coverage/batch04/grouped_narratives.jsonl','ref':'a3d682a79bab272482e6c7911f32aaa41496ac79','loc':'卷五，WYG 34b L612–615；四個一小兒，共用治法轉歸','link_type':'verified_group_not_independent_cases','text':'一小兒下疳潰爛發熱作痛一小兒莖中作痒不時搔捻一小兒莖中潰痛小便秘濇日晡尤甚一小兒目痒出水或莖間結核或兩腿連劄或隂囊搔痒俱屬肝火皆用九味蘆薈丸並愈'}
paths={'B01':('cc99711579da15b4ceacf4cf891c15f882468892','B01_20261223'),'B02':('8f5340c5d17da414795bd4cb764eda59c6c9d8bd','B02_20261223')}
base='research/expansion/xj08-aux-source-acquisition/EXTRACTION/GONG-CORPUS/'
data=[]
for r in rows:
 id=r['id'];ref,b=paths[r['batch']];ls=[]
 for e in r['links']:
  l={k:e[k] for k in ('early_book','early_line','early_key')};l['early_text_sha256']=sha(e['early_text']);l['matches']=[]
  for m in e['matches']:
   v={k:m[k] for k in ('id','collection','file','ref','loc','record_text_sha256','matched_chars','early_coverage','record_coverage')};v['link_type']='early_context_not_late_patient' if m['id'] in notcounter.get(id,set()) else 'textual_candidate_not_final_dedup'
   l['matches'].append(v)
  if id in manual:
   key,line,ids,note=manual[id]
   if e['early_key']==key and e['early_line']==line:
    for ii in ids:
     m=byid[ii]
     if not any(z['id']==ii for z in l['matches']):l['matches'].append(dict({k:m[k] for k in ('id','collection','file','ref','loc')},record_text_sha256=sha(m['text']),link_type='manual_source_alignment'))
    l['manual_note']=note
  if id=='GONG-SCREEN-085':l['matches'].append(dict(group,record_text_sha256=sha(group['text'])));l['manual_note']='原圖確認四位患兒，共用轉歸；見 WITNESS.md。'
  if id=='GONG-SCREEN-145':
   m=byid['XJ-LZWKFH-C-V5-P030-1'];l['matches'].append(dict({k:m[k] for k in ('id','collection','file','ref','loc')},record_text_sha256=sha(m['text']),link_type='early_context_not_late_patient'))
  ls.append(l)
 status='linked_source_candidate' if any(m['link_type']!='early_context_not_late_patient' for l in ls for m in l['matches']) else 'no_case_link_or_unresolved'
 if id=='GONG-SCREEN-085':status='group_not_independent_cases'
 v=dict(id=id,source_ref=ref,source_file=base+b+'/'+r['source_file'],late_book=r['late']['book'],late_volume=r['late']['volume'],late_line=r['late']['line'],late_text_sha256=sha(r['late']['text']),status=status,links=ls,review_note=notes.get(id) or '',assessment=r['assessment'])
 data.append(v)
assert len(data)==143
for j in range(0,len(data),25):
 (out/f'INTAKE_{j//25+1:02}.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False,separators=(',',':'))+'\n' for x in data[j:j+25]))
manifest=[]
for typ,ref in [('main','a3d682a79bab272482e6c7911f32aaa41496ac79'),('xj04','f12f3d1f225336c576fce03026c8b88e6089d687'),('xj05','f9ac61301a1fcc388b41a05571cf7c3d32a4dee6')]:
 for f in json.loads((D/(typ+'-manifest.json')).read_text()):
  p=D/typ/f['local'];assert f['verified'];bs=p.read_bytes();assert hashlib.sha1(b'blob '+str(len(bs)).encode()+b'\0'+bs).hexdigest()==f['sha'];manifest.append(dict(ref=ref,path=f['path'],blob_sha=f['sha'],bytes=len(bs),sha256=hashlib.sha256(bs).hexdigest()))
bs=(D/'core.md').read_bytes()
manifest.append(dict(ref='ccfee0a63c9c2c1d3a58701ce21010f9f2cb8ba3',path='outputs/薛己核心医案_结构化样本.md',blob_sha=hashlib.sha1(b'blob '+str(len(bs)).encode()+b'\0'+bs).hexdigest(),bytes=len(bs),sha256=hashlib.sha256(bs).hexdigest()))
(out/'SOURCE_MANIFEST.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
print(collections.Counter(x['status'] for x in data), 'sources',len(manifest),'rows',len(R))
for p in out.iterdir():print(p.name,p.stat().st_size)
