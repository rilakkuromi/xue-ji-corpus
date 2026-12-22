import csv,json,hashlib,re
from pathlib import Path
from collections import Counter
from lxml import html
D=Path('gjyt-b02')
B=(D/'source.html').read_bytes();raw=B.decode().splitlines()
H=lambda x:hashlib.sha256(x.encode()).hexdigest()
source='https://jicheng.tw/tcm/book/古今醫統大全/index.html'
others={'fy':'立齋外科發揮','xf':'外科心法','ll':'外科理例','my':'明醫雜著','sy':'外科樞要','fl':'校註婦人良方'}
old={(x['volume'],int(x['paragraph'])):x for x in csv.DictReader((D/'LOCATORS.tsv').open(),delimiter='\t') if x['volume']}
def v(n):return {8:'卷之八',80:'卷之八十',81:'卷之八十一',92:'卷之九十二'}[n]
def k(n,i):return v(n),i
def P(s,vol,i):return dict(title=others[s],url=f'https://jicheng.tw/tcm/book/{others[s]}/index.html',volume=vol,paragraph=i,kind='human_read_parallel')
new={
 k(80,160):('quoted_other_doctor','丹溪曰後的貧人背癰個案，非薛診。',[]),
 k(80,366):('group_or_general','嘗治前證泛述，無可逐一識別患者。',[]),
 k(80,383):('parallel_xue_compilation','《發揮》同段接另一婦；此為前一婦，384另起。',[P('fy','卷五',16),P('ll','卷三',128)]),
 k(80,522):('parallel_wang_only','《理例》有對應，其他薛氏著作未有本輪確切對應；不署薛己。',[P('ll','卷四',68)]),
 k(80,543):('group_not_individual','鄭氏舉家，共同致病及共同結局；不按人頭立案。《心法》和《理例》有平行。',[P('xf','卷五',6),P('ll','卷四',98)]),
 k(81,11):('quoted_other_doctor','杜碧清自療，丹溪往視；未署最終轉歸，不作薛診。',[]),
 k(81,32):('older_source_quoted','《心法》卷二題馬益卿先生癰疽論，薛氏按語不等於施治；與92/106同人敘事候選。',[P('xf','卷二',44),P('ll','卷四',186)]),
 k(81,45):('parallel_wang_only','《理例》具侍御身份；80/110首個患者重出候選。',[P('ll','卷五',52)]),
 k(81,48):('older_source_quoted','80/113明在丹溪語境；《心法》卷二馬益卿先生癰疽論有同一人復發完整敘事。不可切成年份兩個人。',[P('xf','卷二',34),P('ll','卷五',59)]),
 k(8,14):('quoted_other_doctor','盧砥鏡明示；《發揮》卷五25同一引文。何／柯侍郎之女異讀，中風段省略另案，不能歸為薛己。',[P('fy','卷五',25)]),
 k(92,92):('parallel_wang_only','《理例》卷七239另載患者自服涼藥加重及復診；本卷節錄。在未查明更早來源前不署薛己。',[P('ll','卷七',239)]),
 k(92,94):('parallel_xue_compilation','《心法》卷六31、《理例》卷四207以及本書81/6具較完整病程；本書92節錄作二十劑，並非另一患者；保留劑數變異。',[P('xf','卷六',31),P('ll','卷四',207)]),
 k(92,106):('older_source_quoted','《心法》卷二馬益卿先生癰疽論44同敘事，僅薛氏評按；不將少婦歸為薛己親診。參照本書81/32。',[P('xf','卷二',44),P('ll','卷四',186)]),
 k(92,107):('older_source_quoted','《心法》卷二同一馬益卿論下53；《醫統》兩腿而《心法》兩脅，保留異讀；施治者待更早證據。',[P('xf','卷二',53)])
}
special={
 k(80,2):('general_theory','青囊書通論。'),k(80,104):('general_theory','蜞針法通則。'),k(80,152):('general_theory','丹溪通則、泛稱治驗。'),k(80,168):('general_theory','去腐通論，嘗見為泛述。'),k(80,182):('general_theory','附骨疽通論。'),k(81,103):('general_theory','方名與一般療效。'),k(81,140):('general_theory','方藥通則。'),
 k(80,110):('multi_narrative','方論含3患者；第一可對81/45，第二81/44，第三應另立，尾有通論，不按段數計人。'),
 k(80,113):('quoted_other_doctor','丹溪曰；兩病例，一士死亡與六十歲背疽康復分開；後者81/48重出候選。'),
 k(80,129):('quoted_other_doctor_context','前128丹溪曰，女寡居患背疽；施治者為他醫，無薛署。'),
 k(80,132):('shared_outcome','前131丹溪曰；兩名男子共享死亡結局，勿分配給薛己。'),
 k(80,133):('shared_outcome','前131丹溪曰；六十歲一人與一女兩患者共用死亡結局；括注為病禁通論。'),
 k(80,202):('mixed_case_and_theory','案前通論後才起三十歲患者，怒發後續為同一人。'),
 k(80,348):('mixed_roles','首一勞倦者；括號通論及丹溪老人不能歸前案。丹溪老人與349少年為不同人。'),
 k(80,349):('quoted_other_doctor_context','丹溪語境續案，非薛氏親診。'),
 k(80,359):('mixed_case_and_theory','第一句個案，嘗治二三年不愈者泛稱經驗。'),
 k(80,378):('multi_narrative','兩患兒分開，最後通論不與第二患兒轉歸混寫。'),
 k(80,379):('multi_narrative','三名患者，首尾轉歸各異。'),
 k(80,441):('shared_outcome','三名患者共享方及結局，保留原文不拆假想獨立病例。'),
 k(80,442):('shared_outcome','兩名患者共享方及結局。'),
 k(80,525):('mixed_case_and_theory','前置一婦乳癰，後接蒲公英介紹及一般論。'),
 k(80,538):('mixed_case_and_theory','前一婦六十歲，八日疔出後評論；括注另存通論。'),
 k(81,5):('quoted_other_doctor','明載許叔微，勿歸薛氏。'),
 k(81,47):('older_source_quoted','與心法卷二馬益卿論33有平行；不要把早期引案當薛己親診。'),
 k(81,50):('older_source_quoted','明示《精要》方與累用，施治者不明。'),
 k(81,6):('parallel_xue_compilation','與92/94同一病程候選；本卷三十餘貼、92二十劑。'),
 k(81,44):('parallel_context','與80/110第二案同路徑；本段具通府身份，保留。'),
 k(81,55):('parallel_xue_compilation','心法卷四16明太監劉關奉旨施治；良甫是引用醫論者。'),
 k(81,81):('parallel_xue_compilation','心法卷三36有山西曹主簿名銜；夏秋復發同一人。'),
}
# retain multiple role spans without inventing separation where shared
splits={
 k(80,110):(['一人髀患','一人發背','一人肩疽'],['大抵腫毒']),
 k(80,202):(['一人年三十'],[]),
 k(80,348):(['一人勞倦','丹溪治一老人'],['（此憑證也。']),
 k(80,359):(['一人尚硬'],['嘗治']),
 k(80,378):(['一小兒周歲','又一兒'],['大抵瘡淺']),
 k(80,379):(['一人項下','又一人患此','又一人素虛'],[]),
}
img={k(92,92):(65,'R','身紅點，版面獨題、未署施治者。'),k(92,94):(65,'L','頭焮如斗，獨題；清晰實見二十劑全愈，非三十餘。'),k(92,106):(69,'L','胸間潰竅獨題，全段同葉；沒有薛署名。'),k(92,107):(69,'L–71R','玉莖長腫跨葉，70與69為同葉彩掃，71R續完。原刻見兩腿，與心法兩脅分列。')}
rows=[];controls=[];seen=set();n=Counter();titles='';head={}
for e in html.fromstring(B).xpath('//main')[0]:
 d=e.get('data-sec');t=e.text_content()
 if d=='h1':titles=t;head={}
 if d in ('h2','h3','h4'):head={a:b for a,b in head.items() if a<d};head[d]=t
 if d!='p':continue
 n[titles]+=1;i=n[titles];key=(titles,i);l=e.sourceline
 if key not in old and key not in new:continue
 seen.add(key);sha=H(' '.join(t.split()))
 o=old.get(key)
 if o:
  assert sha==o['sha256'],key
  role,note=special.get(key,('parallel_context_pending','本門徐氏兼採薛、汪；完整原文已固定，醫者與案內段界待集中核對。'))
  matches=[{'source':others[s],'locator':o[s+'_location_score'],'kind':'prior_machine_match','url':f'https://jicheng.tw/tcm/book/{others[s]}/index.html'} for s in ['fy','xf','ll'] if o[s+'_location_score']]
 else:role,note,matches=new[key]
 spans=[]
 if key in splits:
  starts,ends=splits[key];pos=[t.index(s) for s in starts]
  for j,x in enumerate(pos):
   end=pos[j+1] if j+1<len(pos) else len(t)
   for z in ends:
    p=t.find(z,x,end)
    if p>=0:end=p
   spans.append(dict(begin=x,end_exclusive=end,text=t[x:end]))
 row=dict(source_record_id=f'AUX-GJYT-{titles}-{i:03d}',volume=titles,paragraph=i,section='/'.join(head.values()),source_url=source,physical_html_line=l,raw_html_line_sha256=H(raw[l-1]),passage=t,passage_sha256=H(t),prior_locator_sha256=sha if o else None,origin='existing_locator_text_completion' if o else 'new_targeted_source',role=role,role_note=note,parallel_source=matches,case_spans=spans,final_case_count=None)
 if key in img:
  page,half,note_i=img[key];row.update(image_pdf='NCL-06047-097.pdf',image_pdf_page=page,image_pdf_half=half,image_note=note_i,image_release='https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-gjyt-ncl06047-097-20261222-v1')
 rows.append(row)
assert seen==set(old)|set(new)
assert len(rows)==len(set(r['source_record_id'] for r in rows))
O=D/'delivery';O.mkdir(exist_ok=True)
files=[]
def write(f,rr):
 p=O/f;p.write_text(''.join(json.dumps(x,ensure_ascii=False,separators=(',',':'))+'\n' for x in rr))
 files.append(dict(file=f,records=len(rr),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
rr=[x for x in rows if x['origin']=='existing_locator_text_completion']
for i in range(0,len(rr),45):write(f'LOCATOR_FULLTEXT_{i//45+1:02d}.jsonl',rr[i:i+45])
write('NEW_TARGETED_PASSAGES.jsonl',[x for x in rows if x['origin']=='new_targeted_source'])
m=dict(source_url=source,source_html_bytes=len(B),source_html_sha256=hashlib.sha256(B).hexdigest(),prior_locators_exact_replay=len(old),new_targeted_passages=len(new),role_counts=Counter(r['role'] for r in rows),full_text_size_chars=sum(len(r['passage']) for r in rows),files=files,screen_meta=json.loads((D/'meta.json').read_text()),image_pdf=dict(name='NCL-06047-097.pdf',bytes=52318891,sha256='ec2db57e9418b85d174e82c789b9bc8076be9e2cc55c750d62f4872d29f0aaed',pages=76,source='https://commons.wikimedia.org/wiki/File:NCL-06047_097_古今醫統大全.pdf'))
(O/'MANIFEST.json').write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n');print({k:m[k] for k in ['prior_locators_exact_replay','new_targeted_passages','role_counts','full_text_size_chars','files']})
