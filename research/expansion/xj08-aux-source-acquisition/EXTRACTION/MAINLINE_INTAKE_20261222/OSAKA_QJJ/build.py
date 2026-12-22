import json,re,hashlib
from pathlib import Path
D=Path('osaka-intake');O=D/'delivery';O.mkdir(exist_ok=True)
R='https://github.com/rilakkuromi/xue-ji-corpus/blob/1fe6b50ec840a3aa0794747fe2a5e2375ef6e982/research/expansion/xj08-aux-source-acquisition/EXTRACTION/'
H={x['source_record_id']:x for x in map(json.loads,Path('myla-extra/HCH.jsonl').read_text().splitlines())}
rows=[]
for l in (D/'matched.jsonl').read_text().splitlines():
 x=json.loads(l);a=x['record'];id=a['id'];top=x['top'][0];assert top['cov']>=.85 or id=='OSK-B02-2'
 fname='OSAKA_TARGETED_B04.jsonl' if id.startswith('OSK-B04') else 'OSAKA_TARGETED_B02.jsonl' if id.startswith('OSK-B02') else 'OSAKA_CASE_TEXT_S2_B05.jsonl'
 ids=[top['source_record_id']]
 note='回接同篇病程或患者起止锚；台北本全文为独立版本，不用来冒充大阪原文。'
 if id=='OSK-B02-2':
  ids=['HCH-S2-B05-12','HCH-S2-B05-13','HCH-S2-B14-12','HCH-S2-B14-13'];note='同一大阪段中兩患者：頸間結核大潰年餘是第一人；鬢間核第二人，僅第二人有治療轉歸。台北207R實圖為鬢間，B14脅間誤。'
 if id=='OSK-B04-14':note+='另HCH-S2-B12-17同名譚希曾有另一篇，保留兩個源位置 not merged。'
 if id=='OSK-B04-15':note+='另一婦人有高度相似症狀，不以此混人；台北原圖姓名盧抑齋。'
 if id=='OSK-B04-28':note+='大阪已由OSK-S2-B05-1補足，不重複計數。'
 if id=='OSK-B04-32':note+='沈大方家屬來書，不直接作余自述，也不是沈大雅母。'
 if id=='OSK-B04-35':note+='台北本217L有話語續全，保留台北見證，不回填大阪未讀字。'
 if id=='OSK-B04-38':note+='一男子康復與徐民則死亡各自保留；兩患者非同一。'
 frows=[json.loads(s) for s in (D/fname).read_text().splitlines() if s];line=next(i+1 for i,z in enumerate(frows) if z['id']==id)
 rows.append(dict(id=id,source_record_url=R+fname+f'#L{line}',osaka_original_record=a,parallel_hch=[{'id':i,'location':H[i]['location'],'source_record':H[i]['frozen_source_record'],'passage':H[i]['passage'],'passage_status':H[i]['passage_status']} for i in ids],relation='source_crosswalk_not_merge',note=note,match_anchor_coverage=top['cov']))
repairs=[
 ('HCH-S2-B13-18',192,'L',[('〔錄？〕','錄')],'實圖第三欄王錄之，待字可閉。'),
 ('HCH-S2-B13-19',192,'L',[('萬如齋','高如齋')],'左半自右數第七欄「僉憲高如齋」，不得誤讀萬。'),
 ('HCH-S2-B13-20',193,'R',[('素痰','素唾痰'),('熱從臍起','熱從脇起'),('不能攝源','不能歸源')],'實圖R第四欄唾痰，第五欄脇起，第七欄歸源；原錄漏唾並誤部位及動詞。'),
 ('HCH-S2-B13-25',194,'R–L',[('上舍顏桐石','上舍顧桐石'),('顏曰我病','顧曰我病')],'194R第七欄明顧桐石，194L第六欄明顧曰；其後自己述病、他醫不悟，不是兩個患者。'),
 ('HCH-S2-B13-29',195,'L',[('盧柳齋','盧抑齋')],'195L第三欄職方盧抑齋。另婦人相似病程保留。'),
 ('HCH-S2-B14-13',207,'R',[('脅間','鬢間')],'207R第二欄末一男子鬢間，第三欄接一核；前一男子頸間大潰年餘另案，後者才記治療和愈。早期B05-13正確。'),
]
out=[]
for id,p,half,fix,note in repairs:
 b=H[id];s=b['passage'];t=s
 for a,c in fix:assert t.count(a)==1,(id,a);t=t.replace(a,c)
 out.append(dict(id=id,original=s,corrected=t,changes=fix,source_record=b['frozen_source_record'],pdf=b['source_image_or_pdf'][0],page=p,half=half,note=note,status='targeted_visual_correction_not_full_collation'))
# additional checks with no forced edits
q=[]
for f in sorted(D.glob('QJJ_CASE_TEXT*')):
 for i,l in enumerate(f.read_text().splitlines(),1):
  x=json.loads(l);s=x['transcription'];q.append(dict(id=x['id'],source_record=R+f.name+f'#L{i}',passage=s,original_record=x,role='other_physician_or_anonymous',note='保留原文首錄和假名、不以內題薛氏醫案認作親診；不重新抄已讀。'))
assert len(rows)==49 and len(q)==4 and len(out)==6
for f,a in [('OSAKA_CROSSWALK.jsonl',rows),('HCH_REPAIR_02.jsonl',out),('QJJ_COMPLETE_PASSAGES.jsonl',q)]:
 if f.startswith('OSAKA'):
  for i in range(0,len(a),15):(O/f'OSAKA_CROSSWALK_{i//15+1:02d}.jsonl').write_text(''.join(json.dumps(z,ensure_ascii=False,separators=(',',':'))+'\n' for z in a[i:i+15]))
 else:(O/f).write_text(''.join(json.dumps(z,ensure_ascii=False,separators=(',',':'))+'\n' for z in a))
print(len(rows),len(q),len(out),sum(len(z['changes']) for z in out))
